---
title: "No exceptions, no Result: how Draconyx handles failure"
date: 2026-12-11
summary: "C reports a failure with a number that nobody has to read. Java throws it past every line in between. Go repeats three lines after every call, and Rust writes it into every type and every signature. In Draconyx a failure is a value: the build knows which ones a call can give, the call shows it, and nobody can forget it."
tags: design, errors
---

On 18 November 2025 a large part of the web stopped answering. A change to the permissions of a database had doubled
the size of a configuration file at Cloudflare, the file went out to every machine of its network, and the program
that read it had room for 200 entries. The file held more. This is the line that met it:

```rust
let (feature_values, _) = features
    .append_with_names(&self.config.feature_names)
    .unwrap();
```

`append_with_names` did its job: it answered that it had failed. `unwrap` is how Rust says "there is a value here, and
if there is none, stop the program". The program stopped: "thread fl2_worker_thread panicked: called Result::unwrap()
on an Err value". Cloudflare called it its "worst outage since 2019".

The language was Rust, which handles errors better than almost any other. The function around that line already
returned a `Result`, so it had a way to tell its caller. One word threw the answer away.

That is how failures usually hurt. In 2014 a group at the University of Toronto studied 198 failures of Cassandra,
HBase, HDFS, MapReduce and Redis, and found that "almost all (92%) of the catastrophic system failures are the result
of incorrect handling of non-fatal errors explicitly signaled in software". The software knew. It had noticed the
error and reported it, and the code that received the report was wrong. In 35% of the catastrophic failures it was
wrong in a trivial way: an error handler that was empty or only wrote to the log, one that stopped the whole cluster
on an exception far too general, or one that said `TODO`.

Detecting a failure is the easy part. The hard part is making sure that somebody does something about it, and that is
the language's business. This post tells how languages came to do it so badly, what the good ones cost, and what
Draconyx does.

One small program runs through all of it. A bookshop gets its orders as files, each with a number of copies in it.
`order_total` reads the file, looks up the price of the book, and multiplies. Three things can go wrong: the order
cannot be read, it holds no number, or the shop does not sell the book.

## C: a number that nobody has to read

A C function has one way to say that it failed: the value it returns. So part of what it returns means a result, part
of it means a failure, and each function draws the line somewhere else.

```c
enum order_status { ORDER_OK, ORDER_UNREADABLE, ORDER_BAD_COPIES, ORDER_NOT_SOLD };

enum order_status order_total(const char *title, const char *path, long *total) {
    enum order_status status = ORDER_OK;
    char *line = NULL;
    size_t size = 0;

    FILE *file = fopen(path, "r");
    if (file == NULL)
        return ORDER_UNREADABLE;         // errno says why, for now

    if (getline(&line, &size, file) == -1) {
        status = ORDER_UNREADABLE;
        goto cleanup;
    }

    char *end;
    errno = 0;
    long copies = strtol(line, &end, 10);
    if (end == line || errno == ERANGE) {
        status = ORDER_BAD_COPIES;
        goto cleanup;
    }

    int price = price_of(title);         // -1 when the shop does not sell it
    if (price == -1) {
        status = ORDER_NOT_SOLD;
        goto cleanup;
    }

    *total = copies * price;

cleanup:
    free(line);
    fclose(file);
    return status;
}
```

This is good C, and look at what it takes. `fopen` fails with a null pointer, `getline` with `-1`. `strtol` gives 0 for
a text that holds no number, which is also what it gives for `"0"`, so the program has to ask where the reading
stopped; and it has to set `errno` to zero first, because no function of the library ever does. The function's own
result is taken by the status, so the total leaves through a pointer. And every exit has to free the line and close
the file, which is what the `goto` is for: the Linux kernel's coding style recommends it "when a function exits from
multiple locations". Of all these lines, one computes something.

That is the careful version. The compiler is just as happy with this one:

```c
long total = 0;

order_total("Emma", "emma.txt", &total);     // fails, and nobody asks
printf("%ld cents\n", total);                // prints: 0 cents

int price = price_of("Emma");                // -1
printf("%d cents\n", 2 * price);             // prints: -2 cents
```

Clang compiles it without a word, even with `-Wall -Wextra`. A failure in C is a number, and a number that nobody
reads looks like any other.

The ladder of `goto`s has its own famous failure. In 2014 the code that checks a server's signature in Apple's TLS
library held these three lines:

```c
if ((err = SSLHashSHA1.update(&hashCtx, &signedParams)) != 0)
    goto fail;
    goto fail;
```

