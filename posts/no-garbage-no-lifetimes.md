---
title: "No garbage, no lifetimes: how Draconyx keeps memory safe"
date: 2026-12-05
summary: "C hands memory to the programmer, and most serious security bugs follow. A garbage collector takes it back, and pays in memory, in pauses and in files it does not close. Rust's borrow checker proves memory safe before the program runs, and asks for lifetimes in return. Draconyx keeps the proof and drops the lifetimes: every call says what happens to each argument, and the compiler works out how long every borrow lasts."
tags: design, memory, ownership
---

A program sells a book, prints a receipt, and is done with both. Someone has to give back the memory they used. Who,
and when, is one of the oldest questions in programming, and every language answers it in one of three ways: the
programmer does it, a collector does it while the program runs, or the compiler proves it before the program runs.
This post walks through the three, with what each costs, and ends with the answer Draconyx gives.

## The programmer frees it: C and C++

C gives the programmer two functions. `malloc` hands out a block of memory of the size asked for, and `free` gives it
back. Between the two, the programmer alone knows who is still using the block:

```c
struct book {
    char *title;
    int price;
};

struct book *new_book(const char *title, int price) {
    struct book *book = malloc(sizeof *book);
    book->title = strdup(title);
    book->price = price;
    return book;
}

void free_book(struct book *book) {
    free(book->title);
    free(book);
}
```

Nothing in these types says who owns a book or for how long. The compiler accepts every one of the following mistakes:

```c
char *label(const struct book *book) {
    char *text = malloc(64);
    snprintf(text, 64, "%s: %d", book->title, book->price);
    return text;
}

int *receipt_total(int price, int quantity) {
    int total = price * quantity;
    return &total;                       // dangling: total is gone when the function returns
}

int main(void) {
    struct book *dune = new_book("Dune", 1200);

    puts(label(dune));                   // leak: nobody frees the label
    free_book(dune);
    printf("%s\n", dune->title);         // use after free
    free_book(dune);                     // double free

    int *total = receipt_total(1200, 2);
    printf("%d\n", *total);              // reads memory that belongs to no one
    return 0;
}
```

Four bugs: a leak, a use after free, a double free and a dangling pointer. The C standard calls the last three
undefined behaviour, which means the program may print the right title, print garbage, crash, or, in the hands of an
attacker, run code it was never meant to run. A good compiler warns about the address of `total`, the simplest of
the four. The others look like correct code, because in C they are.

C++ added constructors and destructors, and with them RAII: an object frees what it holds when it goes out of scope.
`std::vector`, `std::string` and `std::unique_ptr` free their memory on their own, and modern C++ seldom writes
`delete`. It is a real improvement. But a reference into a container is still a plain address, and nothing stops it
from outliving the memory it points at:

```cpp
std::vector<Book> shelf{{"Dune", 1200}};
Book& first = shelf[0];

shelf.push_back({"Emma", 900});          // may move every book to new memory
std::cout << first.title << "\n";        // first may now point at freed memory
```

This compiles without a warning. Whether it works depends on whether the vector had room for a second book.

The cost of all this is measured. In 2019 Microsoft's Security Response Center reported that "~70% of the
vulnerabilities Microsoft assigns a CVE each year continue to be memory safety issues". The Chromium project found the
same share in Chrome: "Around 70% of our high severity security bugs are memory unsafety problems", and half of those
are uses after free. These are two of the most carefully engineered C and C++ codebases in the world, with code
review, fuzzing and sanitizers. The mistakes are not a matter of skill: a person keeping track of every owner in a large program by hand will, sooner or later, lose one.

## The runtime frees it: garbage collection

The first answer to the problem is as old as Lisp: let the program allocate, and let a collector find the memory
nobody can reach any more and free it. Java, C#, Go and JavaScript all work this way, and so do most languages written
since the 1990s. A collector removes use after free, double free and dangling pointers at a stroke, since memory is
freed only when nothing can point at it, and it makes most leaks impossible as well.

The price is that the collector, not the program, decides when that work is done, and the program waits for some of
it. How long it waits depends on the collector, and the numbers are often quoted without what they cover.

### What "under a millisecond" covers

The best collectors of today keep their stop-the-world pauses very short. Oracle's documentation says Java's ZGC does
its expensive work "without stopping the execution of application threads for more than a millisecond", and that
"Pause times are independent of the heap size that is being used." Go's collector does most of its work alongside the
program too, and its designers set an objective of 500 microseconds of stopped world per cycle, "not an SLA but an
SLO". These figures are real, and they took decades of engineering.

They measure one thing: the moments when every thread is stopped at once. They do not measure the rest of what a
collector costs, and the same documentation says so.

- **The collector can lose the race.** A concurrent collector frees memory while the program keeps allocating. When
  the program allocates faster, ZGC makes the allocating thread wait: an Oracle engineer explains that "Allocation
  Stall" in the log "means that ZGC has slowed down the application thread(s) because you are running out of
  available heap space. In other words, GC lost the race of reclaiming space with the allocation rate." The example
  he quotes is 15 milliseconds, and no pause goal covers it. Go does the same through assists: a goroutine that allocates
  during marking is put to work marking, and Go's guide lists, among its sources of latency, "User goroutines
  assisting the GC in response to a high allocation rate".
- **It takes processor time from the program.** Go's guide lists "Scheduling delays because the GC takes 25% of CPU
  resources when in the mark phase". The ZGC wiki warns that with too many collector threads "the GC will steal too
  much CPU-time from the application", and with too few "the application might allocate garbage faster than the GC
  can collect it".
- **It needs room.** "The most important tuning option for ZGC is setting the maximum heap size", and the heap must
  leave "enough headroom in the heap to allow allocations to be serviced while the GC is running". Go's default,
  `GOGC=100`, lets the heap grow by as much again as the live data before a collection, and doubling the setting
  "will double heap memory overheads and roughly halve GC CPU cost". Under a memory limit, Go's guide warns of
  thrashing, where constant collection "effectively stalls the program", and says "a large enough transient heap
  spike can cause a program to stall indefinitely". A study of Java collectors in 2005 found that a collector
  needed five times as much memory to match the speed of explicit memory management, and that with only twice as
  much it ran nearly 70% slower.

### What most Java programs run

ZGC is not the default. Java's default collector, since Java 9, is G1, and its pause target is 200 milliseconds:
"This is a soft goal, and the JVM will make its best effort to achieve it." Oracle's guide says G1 "is not a
real-time collector", and that when it cannot keep up it falls back to a full collection that "might be very slow".
Before Java 10 that full collection ran on a single thread. The OpenJDK proposal that brought generational ZGC puts
the contrast in one line: "ZGC's pause times are consistently measured in microseconds; by contrast the pause times
of the default garbage collector, G1, range from milliseconds to seconds." The parallel collector, chosen for
throughput, has no pause goal at all, and Oracle recommends it where "pauses of one second or longer are
acceptable".

### What it looks like in production

The record of stalled services is long, and not only in Java.

Discord ran a service in Go that kept a large cache in memory. "Every few minutes we saw large latency spikes that
were bad for user experience", and the spikes came "roughly every 2 minutes": Go forces a collection at least every
two minutes, and each one "needed to scan the entire LRU cache in order to determine if the memory was truly free
from references". Rewritten in Rust, the service "had no latency spikes", and "Latency, CPU, and memory were all
better".

LinkedIn reported "unexplainable large STW pauses (> 5 seconds) in our mission-critical Java applications", among
them "A GC STW pause of 11.45 seconds with CMS collector". Writing about HBase in 2011, Todd Lipcon wrote that a
full collection "can pause 8-10 seconds per GB of heap — a 8G heap may pause for upwards of a minute". Many of these
reports are from older collectors such as CMS, and a well-tuned modern service may never see a pause of a
second. But the cause has not gone away: an allocation stall, an assist storm or a fallback full collection is still
the collector's decision, taken while the program waits.

### Why a pause is worse in a distributed system

In a single program a pause is a slow answer. In a cluster it can be a death. Nodes find out that a peer has failed
by the silence of its heartbeats, and a node stopped by its collector is silent in exactly the way a dead one is.

The HBase reference guide describes what follows: "a long garbage collection that lasts beyond the ZooKeeper session
timeout will take out your RegionServer." The server cannot send heartbeats, "the session times out", and "By design,
we shut down any node that isn't able to contact the ZooKeeper ensemble after getting a timeout so that it stops
serving data that may already be assigned elsewhere." The HBase developers named it the Juliet pause: "the master
(Romeo) presumes the region server (Juliet) is dead when it's really just sleeping, and thus takes some drastic action
(recovery). When the server wakes up, it sees that a great mistake has been made and takes its own life."

The same happens elsewhere. In a Cassandra bug report, "The other nodes marked the node as DOWN when GC took more than
20 seconds." Elasticsearch removes a node whose follower checks keep failing, and its troubleshooting guide sends the
reader to the GC logs "to confirm whether or not the node is experiencing high heap usage with long GC pauses".
Confluent warns that a Kafka consumer silent for longer than its session timeout is removed from its group, and that
rebalances "caused by transient issues like brief network partitions or long garbage collection (GC) pauses are
notoriously difficult to debug".