The second `goto fail` belongs to no `if`. It always ran, with `err` still holding success, so the check jumped over
its own last step and reported that all was well. Until the repair, iPhones and Macs could be fooled by a server that
proved nothing.

## Exceptions: the failure leaves by itself

If nobody reads the number, let the failure go up by itself until somebody stops it. PL/I had the first form of the
idea in 1964: `ON` named a condition, such as a division by zero or the end of a file, and the code to run when it
came up. John Goodenough's paper of 1975 set out what such a feature should do. CLU, the language of Barbara Liskov's
group, settled its shape in the years after: a call ends in the normal way, or in one of several exceptional ones.
C++ took exceptions up around 1990, and Java in 1995.

Exceptions got a lot right. A failure is an object with a type and data of its own. The code that does the work is not
buried in the code that checks. And forgetting one no longer means going on with a wrong number.

Here is the bookshop in Java:

```java
static int orderTotal(Map<String, Integer> prices, String title, Path path)
        throws IOException, NotSoldException {
    int copies = Integer.parseInt(Files.readString(path).strip());
    Integer price = prices.get(title);

    if (price == null) {
        throw new NotSoldException(title);
    }

    return copies * price;
}
```

It reads better than the C by a long way. Now find the places where this function can leave. There is the `throw`.
The other two are both on the first line, and nothing on that line shows them: `readString` throws an `IOException`
and `parseInt` a `NumberFormatException`. **Any call in the program may leave the function, and no call says so.** A
reader who wants to know what happens to the half-done work above a line has to open every function that the line
calls, and every function that those call.

The signature should help, and it names two exceptions. The function throws three. A `NumberFormatException` is
"unchecked", so Java does not ask anyone to mention it, and a caller that handles everything the signature names still
dies on an order that says `two`.

### Checked exceptions

Java's `throws` list is the most serious attempt any popular language has made to put failures in the open. A checked
exception must be caught or declared, at every function it passes through. The idea was sound, and living with it was
miserable.

The list spreads. A function at the bottom that starts to throw something new changes the signature of every function
above it, up to the one that catches. Anders Hejlsberg, who designed C#, explained in 2003 why C# would not have it:
"Adding a new exception to a throws clause in a new version breaks client code." And what programmers do about it: "In
the large, checked exceptions become such an irritation that people completely circumvent the feature." The shortest
way around is this one:

```java
for (Path path : paths) {
    try {
        total += orderTotal(prices, title, path);
    } catch (Exception e) {
        // TODO
    }
}
```

An order that cannot be read costs nothing, and the total of the day is wrong. The handler is empty and it says
`TODO`, two of the three mistakes that the Toronto study counted. The compiler that insisted on the `throws` list
accepts it, because the exception is, after all, caught.

And the list does not mix with the rest of the language. Take `copiesIn`, which reads the number in one order and
`throws IOException`, and add up a whole list of them:

```java
static int allCopies(List<Path> paths) {
    return paths.stream().mapToInt(path -> copiesIn(path)).sum();
}
```

```
Batch.java:12: error: unreported exception IOException; must be caught or declared to be thrown
        return paths.stream().mapToInt(path -> copiesIn(path)).sum();
                                                       ^
```

Declaring it on `allCopies` does not help, since the lambda is the one that throws. The way out is to catch it inside
the lambda and throw an unchecked exception instead, and Java's own library has a class for it,
`UncheckedIOException`, which "Wraps an IOException with an unchecked exception."

So the languages that came after dropped the list. C# never had it, and Kotlin "treats all exceptions as unchecked by
default". Python, JavaScript and Ruby have no list either. That cured the irritation by removing the information: the
call does not show the failure, and now the signature does not either. You learn what a function throws from its
documentation, or in production.

### C++: every way at once

C++ added exceptions and kept everything C had. Since C++23 it also has `std::expected`, a value that holds either a
result or an error:

```cpp
std::expected<int, OrderError>
order_total(const Prices& prices, const std::string& title, const std::string& path) {
    std::ifstream file(path);
    if (!file)                                       // a flag on the stream
        return std::unexpected(OrderError::unreadable);

    std::string line;
    std::getline(file, line);
    int copies = std::stoi(line);                    // an exception

    auto price = prices.find(title);
    if (price == prices.end())                       // a special value
        return std::unexpected(OrderError::not_sold);

    return copies * price->second;                   // and a std::expected
}
```

Four ways of failing in one small function, all of them from the standard library. Its type promises that the failure
comes back as an `OrderError`, and an order that says `two` leaves as a `std::invalid_argument` instead. Some of the
largest C++ codebases settle the matter by rule. Google's style guide says "We do not use C++ exceptions." LLVM,
the project behind Clang, uses none either.

## Go: three lines after every call

Go looked at all of this and went back to values. A function that can fail gives two results, and the second is the
error:

```go
func orderTotal(prices map[string]int, title, path string) (int, error) {
	text, err := os.ReadFile(path)
	if err != nil {
		return 0, fmt.Errorf("reading the order: %w", err)
	}

	copies, err := strconv.Atoi(strings.TrimSpace(string(text)))
	if err != nil {
		return 0, fmt.Errorf("reading the copies: %w", err)
	}

	price, ok := prices[title]
	if !ok {
		return 0, fmt.Errorf("%s: %w", title, ErrNotSold)
	}

	return copies * price, nil
}
```

Every exit is on the page, which is a real improvement. But it is on the page three times over, and it is all one
thing: if it failed, stop. The Go team counts such lines in a function of its own: "Of the ten lines of code in this
function body, only four (the calls and the last two lines) appear to do real work." After years of proposals it gave
up in June 2025: "For the foreseeable future, the Go team will stop pursuing syntactic language changes for error
handling."

Nor does the repetition buy safety. `os.Remove(path)` on a line of its own compiles, and its error goes nowhere. A
failing function still has to give a number, so it gives 0, and a caller that skips the check multiplies by it, as
in C. And the type says `error`, whatever the error is: which ones there are is for the documentation to say.

## Rust: the right idea, and its price

Rust got the main thing right, and it deserves the credit. A failure is a value. It is in the type, so the compiler
knows about it, and `match` must deal with it. And where a failure goes up to the caller, a `?` after the call says so:

```rust
fn order_total(
    prices: &HashMap<String, u32>,
    title: &str,
    path: &str,
) -> Result<u32, OrderError> {
    let copies = copies_in(path)?;
    let price = price_of(prices, title)?;
    Ok(copies * price)
}
```

Two calls that may fail, two marks. Nobody can read this and wonder where it leaves. If only that were the whole
program.

### The price of an error

`OrderError` is a type, and before that function compiles, someone has to write it:

```rust
#[derive(Debug)]
pub enum OrderError {
    Unreadable(io::Error),
    BadCopies(ParseIntError),
    NotSold(String),
}

impl fmt::Display for OrderError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            OrderError::Unreadable(_) => write!(f, "the order cannot be read"),
            OrderError::BadCopies(_) => write!(f, "the order holds no number"),
            OrderError::NotSold(title) => write!(f, "{title} is not sold here"),
        }
    }
}

impl Error for OrderError {
    fn source(&self) -> Option<&(dyn Error + 'static)> {
        match self {
            OrderError::Unreadable(error) => Some(error),
            OrderError::BadCopies(error) => Some(error),
            OrderError::NotSold(_) => None,
        }
    }
}

impl From<io::Error> for OrderError {
    fn from(error: io::Error) -> Self {
        OrderError::Unreadable(error)
    }
}

impl From<ParseIntError> for OrderError {
    fn from(error: ParseIntError) -> Self {
        OrderError::BadCopies(error)
    }
}
```

Thirty-four lines to say that three things can go wrong. Few people write them by hand, so nearly everybody adds a
library, and there are two, which do opposite things. `thiserror` generates most of those lines from annotations.
`anyhow` throws the enum away and gives every function the same error type, one that can hold anything. Its author
says when to use it: "Use Anyhow if you don't care what error type your functions return". Many programs use it, and
in them the compiler that knew everything about the failure knows nothing: a caller who wants to tell a missing file
from a book that is not sold has to guess a type and try it.

### The type says too much

Suppose you keep the enum. `price_of` looks a title up in a map, and there is exactly one way for that to fail. Handle
that one:

```rust
pub fn label(prices: &HashMap<String, u32>, title: &str) -> String {
    match price_of(prices, title) {
        Ok(price) => format!("{title}: {price} cents"),
        Err(OrderError::NotSold(title)) => format!("{title}: not sold here"),
    }
}
```

```
error[E0004]: non-exhaustive patterns: `Err(OrderError::Unreadable(_))` and `Err(OrderError::BadCopies(_))` not covered
  --> orders.rs:65:11
   |
65 |     match price_of(prices, title) {
   |           ^^^^^^^^^^^^^^^^^^^^^^^ patterns `Err(OrderError::Unreadable(_))` and `Err(OrderError::BadCopies(_))` not covered
```

The compiler asks what happens when the map cannot be read from the disk. There is no disk, but `price_of` returns the
module's error type, and the type says what *somebody* in the module may fail with. So the programmer writes `_ =>`
and something that should never run, and on the day `price_of` gains a second way to fail, that `_` takes it without
a word. The cure is an enum for each function, with another thirty lines for each enum.