A pause can also break correctness, not just availability. A lock in a distributed system is a lease: it expires,
so that a crashed holder does not keep it forever. Martin Kleppmann showed in 2016 what happens when the holder is
paused instead of crashed: "if the GC pause lasts longer than the lease expiry period, and the client doesn't realise
that it has expired, it may go ahead and make some unsafe change." Apache Curator's documentation walks through the
same case with a ten-second pause and ends: "For a short period of time, BOTH CLIENT A AND CLIENT B WILL BELIEVE THEY
ARE THE LOCK HOLDER". The cure, a fencing token checked by the storage, has to be designed in; the pause cannot be
designed out.

At scale, even short pauses add up. Jeffrey Dean and Luiz André Barroso list "periodic garbage collection in
garbage-collected languages" among the causes of "periodic spikes in latency". A request that waits on a hundred
servers waits for the slowest of them: if each is slow one time in a hundred, they show, 63% of such requests are
slow. Maas, Harris, Asanović and Kubiatowicz found that systems such as Spark and Cassandra "suffer from each node's language runtime system making GC-related decisions independently": each
collector pauses on its own schedule, and the cluster pays for all of them.

### Only memory

A collector frees memory. It does not close files, release sockets or unlock locks, because it does not know when the
program is done with them, only that it is done with the memory around them. Java first tried finalizers, code a
collector runs before it frees an object, and then deprecated them for removal, because "the GC provides no guarantee
that any finalizer will ever be called". What Java, C# and Python use for a file instead is a block that closes it at
a fixed point:

```java
try (var reader = Files.newBufferedReader(path)) {
    return reader.readLine();
}                                        // the file is closed here, not when the collector runs
```

`try`-with-resources in Java, `using` in C#, `with` in Python and `defer` in Go are four spellings of one admission:
for everything but memory, the programmer is back to deciding when a thing is freed.

None of this makes collectors a mistake. For most programs their pauses are a fair price for never freeing memory by
hand. But the price is paid in memory, in processor time and in pauses whose timing the program does not choose, and
the more machines a system spans, the more it pays. A kernel or a driver cannot pay it at all, and those layers are
still written mostly in C and C++.

## The compiler proves it: a short history of ownership

There is a third way: make the compiler prove, before the program runs, that every value is freed once, and never
used after. The idea took about thirty years to reach working programmers.

In 1987 Jean-Yves Girard published linear logic, a logic in which every assumption must be used exactly once:
not copied, not thrown away. Language designers soon saw what that meant for resources. In 1990
Philip Wadler's paper "Linear types can change the world!" put it plainly: "Values belonging to a linear type must be
used exactly once: like the world, they cannot be duplicated or destroyed." Such a value needs no collector and can be
updated in place, because no one else can be holding it. Clean built uniqueness types on the same idea, and the weaker affine form, used at most once rather than exactly once, is the one most languages adopted
later.

A second line of work asked when memory can be freed without a collector. In 1994 Mads Tofte and Jean-Pierre Talpin
showed that a compiler can infer regions, stretches of a program at whose end a whole group of values dies together,
and free them all at once, with no collector. The ML Kit, a compiler for Standard ML, was built on region inference.

Cyclone, in 2002, brought both to C. It was a safe dialect of C from AT&T Labs and Cornell, with regions written in
the types and pointers that could not dangle. Programmers wrote region names on their pointers, and the compiler
checked them.

Rust began in 2006 as a personal project of Graydon Hoare, then at Mozilla, which sponsored it from 2009. Its 1.0
release, in May 2015, put all of this in front of everyday programmers for the first time: one owner for each value,
moved rather than copied, freed when its owner goes; borrows that let other code use a value for a while without
owning it; and one rule over them all, either one writer or any number of readers, never both. The Rust Reference
lists its influences, and among them "ML Kit, Cyclone: region based memory management". The part of the compiler
that checks the rules is the borrow checker.

## Rust: the proof, and the lifetimes

Rust deserves the credit it gets. Safe Rust has no use after free, no double free, no dangling reference and no data
race, and it pays nothing for that at run time: an owned value is just the value, and a borrow is just its address.
Since 2018 the borrow checker has followed where a borrow is used rather than where its block ends, which removed many
of the early complaints. It works at scale: Google reports that memory safety issues fell from 76% of Android's
vulnerabilities in 2019 to 24% in 2024, as new code was written in memory-safe languages, Rust among them.

The price is the lifetime. A borrow is valid for a stretch of the program, its lifetime, and when the compiler cannot
work out how two lifetimes relate, the programmer must name them. Rust writes a lifetime with an apostrophe, `'a`. The
simplest case is a function that returns one of two borrows:

```rust
fn dearer(first: &Book, second: &Book) -> &Book {
    if first.price >= second.price { first } else { second }
}
```

The compiler refuses it:

```
$ rustc --edition 2024 --crate-type lib shop.rs

error[E0106]: missing lifetime specifier
 --> shop.rs:6:43
  |
6 | fn dearer(first: &Book, second: &Book) -> &Book {
  |                  -----          -----     ^ expected named lifetime parameter
  |
  = help: this function's return type contains a borrowed value, but the signature does not say whether it is borrowed from `first` or `second`
help: consider introducing a named lifetime parameter
  |
6 | fn dearer<'a>(first: &'a Book, second: &'a Book) -> &'a Book {
  |          ++++         ++                ++           ++
```