### Every signature on the way

Now `price_of` starts to fail. Before, it always had a price, and two functions were built on it:

```rust
fn price_of(title: &str) -> u32
fn line_total(title: &str, copies: u32) -> u32
fn receipt(title: &str, copies: u32) -> String
```

After:

```rust
fn price_of(title: &str) -> Result<u32, OrderError>
fn line_total(title: &str, copies: u32) -> Result<u32, OrderError>
fn receipt(title: &str, copies: u32) -> Result<String, OrderError>
```

`line_total` and `receipt` do what they did before, and both have a new type. So has whatever calls `receipt`, and each
of them now ends with `Ok(...)` around what it used to give. This is the spreading `throws` list again, with one entry
in place of several.

### Wrappers around wrappers

A value that may be missing is an `Option<T>`, and a call that may fail gives a `Result<T, E>`. Sooner or later a call
is both. Say that an empty order means one copy, and an order with something in it must hold a number:

```rust
fn copies_in(text: &str) -> Result<u32, ParseIntError> {
    let line: Option<&str> = text.lines().next();
    let copies: Option<Result<u32, ParseIntError>> =
        line.map(|line| line.trim().parse());
    let copies: Result<Option<u32>, ParseIntError> = copies.transpose();
    Ok(copies?.unwrap_or(1))
}
```

The types are written out here to show what happens. An option of a result has to become a result of an option before
`?` can open it, and the standard library has a method for that exchange, `transpose`. It is good Rust, and no part
of it is about orders.

### And the way out

All of this is work, and Rust keeps a word next to it that makes the work go away. "The `unwrap` method is a
shortcut", says the Rust Book, and that is what makes it dangerous: the shortest code that compiles is the code that
stops the program. The Book tells its reader that in production most people "choose `expect` rather than `unwrap`",
which stops the program too, with a better message. A failure that is dropped altogether is only a warning:

```
warning: unused `Result` that must be used
 --> ignored.rs:4:5
  |
4 |     fs::remove_file("orders/dune.txt");
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

And when the failure does reach a person, this is what `fs::read_to_string("orders/dune.txt")` has to say: "No such
file or directory (os error 2)". Which file, it does not tell. A library, `fs-err`, exists to add the name.

### Zig, almost

One language comes closer to what follows. In Zig a function that can fail writes `!u32`, and the compiler works out
*which* errors from its body, so there is no enum to write and none to keep up to date. `try` before a call passes the
error up, and a call that ignores its error does not compile. But a Zig error is a name and nothing else: it cannot
say which title was not sold, and the proposal to let it carry a value, opened in 2019, was closed in 2024 as not
planned. And the `!` is still in the type, so the signatures still change all the way up.

## Draconyx: the failure is a value, and the call shows it

Draconyx has no exceptions, no `try` and no `catch`. It has no `Result` and no `Option`. What it has fits in a page.

### A failure is a type

A failure is a type that extends `Error`, from the standard library. The bookshop has three, in one family:

```draconyx
""" Something that went wrong with an order. """
abstract type OrderError extend Error

""" The order cannot be read. """
type NoOrder extend OrderError:
    path: String
    override message: String = "The order cannot be read."

""" The order holds no number of copies. """
type BadCopies extend OrderError:
    text: String
    override message: String = "The order holds no number of copies."

""" The shop does not sell the book. """
type NotSold extend OrderError:
    title: String
    override message: String = "The shop does not sell this book."
```

That is the whole of Rust's thirty-four lines. Each failure carries the data that says what went wrong, the path, the
text, the title, and a message for people, which the type sets once with `override message`. `OrderError` is
`abstract`: no failure is ever just "an order error", it is always one of the three.

### `fail` ends the function

```draconyx
""" Gives the price of the book called `title`. Fails with NotSold when the shop
    does not sell it.

    * prices: the price of each book, in cents
    * title: the title looked up
"""
price_of(prices: Map<String, Int>, title: String) -> Int:
    prices[title] ?? fail NotSold(clone title)
```

`fail` stops the function and gives its caller the failure in place of the result. Look at the signature: it says
`-> Int`, because that is what the function gives. **Nothing about failure is written there.** The build reads the
body, sees the `fail`, and knows that `price_of` can fail with `NotSold`, and with nothing else.

### `^` sends it up

A call that can fail has to be dealt with on the line where it is made. One way is to send the failure up to whoever
called, and the sign for it is an arrow that points up:

```draconyx
""" Gives what the order at `path` costs. Fails as `copies_in` and `price_of` do.

    * prices: the price of each book, in cents
    * title: the book ordered
    * path: where the order is kept
"""
order_total(prices: Map<String, Int>, title: String, path: String) -> Int:
    copies = ^copies_in(path)
    price = ^price_of(prices, title)
    copies * price
```

Both places where this function may leave are on the page, each with its mark, before the call so that the eye meets
it first. What a Java reader has to find out, a Draconyx reader sees. And the last line gives an `Int`, not an
`Ok(...)` of one.

The build reads this body too. `order_total` fails with whatever `copies_in` and `price_of` fail with, and the
programmer did not write that down, and does not have to keep it true.

### `match` settles it

The other way is to settle the failure here, with a `match` on the call:

```draconyx
main() -> None:
    prices = {"Dune": 1200}

    match total = order_total(prices, title = "Dune", path = "dune.txt"):
        ok         -> print("{total} cents.")
        NotSold    -> print("We do not sell {total.title}.")
        OrderError -> print(message_of(total))
```

`total` is the outcome of the call, and each arm says what it is there. In `ok` it is the `Int`. In `NotSold` it is
that failure, with its `title`. `OrderError` takes the rest of its family, and `otherwise` would take any failure at
all. Arms are tried from the top, so the particular one goes first.

There is no third way. Take the `match` out, and leave the call to itself:

```draconyx
main() -> None:
    prices = {"Dune": 1200}
    total = order_total(prices, title = "Dune", path = "dune.txt")
    print("{total} cents.")
```

```
error[AX1040]: A call that can fail, not handled
   ::: main.ax:65:13
  = explain: drx explain AX1040
```

A `match` that leaves a failure out does not build either. A failure can be thrown away, with `otherwise -> pass`,
but only by someone who wrote that down.

Often a function can handle one failure and has nothing to say about the others. Then it does both: the `match` names
the one, and a `^` on its call sends up the rest.

```draconyx
""" Gives the number of copies in the order at `path`, or one copy when there is
    no order. Fails with BadCopies.

    * path: where the order is kept
"""
copies_or_one(path: String) -> Int:
    match copies = ^copies_in(path):
        ok      -> copies
        NoOrder -> 1
```

In Java that is a `catch` and a rethrow you have to imagine. In Rust it is `Err(other) => return Err(other)`. Here the
`^` says it.

### The whole program

```draconyx
module main

use std.sys.$fs
use std.sys.Path
use std.sys.read

""" Something that went wrong with an order. """
abstract type OrderError extend Error

""" The order cannot be read. """
type NoOrder extend OrderError:
    path: String
    override message: String = "The order cannot be read."

""" The order holds no number of copies. """
type BadCopies extend OrderError:
    text: String
    override message: String = "The order holds no number of copies."

""" The shop does not sell the book. """
type NotSold extend OrderError:
    title: String
    override message: String = "The shop does not sell this book."

""" Reads the order kept at `path`. Fails with NoOrder when it cannot.

    * path: where the order is kept
"""
order_text(path: String) -> String:
    match text = read(fs = $fs, path = Path(clone path)):
        ok        -> text
        otherwise -> fail NoOrder(clone path, inner_failure = take text)

""" Gives the number of copies in the order at `path`. Fails as `order_text`
    does, and with BadCopies when the order holds no number.

    * path: where the order is kept
"""
copies_in(path: String) -> Int:
    text = trim(^order_text(path))
    int_of_text?(text, radix = 10) ?? fail BadCopies(clone text)

""" Gives the price of the book called `title`. Fails with NotSold when the shop
    does not sell it.

    * prices: the price of each book, in cents
    * title: the title looked up
"""
price_of(prices: Map<String, Int>, title: String) -> Int:
    prices[title] ?? fail NotSold(clone title)

""" Gives what the order at `path` costs. Fails as `copies_in` and `price_of` do.

    * prices: the price of each book, in cents
    * title: the book ordered
    * path: where the order is kept
"""
order_total(prices: Map<String, Int>, title: String, path: String) -> Int:
    copies = ^copies_in(path)
    price = ^price_of(prices, title)
    copies * price

main() -> None:
    prices = {"Dune": 1200}

    match total = order_total(prices, title = "Dune", path = "dune.txt"):
        ok         -> print("{total} cents.")
        NotSold    -> print("We do not sell {total.title}.")
        OrderError -> print(message_of(total))