The signature has to say where the result comes from:

```rust
fn dearer<'a>(first: &'a Book, second: &'a Book) -> &'a Book {
    if first.price >= second.price { first } else { second }
}
```

`<'a>` declares a lifetime; the three `&'a` say that both books live at least that long and that the result may be
used only as long. The annotation changes nothing when the program runs. It is there only for the checker, and the
Rust Book says so: "Lifetime annotations don’t change how long any of the references live." Rust's elision rules fill
in the obvious cases, a function with one borrowed argument among them, so many signatures need none. The others do.

A type that holds a borrow needs one too, and so does every `impl` block for it:

```rust
struct Window<'a> {
    books: &'a [Book],
    start: usize,
    end: usize,
}

impl<'a> Window<'a> {
    fn worth(&self) -> u32 {
        self.books[self.start..self.end].iter().map(|book| book.price).sum()
    }

    fn first(&self) -> &'a Book {
        &self.books[self.start]
    }
}
```

`first` returns `&'a Book`, not `&Book`: the book is borrowed from the shelf, not from the window, and so may outlive
the window. Leave out the `'a` and the elision rules tie it to `&self`, which compiles too, and means something else.
The difference shows up only later, when a caller wants to keep the book after the window is gone.

With two borrows in one type come two lifetimes, and the relations between them:

```rust
struct Sale<'a, 'b> {
    book: &'a Book,
    customer: &'b Customer,
}

fn buyer<'a, 'b>(sale: &Sale<'a, 'b>) -> &'b Customer {
    sale.customer
}

fn pick<'a, 'b: 'a>(wanted: &'a Book, fallback: &'b Book) -> &'a Book {
    if wanted.price > 0 { wanted } else { fallback }
}

fn label<'a, T: fmt::Display + 'a>(item: T) -> Box<dyn fmt::Display + 'a> {
    Box::new(item)
}
```

`'b: 'a` reads "`'b` outlives `'a`", and `T: 'a` says that whatever `T` borrows lives at least as long as `'a`.
Without the bound, `label` is error E0309, "the parameter type `T` may not live long enough". Then there is the
higher-ranked bound, for a function that must work for every lifetime its caller might give it:

```rust
fn titles<F>(books: &[Book], title: F) -> Vec<&str>
where
    F: for<'a> Fn(&'a Book) -> &'a str,
{
    books.iter().map(|book| title(book)).collect()
}
```

Every one of these compiles, and every one is correct Rust. None of them says anything about what the program does.
They are the programmer telling the checker what it could not work out, in a notation a reader has to decode.

And when the annotations are right but the program is not, the error is the one every Rust programmer knows. `emma`
ends with its block, while `best` may still borrow it:

```rust
fn main() {
    let dune = Book { title: String::from("Dune"), price: 1200 };
    let best;
    {
        let emma = Book { title: String::from("Emma"), price: 900 };
        best = dearer(&dune, &emma);
    }
    println!("{}", best.title);
}
```

```
$ rustc --edition 2024 shop.rs

error[E0597]: `emma` does not live long enough
  --> shop.rs:15:30
   |
14 |         let emma = Book { title: String::from("Emma"), price: 900 };
   |             ---- binding `emma` declared here
15 |         best = dearer(&dune, &emma);
   |                              ^^^^^ borrowed value does not live long enough
16 |     }
   |     - `emma` dropped here while still borrowed
17 |     println!("{}", best.title);
   |                    ---------- borrow later used here
```

That error is the borrow checker doing its work, and it is a good one. The lifetimes before it are the part that
costs: hard to write, hard to read, and hard to change once a type with one spreads through a codebase. They are as
hard for a model writing code as for a person, and harder to check by eye.

## Draconyx: the same proof, with no lifetimes

Draconyx has a borrow checker built on the same ideas as Rust's: one owner for each value, borrows that end at their
last use, and one writer or any number of readers at a time. It has no lifetime syntax at all: no `'a`, no lifetime
parameter, no outlives bound. The checker works out how long every borrow lasts from where it is used.

What the programmer writes instead is a verb at each argument. The signature spells the same verb as the call, and
the two are checked against each other:

| At the call | What happens to the value |
|---|---|
| `show(book)` | It is lent to be read, and comes back unchanged: no verb is the common case. |
| `restock(borrow book)` | It is lent to be changed, and nothing else may touch it meanwhile. |
| `sell(take book)` | It is given away, and the caller can no longer use it. |
| `stamp(clone book)` | The function gets a copy of its own, made on purpose, and the caller keeps the book. |

`clone` also stands outside a call, `spare = clone shelf`, for a copy kept under a name of its own. `auto` before a
parameter writes one function for all of them: it takes whichever verb the caller spells, and the
compiler makes a copy of the function for each. There are two more verbs for when one owner is not enough, `share`
for a value with several owners and `watch` for a reference that does not keep its value alive. There is no tracing
garbage collector.

Here is a whole program with the verbs at work:

```draconyx
module shop

use console.print

""" A book on the shop's shelves. """
type Book:
    title: String
    price: Int

""" A shelf of the shop. """
type Shelf:
    books: List<Book>

""" A customer of the shop. """
type Customer:
    name: String

""" Puts `book` on `shelf`, which keeps it.

    * shelf: the shelf that takes the book
    * book: the book shelved
"""
shelve(borrow shelf: Shelf, take book: Book) -> None:
    push(list = borrow shelf.books, item = take book)

""" Writes a gift card's greeting for `customer`.

    * customer: who the card is for
"""
greeting(customer: Customer) -> String:
    "For {customer.name}, with thanks."

main() -> None:
    shelf = Shelf(books = [])
    dune = Book(title = "Dune", price = 1200)
    ada = Customer(name = "Ada")

    shelve(borrow shelf, book = take dune)   // the shelf changes and keeps the book
    print(greeting(customer = ada))          // ada is only read
    spare = clone shelf                      // a second shelf, made on purpose
    print("{len(spare.books)} on the spare shelf.")

    print(dune.title)                        // refused: dune was given to the shelf
```

The last line does not compile: `dune` was given to the shelf two lines before, and the call that gave it says
`take`. Every call in `main` says, on its own line, what happens to each value: the shelf changes, the book leaves,
Ada is only read, the copy is a copy. No signature has to be opened to know. In Rust an unmarked argument is moved,
so `send(greeting)` may consume `greeting` and only the signature says; [The same mistakes, in Rust and in
Draconyx](/blog/same-mistakes-rust-and-draconyx/) shows that mistake and what each compiler says about it.

Now the Rust programs of the last section, written in Draconyx. The function that returns one of two books, as a
program of its own:

```draconyx
module prices

use console.print

""" A book on the shop's shelves. """
type Book:
    title: String
    price: Int

""" Gives whichever of `first` and `second` costs more.

    * first: one book
    * second: the other book
"""
dearer(first: Book, second: Book) -> borrow Book:
    if first.price >= second.price:
        return first

    second

main() -> None:
    dune = Book(title = "Dune", price = 1200)
    emma = Book(title = "Emma", price = 900)
    best = dearer(first = dune, second = emma)
    print(best.title)                        // prints: Dune
```

`-> borrow Book` says the result is a borrow, not a new book. Which argument it borrows from is not written, and does
not need to be: at the call, the checker takes the result to borrow every argument the call lent, so `best` keeps both
`dune` and `emma` borrowed for as long as it is used. That is what Rust's `'a` says, said by the checker instead of
the programmer.

A type that holds a borrow is a view, and nothing marks it as one: a `borrow` field is enough. With the `Book` and
`Shelf` of the first program:

```draconyx
""" The books in the shop window: a run of a shelf, which keeps them. """
type Window:
    books: borrow List<Book>
    start: Int
    end: Int

""" Puts the first three books of `shelf` in the window.

    * shelf: the shelf the books stay on
"""
front(shelf: Shelf) -> Window:
    Window(books = shelf.books, start = 0, end = 3)

""" Adds up the prices of the books in `window`.

    * window: the books shown
"""
worth(window: Window) -> Int:
    total = 0

    for index in window.start..window.end:
        total = total + window.books[index].price

    total
```

There is no `<'a>` on the type and no `impl<'a>`, because there is no `impl` at all: `front` and `worth` are free
functions, as every function in Draconyx is ([Why Draconyx has no classes](/blog/why-draconyx-has-no-classes/) says
why). `front` may return a window because the borrow inside it comes from its parameter; a window over a shelf made
inside `front` would not compile, since the shelf would die when `front` returns. While the window is used, the shelf
counts as borrowed, and once its last use has passed, the shelf can be changed again.

Two borrows in one type need no second name either:

```draconyx
""" A sale being written up: the book and the buyer, both kept elsewhere. """
type Sale:
    book: borrow Book
    customer: borrow Customer

""" Gives who bought the book of `sale`.

    * sale: the sale read
"""
buyer(sale: Sale) -> borrow Customer:
    sale.customer
```

There are no outlives bounds and nothing like `for<'a>`, because there are no lifetime names for them to relate. The
mistake behind E0597 is still refused: a borrow used after its value is gone is a build error, found with no
annotation to help, as the window over a shelf that dies inside `front` would be.

## What Draconyx gives up

The lifetimes do not vanish for free, and it is worth saying what they bought in Rust.