```

With a `dune.txt` that holds `2`, this prints `2400 cents.` If it holds `two`, it prints `The order holds no number of
copies.`, and with no file at all, `The order cannot be read.` Ask for *Emma* instead, and it answers `We do not sell
Emma.` (The three `use` lines bring in the file system, under the names it has today.)

The functions that do the work are short, because only the work is in them. `order_text` shows one thing more. The
standard library reports that the file could not be read, and the shop would rather say which order it was: so the
function takes whatever failure came, and fails with one of its own that names the path and keeps the first one inside
it, as `inner_failure`. A `NoOrder` has a `path`, and cannot be built without one, so the message that reaches a person
can always name the file.

### What every failure can do: `Failure` and `Error`

In Draconyx a type says what a value holds, and a concept says what can be done with it. Failures have one of each,
in the standard library. Here they are, abridged:

```draconyx
concept Failure:
    message_of(failure: F) -> String
    chain_of_failures(failure: F) -> Generator<any Failure>
    set_inner_failure(borrow failure: F, take inner: any Failure) -> None

abstract type Error:
    message: String
    inner_failure?: any Failure
```

The concept `Failure` says that a failure can tell its message, walk back through the failures that led to it, and
take on the one before it. The abstract type `Error` holds what that needs. The library writes the three functions for
`Error` once, and a function written for a type works for every type that extends it, so `NotSold` has all three and
you wrote none of them. Rust's `Display` and `source` blocks were for this, and its `From` blocks have nothing left to
convert.

A failure that can say more about itself writes its own `message_of`, and that one is used:

```draconyx
""" Gives the message of `failure`, with the book in it.

    * failure: the failure described
"""
message_of(failure: NotSold) -> String:
    "The shop does not sell {failure.title}."
```

`fail` takes a value of any type that satisfies `Failure`. And `any Failure` is a type that holds one, whichever it
is, so a program can keep a failure as it keeps anything else:

```draconyx
""" An order turned down, and why. """
type Refusal:
    title: String
    reason: any Failure
```

When something goes wrong deep in a program, the story comes out newest first:

```draconyx
OrderError ->
    for failure in chain_of_failures(total):
        print(message_of(failure))
```

### No value is not a failure

Two things look alike, and Draconyx keeps them apart. A book that has no subtitle is not an error. It is a fact about
the book. **Absence** is when there is no value, and **failure** is when the work could not be done.

Absence goes on the name: a function, a field, a parameter or a variable that may hold no value ends with `?`, and the
word for no value is `None`. [Nothing to hide](/blog/none-on-the-name/) tells that story. Here is all that matters now:
a `?` call is settled on the spot, and the shortest way is `??`, which says what to use when there is nothing.

```draconyx
discount = discount_of?(title) ?? 0
```

Whether a missing thing is a failure depends on who is asking. A shop that looks up a discount and finds none charges
the full price. A shop that looks up a price and finds none cannot go on, and then one word turns the absence into a
failure:

```draconyx
price = prices[title] ?? fail NotSold(clone title)
```

That line did the work of Rust's `prices.get(title).ok_or_else(|| OrderError::NotSold(title.to_string()))?`. There is
nothing to convert, because neither of the two ideas is a wrapper around the value. The price is an `Int` before, and
an `Int` after.

### A bug is not a failure

The last of the three is `panic`. A file that is missing is part of life, and the program should know what to do about
it. An index past the end of a list is a bug in the program: the code believed something that is not so, and no caller
can repair that. So `panic("...")` stops the task it happens in, and nothing in the code catches it. An `Int` that
overflows, an `Int` division by zero and a list index out of range panic by themselves.

Draconyx has no `unwrap`. A program that cannot go on without a value says so in words:

```draconyx
main() -> None:
    match prices = price_list():
        ok        -> open_shop(prices)
        otherwise -> panic("The shop has no price list.")
```

Nobody writes that by accident, or because it was shorter. What stopped Cloudflare was `.unwrap()`, nine characters
at the end of a line that looked like every other. Here the word is `panic`, with the reason next to it.

### What was open is closed

C needs its `goto cleanup`, and Java its `finally`, because a function that can leave in the middle leaves things
open. A Draconyx value is dropped when its owner ends, once, and a type says in `drop` how to close what it holds. A
failure ends the function, so it ends what the function owned:

```draconyx
""" A till of the shop, open for a sale. """
type Till:
    total: Int

""" Closes `till`.

    * till: the till closed
"""
drop(take till: Till) -> None:
    print("The till is closed.")

""" Sells the books called `titles` at one till, and gives what they cost. Fails
    as `price_of` does.

    * prices: the price of each book, in cents
    * titles: the books sold
"""
sell(prices: Map<String, Int>, titles: List<String>) -> Int:
    till = Till(total = 0)

    for title in titles:
        till.total += ^price_of(prices, title)    // on a failure, the till closes

    till.total
```

Nothing in `sell` mentions closing, and no way out of it leaves the till open. [No garbage, no
lifetimes](/blog/no-garbage-no-lifetimes/) tells how that works. Notice the loop, too: a failing call in the middle of
it is a failing call like any other. There is no lambda to fight with, as in Java, and no special way to add up a list of
results.

### Everywhere else

The same rules cover the rest of the language. A walk that can fail at any step is `for price in ^prices_of(titles):`.
A call that the build runs while it compiles is `comptime ^column_named("price")`, and its failure goes up to the
build, which stops and reports it. And when a task of a nursery fails, the nursery stops the others, and the failure
goes up from the block. If a failure goes up from `main` itself, the program exits with status 1, where a panic exits
with 2.

## Why Draconyx does it better

| | C | Java | Go | Rust | Draconyx |
|---|---|---|---|---|---|
| **Can you ignore a failure by accident?** | Yes. | An unchecked one, until it stops the program. | Yes. | With a warning. | No. |
| **Does the call show it?** | No. | No. | Yes, in the lines after it. | Yes. | Yes. |
| **Do signatures repeat it?** | As a number. | Yes, for checked ones. | Yes, as `error`. | Yes, as `Result<T, E>`. | No. |
| **Does it carry data?** | A number. | Yes. | Yes. | Yes. | Yes. |
| **Is every case checked?** | No. | Only checked ones. | No. | Yes, all that the type lists. | Yes, exactly those the call can give. |

C and Go compilers can be given extra checks and linters that find some ignored results; the table says what the
language itself requires.

**You cannot forget it.** A C return code, an unchecked exception and a Go error have one thing in common: the program
that does not deal with them compiles. A Draconyx program that does not deal with a failure does not build. The 92% of
the Toronto study is about failures that the software had already reported, to code that did the wrong thing with the
report. No language can write the right handler for you. It can make sure that you know you owe one.

**You see it where it happens.** An exception may leave from any line, and shows on none. A `^` is one character, and
it is on every call that can leave the function and on no other. Read a Draconyx function from top to bottom and you
have seen every place where a failure can leave it.

**You never write it twice.** Rust and Java make you copy what a function can fail with into its signature, and then
into the signature of everyone who calls it, and keep every copy up to date by hand. The compiler needed none of that:
it has the bodies. In Draconyx a function that starts to fail changes by one `fail`, and its callers by one `^` or one
`match` each. No signature moves. The list is always right, because nobody maintains it.

**It is exact.** A Rust enum usually lists what a whole module can fail with. A Go `error` lists nothing. The build knows what *this
call* can fail with, so a `match` on `price_of` handles `NotSold` and is done. No arms for what cannot happen, and so
no `_ =>` to hide the day it can.

**It says what went wrong.** A failure is an ordinary type, so it has fields, it belongs to a family, and it keeps the
failure that led to it. A C code and a Zig error cannot. And it costs a few lines, so programs get a type for
each thing that goes wrong, where elsewhere they get a string.

**There is nothing to unwrap.** A function that gives an `Int` says `-> Int`. There is no `Ok` to put around the
result, no `Some`, no `map_err`, no `transpose`, and no `unwrap` to make them all go away.

**A model has less to guess.** Much code is now written by models, and the failure nobody handled is the mistake that
is hardest to see in code that looks finished. A model writing Java has to remember what every library throws. A model
writing Rust is one word away from a program that compiles and stops. A model writing Draconyx gets a build error on the
exact call, and has two ways to repair it.

## What it costs

There is a fair objection, and it is an old one. If the signature does not say that a function fails, how do I know?
Barbara Liskov's group chose the other way for CLU, for a good reason: "We wanted to be able to call a procedure
knowing just its specification, not its implementation."

Part of the answer is that you cannot miss it. Call a function that can fail without settling it, and the build
refuses, on that line, before the program has run once. What you may not know from the signature is *which* failures
they are. The convention is that its documentation says so, in a line that starts with "Fails", as every function in this
post does. But that line is a sentence, and a sentence can be out of date, where Rust's `Result<u32, OrderError>`
cannot. Draconyx gives up that one thing. It decided that a list which is written by hand, repeated in every
signature, wider than the truth, and the reason why programmers reach for `unwrap` and `catch (Exception e)`, costs
more than it tells.

The second question is what happens to callers when a function gains a new failure. It depends on what each caller said
it wanted. One that wrote `^` was passing failures up, and passes up this one too, with no edit. One whose `match` has
an `otherwise`, or an arm for the family the new failure belongs to, goes on as before. And one that named its
failures, one by one, and nothing else, stops building until somebody decides what to do with the new one. That last
caller is the one who asked to be told.

None of these ideas is new by itself. Values in place of exceptions come from ML and Haskell, and Rust brought them to
systems programming. The mark on the call is Rust's `?` and Swift's `try`. Errors worked out from the body are Zig's,
and a failure that keeps the one before it is Java's `getCause`. What Draconyx adds is putting them together and then
taking away what is left over: the wrapper, the list, and the word that lets you pretend.

A file will be missing. An order will say `two`. The only question is whether the program knew, and whether you did.

## Sources

- Matthew Prince, "[Cloudflare outage on November 18, 2025](https://blog.cloudflare.com/18-november-2025-outage/)", Cloudflare blog, 18 November 2025, for the
  limit of 200 features, the Rust code and the panic.
- Ding Yuan, Yu Luo, Xin Zhuang, Guilherme Renna Rodrigues, Xu Zhao, Yongle Zhang, Pranay U. Jain and Michael Stumm,
  "[Simple Testing Can Prevent Most Critical Failures](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan)", OSDI 2014, for the 92% (Finding 10) and the 35%
  (Finding 11).
- cppreference.com, "[strtol](https://en.cppreference.com/w/c/string/byte/strtol)", and the Linux manual, "[errno(3)](https://man7.org/linux/man-pages/man3/errno.3.html)", for how C
  functions report an error.
- The Linux kernel documentation, "[Linux kernel coding style](https://www.kernel.org/doc/html/latest/process/coding-style.html)", section 7, on `goto`.
- Adam Langley, "[Apple's SSL/TLS bug](https://www.imperialviolet.org/2014/02/22/applebug.html)", ImperialViolet, 22 February 2014, for the code, and
  "[CVE-2014-1266](https://nvd.nist.gov/vuln/detail/CVE-2014-1266)", National Vulnerability Database.
- "[PL/I](https://en.wikipedia.org/wiki/PL/I)" and "[Exception handling (programming)](https://en.wikipedia.org/wiki/Exception_handling_(programming))", Wikipedia, for PL/I's `ON` units and their date.
- John B. Goodenough, "[Exception handling: issues and a proposed notation](https://doi.org/10.1145/361227.361230)", Communications of the ACM 18(12),
  December 1975, pages 683 to 696.
- Barbara Liskov and Alan Snyder, "[Exception Handling in CLU](https://doi.org/10.1109/TSE.1979.230191)", IEEE Transactions on Software Engineering SE-5(6),
  November 1979, and Barbara Liskov, "[A History of CLU](https://publications.csail.mit.edu/lcs/pubs/pdf/MIT-LCS-TR-561.pdf)", MIT, for the quotation (section 3.9).
- Andrew Koenig and Bjarne Stroustrup, "[Exception Handling for C++](https://www.stroustrup.com/except89.pdf)", AT&T Bell Laboratories, 1990.
- Oracle, *The Java Language Specification*, Java SE 21, "[Exceptions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-11.html)", for checked and unchecked exceptions, and
  "[UncheckedIOException](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/UncheckedIOException.html)". The message shown is javac 21's.
- Bill Venners with Bruce Eckel, "[The Trouble with Checked Exceptions](https://www.artima.com/articles/the-trouble-with-checked-exceptions)", a conversation with Anders Hejlsberg, Artima,
  18 August 2003.
- The Kotlin documentation, "[Exceptions](https://kotlinlang.org/docs/exceptions.html)".
- cppreference.com, "[std::expected](https://en.cppreference.com/w/cpp/utility/expected)", the [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html#Exceptions) and the
  [LLVM Coding Standards](https://llvm.org/docs/CodingStandards.html#do-not-use-rtti-or-exceptions), on exceptions.
- Robert Griesemer, "[[On | No] syntactic support for error handling](https://go.dev/blog/error-syntax)", The Go Blog, 3 June 2025.
- Steve Klabnik and Carol Nichols, *The Rust Programming Language*, "[Recoverable Errors with Result](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html)", for `?`,
  `unwrap` and `expect`. The messages shown are rustc 1.98.0's, the first of them shortened.
- David Tolnay, [anyhow](https://github.com/dtolnay/anyhow) and [thiserror](https://github.com/dtolnay/thiserror), and [fs-err](https://docs.rs/fs-err/latest/fs_err/).
- The [Zig Language Reference](https://ziglang.org/documentation/master/#Errors), on errors and inferred error sets, and
  "[Allow returning a value with an error](https://github.com/ziglang/zig/issues/2647)", Zig issue 2647, closed as not planned in December 2024.
- *The Swift Programming Language*, "[Error Handling](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/errorhandling/)", on `try` before a call.