**A call is read as borrowing from everything it lent.** Rust's `buyer` returns `&'b Customer`, so the book of the sale
is free again as soon as the sale is, and the customer alone stays borrowed. Draconyx cannot tell the two apart at the
call, since the signature does not say which argument the result came from, so it takes the cautious reading: the
customer that `buyer` returns keeps the book borrowed too, for as long as the customer is used. Some programs Rust
accepts are therefore refused. Draconyx has no lifetime syntax, so the repair is not an annotation: return an owned
value, or split the call so that the borrow comes from the one argument that matters. In practice this is the same
advice good Rust code follows already, keeping borrows short and returning owned values where they would escape.

**One owner is the rule, and two need a word.** A graph, a back pointer or a cache shared by several parts of a program
cannot have one owner. Rust reaches for `Rc`, `Arc`, `RefCell` and `Weak` from its library; Draconyx has `share` and
`watch` in the language. `share` is reference counting, inserted by the compiler at the exact points where an owner
appears or goes, and atomic only when the value crosses threads. Like every reference count, it leaks a cycle: two
values that share each other are never freed. A `watch` edge, which does not keep its value alive, breaks the cycle,
and the language says so rather than running a collector to find them. `watch` is not free either: each one carries a
generation number, checked when it is turned back into a value, which gives nothing once the value is gone.

**No borrow is checked at run time.** There is no `RefCell`, so no program stops on a borrow conflict while it runs:
every conflict is a build error. The other side of this is that a table several calls must change is not parked in a
field: it is passed down to each of them as an exclusive `borrow`, one parameter more on every function that uses it,
spelled at both ends.

**The same rule closes files.** An owned value is dropped exactly once, when its owner is done with it, and its drop
runs then. A file, a socket or a lock is an owned value like any other, so it is closed when its owner's scope ends,
at a point fixed when the program is built. A `with` block shows that point in the code when it matters; without one,
the file is still closed, once.

## Why Draconyx does it better

**Safe memory, proven before the program runs.** Use after free, double free, dangling borrows and two writers at once
are build errors, as in Rust, and owned values and borrows cost nothing while the program runs. There is no collector
to size, tune or wait for, so the same language reaches a kernel, a driver and a web service.

**No collector pause.** Memory is given back where its owner ends, at a point fixed when the program is built, not when
a collector decides. No collector stops a Draconyx node and gets it taken for dead by its peers. Other pauses remain,
from the operating system or the machine, and a lease still needs a fencing token; the collector is simply not one of
the causes. The costs that remain are the ones named above, paid where the code shows
them: a `share` count moves when an owner comes or goes, a `drop` runs when its value ends, and a `watch` checks its
generation when it is read. None of them stops the whole program.

**No lifetimes to write.** The checker works out how long every borrow lasts. A type with a borrow in it is a
view with nothing written; a function that returns a borrow says `-> borrow T` and nothing more. There is no `'a`, no
`'b: 'a`, no `T: 'a` and no `for<'a>` to learn, to get right, or to carry through every function that touches a type.

**The call says what happens.** `shelve(borrow shelf, book = take dune)` tells a reader that the shelf changes and the
book leaves, without opening a signature. A reader of a Rust call sees `shelve(&mut shelf, dune)`, and must know that
an unmarked argument moves, and which ones are copied instead.

**A model has less to guess.** A model writing Rust must choose lifetimes that the compiler accepts and that also mean
what the code intends, and the two are not the same. A model writing Draconyx chooses one verb per argument, from a
short list, and the checker does the rest, turning each mistake into an error with the places involved and the
repair.

Draconyx did not invent any of this. Linear and affine types come from Girard and Wadler, and from Clean and Austral after them, regions from Tofte and
Talpin and from Cyclone, and ownership with borrowing, as working programmers know it, from Rust. The law of
exclusivity is Swift's name for the one-writer rule, compiler-inserted reference counting follows Koka's Perceus,
and `watch` checks a generation number as Vale does. What Draconyx adds is the way they are written: one verb at each
argument, the same at the call and in the signature, and no lifetime anywhere.

## Sources

- cppreference.com, "[malloc](https://en.cppreference.com/w/c/memory/malloc)" and "[free](https://en.cppreference.com/w/c/memory/free)", for
  undefined behaviour after a double free and on access through a freed pointer, and
  "[delete expression](https://en.cppreference.com/w/cpp/language/delete)" for C++.
- Matt Miller, "[Trends, challenges, and shifts in software vulnerability mitigation](https://github.com/microsoft/MSRC-Security-Research/blob/master/presentations/2019_02_BlueHatIL/2019_01%20-%20BlueHatIL%20-%20Trends%2C%20challenge%2C%20and%20shifts%20in%20software%20vulnerability%20mitigation.pdf)",
  slides, BlueHat IL, February 2019.
- MSRC, "[A proactive approach to more secure code](https://www.microsoft.com/en-us/msrc/blog/2019/07/a-proactive-approach-to-more-secure-code)", Microsoft
  Security Response Center blog, 16 July 2019, for the 70% figure.
- The Chromium Projects, "[Memory safety](https://www.chromium.org/Home/chromium-security/memory-safety/)", for the 70% of high-severity bugs,
  based on 912 bugs since 2015.
- Jeff Vander Stoep and Alex Rebert, "[Eliminating Memory Safety Vulnerabilities at the Source](https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html)",
  Google Security Blog, 25 September 2024, for Android's 76% and 24%.
- Oracle, *HotSpot Virtual Machine Garbage Collection Tuning Guide*, Java SE 21, "[The Z Garbage Collector](https://docs.oracle.com/en/java/javase/21/gctuning/z-garbage-collector2.html)".
- The Go Authors, "[A Guide to the Go Garbage Collector](https://go.dev/doc/gc-guide)", and the
  [runtime package documentation](https://pkg.go.dev/runtime) for the default `GOGC=100`.
- Per Liden and Stefan Karlsson, "[JEP 333: ZGC: A Scalable Low-Latency Garbage Collector (Experimental)](https://openjdk.org/jeps/333)", and
  "[JEP 439: Generational ZGC](https://openjdk.org/jeps/439)", OpenJDK, for ZGC's pause goals and the risk of allocation stalls.
- The OpenJDK wiki, "[ZGC](https://wiki.openjdk.org/spaces/zgc/pages/34668579/Main)", on concurrent GC threads and CPU time.
- Charlie Hunt, "[Allocation Stall](https://mail.openjdk.org/pipermail/zgc-dev/2018-November/000504.html)", zgc-dev mailing list, 8 November 2018.
- Oracle, *HotSpot Virtual Machine Garbage Collection Tuning Guide*, Java SE 21, "[Garbage-First (G1) Garbage Collector](https://docs.oracle.com/en/java/javase/21/gctuning/garbage-first-g1-garbage-collector1.html)",
  "[Garbage-First Garbage Collector Tuning](https://docs.oracle.com/en/java/javase/21/gctuning/garbage-first-garbage-collector-tuning.html)" and
  "[Available Collectors](https://docs.oracle.com/en/java/javase/21/gctuning/available-collectors.html)", and the
  "[java command](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html)" reference for `MaxGCPauseMillis`.
- "[JEP 248: Make G1 the Default Garbage Collector](https://openjdk.org/jeps/248)" and "[JEP 307: Parallel Full GC for G1](https://openjdk.org/jeps/307)", OpenJDK.
- Rick Hudson, "[Getting to Go: The Journey of Go's Garbage Collector](https://go.dev/blog/ismmkeynote)", The Go Blog, 12 July 2018.
- Jesse Howarth, "[Why Discord is switching from Go to Rust](https://discord.com/blog/why-discord-is-switching-from-go-to-rust)", Discord blog, 4 February 2020.
- Zhenyun Zhuang and Cuong Tran, "[Eliminating Large JVM GC Pauses Caused by Background IO Traffic](https://www.linkedin.com/blog/engineering/archive/eliminating-large-jvm-gc-pauses-caused-by-background-io-traffic)",
  LinkedIn Engineering, 10 February 2016.
- Todd Lipcon, "[Avoiding Full GCs in Apache HBase with MemStore-Local Allocation Buffers: Part 1](https://web.archive.org/web/20190417111328/https://blog.cloudera.com/blog/2011/02/avoiding-full-gcs-in-hbase-with-memstore-local-allocation-buffers-part-1/)",
  Cloudera Engineering Blog, 24 February 2011, in the Internet Archive's copy.
- The Apache HBase Team, "[Apache HBase Reference Guide](https://hbase.apache.org/book.html)", on ZooKeeper session expiry and long GC pauses.
- "[CASSANDRA-6225](https://issues.apache.org/jira/browse/CASSANDRA-6225)", Apache Cassandra issue tracker.
- Elastic, "[Troubleshooting an unstable cluster](https://www.elastic.co/docs/troubleshoot/elasticsearch/troubleshooting-unstable-cluster)", Elasticsearch documentation.
- Confluent, "[Kafka Rebalancing Explained](https://www.confluent.io/learn/kafka-rebalancing/)".
- Martin Kleppmann, "[How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)", 8 February 2016.
- Apache Curator, "[Tech Note 10](https://curator.apache.org/docs/tech-note-10)", on GC pauses and ZooKeeper locks.
- Jeffrey Dean and Luiz André Barroso, "[The Tail at Scale](https://www.barroso.org/publications/TheTailAtScale.pdf)", Communications of the ACM 56(2),
  February 2013.
- Martin Maas, Tim Harris, Krste Asanović and John Kubiatowicz, "[Trash Day: Coordinating Garbage Collection in Distributed Systems](https://www.usenix.org/conference/hotos15/workshop-program/presentation/maas)",
  HotOS 2015.
- Microsoft, .NET documentation, "[Fundamentals of garbage collection](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals)" and
  "[Implement a Dispose method](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/implementing-dispose)", which says the collector "is unable to
  reclaim unmanaged objects" such as file handles.
- MDN Web Docs, "[Memory management](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management)", for JavaScript's collector.
- Matthew Hertz and Emery D. Berger, "[Quantifying the Performance of Garbage Collection vs. Explicit Memory Management](https://people.cs.umass.edu/~emery/pubs/gcvsmalloc.pdf)",
  OOPSLA 2005.
- Brent Christian and Stuart Marks, "[JEP 421: Deprecate Finalization for Removal](https://openjdk.org/jeps/421)", OpenJDK, delivered in Java 18.
- Oracle, *The Java Language Specification*, Java SE 21, "[14.20.3 try-with-resources](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.20.3)", and the
  Python tutorial, "[Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html)", on `with`.
- Jean-Yves Girard, "[Linear logic](https://doi.org/10.1016/0304-3975(87)90045-4)", Theoretical Computer Science 50(1), 1987, pages 1 to 101.
- Philip Wadler, "[Linear types can change the world!](https://homepages.inf.ed.ac.uk/wadler/topics/linear-logic.html)", in M. Broy and C. Jones, editors,
  *Programming Concepts and Methods*, North Holland, 1990.
- Mads Tofte and Jean-Pierre Talpin, "[Implementation of the typed call-by-value λ-calculus using a stack of regions](https://doi.org/10.1145/174675.177855)",
  POPL 1994, and "[Region-Based Memory Management](https://doi.org/10.1006/inco.1996.2613)", Information and Computation 132(2), 1997.
- Martin Elsman and others, "[The MLKit](https://elsman.com/mlkit/)", a Standard ML compiler with region inference.
- "[Clean](https://clean.cs.ru.nl/Clean)", the language's home page, for uniqueness typing.
- Dan Grossman, Greg Morrisett, Trevor Jim, Michael Hicks, Yanling Wang and James Cheney,
  "[Region-Based Memory Management in Cyclone](https://www.cs.umd.edu/~mwh/papers/GrossmanMJHWC02.html)", PLDI 2002, and Trevor Jim and others,
  "[Cyclone: A safe dialect of C](https://www.usenix.org/legacy/publications/library/proceedings/usenix02/jim.html)", USENIX Annual Technical Conference, 2002.
- Clive Thompson, "[How Rust went from a side project to the world's most-loved programming language](https://www.technologyreview.com/2023/02/14/1067869/rust-worlds-fastest-growing-programming-language/)",
  MIT Technology Review, 14 February 2023, for 2006 and 2009.
- The Rust Core Team, "[Announcing Rust 1.0](https://blog.rust-lang.org/2015/05/15/Rust-1.0/)", 15 May 2015, and
  "[Announcing Rust 1.31 and Rust 2018](https://blog.rust-lang.org/2018/12/06/Rust-1.31-and-rust-2018/)", 6 December 2018, for non-lexical lifetimes.
- The Rust Project, "[Influences](https://doc.rust-lang.org/reference/influences.html)", The Rust Reference.
- Steve Klabnik and Carol Nichols, *The Rust Programming Language*, "[Understanding Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)" and
  "[Validating References with Lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html)".
- The Rust Project, The Rust Reference, "[Lifetime elision](https://doc.rust-lang.org/reference/lifetime-elision.html)" and
  "[Higher-ranked trait bounds](https://doc.rust-lang.org/reference/trait-bounds.html#higher-ranked-trait-bounds)", and the Rustonomicon,
  "[Higher-Rank Trait Bounds](https://doc.rust-lang.org/nomicon/hrtb.html)".
- "[E0106](https://doc.rust-lang.org/error_codes/E0106.html)" and "[E0597](https://doc.rust-lang.org/error_codes/E0597.html)" in the Rust error code index; the
  messages shown are rustc 1.98.0's.
- John McCall, "[SE-0176: Enforce Exclusive Access to Memory](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0176-enforce-exclusive-access-to-memory.md)",
  Swift Evolution, for the Law of Exclusivity.
- Alex Reinking, Ningning Xie, Leonardo de Moura and Daan Leijen, "[Perceus: Garbage Free Reference Counting with Reuse](https://doi.org/10.1145/3453483.3454032)",
  PLDI 2021.
- Evan Ovadia, "[Vale's Memory Safety Strategy: Generational References and Regions](https://verdagon.dev/blog/generational-references)".
- "[Austral](https://austral-lang.org/)", a language with linear types.
