"""Site content for draconyx.ai: the single source for index.html, index.md, llms.txt, the opinions page, the
changelog page and the words around the blog's posts (the posts themselves are in posts/).

Reasons 1-8 were fact-checked against the spec and the compiler on 2026-10-18 (adversarial
verifier per reason, code samples run through the compiler); reason 9 (context) and the name section were
checked by the site review the same day. On 2026-11-02 every reason, feature, number and spec citation was
re-checked against main of the language repository (fb4f8937), and the code samples were re-run through a
compiler built from it. On 2026-11-16 all of it was re-checked against main 05e74e38d1 (15 Nov). Since then the
code samples are written in the syntax the language's owner ruled, even where that compiler does not accept it
yet; a caption says "Checked with the compiler" only where a run on main accepted the sample as shown. On
2026-11-20 every Draconyx sample moved to `//` comments and `@doc` docs above what they document, each function's
doc listing every parameter; main's compiler accepts neither yet, so no Draconyx sample carries that caption. Status
pills follow the work: Ships when it is built or being tested, Partly built when started, In the spec when not.
The verification cache reason, drafted on 2026-11-16 against the old compiler, was re-checked on 2026-12-21 against
main 9410cceca6 and a run of the installed drx: today's compiler keeps no cache and `drx verify` is not ported, so it
carries the In the spec pill and the spec's own sample.
Keep it that way: change a claim only together with its citation.
"""

AS_OF = "20 December 2026"
# No page prints the contact address, where harvesters would collect it: the links go to /contact, which Caddy
# redirects to a mailto: (README, "Contact"). CONTACT_LINK is the phrase linked to it, in INVOLVED and PRIVACY_END.
CONTACT_URL = "https://draconyx.ai/contact"
CONTACT_LINK = "email us"
# Set to the listmonk list UUID once the public "Draconyx updates" list exists; None keeps the form disabled.
LISTMONK_LIST_UUID = "240235c8-27a5-472b-b775-904925a1ceb6"
LISTMONK_FORM_URL = "https://lists.draconyx.ai/subscription/form"
# The form's bot check (README, "Signup form"): the ALTCHA widget fetches a proof-of-work challenge that listmonk
# issues, from this path on the site itself (Caddy passes it to listmonk), and puts the solution in the form.
ALTCHA_CHALLENGE_URL = "/altcha-challenge"
SPEC_PDF = None  # "/draconyx-spec.pdf" once the renamed spec is published

HERO = {
    "eyebrow": "The programming language for AI authors.",
    "headline": "Built for the machines that write your code.",
    # The page's <h1>: the headline with the name in front, so the main heading says what the site is. The headline
    # alone stays in the link previews, the share image and the Markdown copy.
    "h1": "Draconyx: the programming language built for the machines that write your code.",
    "subhead": (
        "Python, Rust and Go were designed for a human at a keyboard. Draconyx was designed for the "
        "model in the loop: errors that come back as data, edits addressed by name and checked before they land, "
        "laws that check the cases nobody thought of, and every global a function reaches printed in its outline."
    ),
}

# The headings and examples follow the introduction to the specification.
# The feature cards farther down the page track implementation status.
PRINCIPLES_TITLE = "Twelve design principles"
PRINCIPLES_INTRO = (
    "These examples follow the language specification. The implementation notes below describe "
    f"the compiler as of {AS_OF}."
)
PRINCIPLES = [
    ("Ownership without explicit lifetime annotations.",
     "`take shelf` transfers ownership. `borrow shelf` lets a function change the shelf. "
     "The compiler works out how long the loan lasts."),
    ("Generics without classes.",
     "For an `Album<S, C>`, `seconds_of` adds up the playing time of the tracks. "
     "It requires `where S is Playable`. The cover type `C` can be anything."),
    ("Dependency discovery without dependency lists.",
     "`stamp` calls `info`, which writes to `$logger`. The compiler shows `uses $logger` in the outline "
     "of `stamp`. Both signatures stay unchanged."),
    ("Reflection without a separate metaprogramming language.",
     "Pass the type `Book` to `fields_of`. A Draconyx function can read each field's name and type "
     "without creating a book."),
    ("Commands without compiler-specific extensions.",
     "A library can define `/log` with an ordinary function. Put `/log` in the documentation of "
     "`sell` to log when each call starts and returns."),
    ("Concurrency without explicit `async` and `await`.",
     "While a task waits for a message in `recv`, its worker can run another task. "
     "The runtime resumes the waiting task where it left off."),
    ("Laws and proofs integrated into ordinary programming.",
     "The function `without` removes a number from a list. A `law` states that no copy remains. "
     "The same module contains the `proof`."),
    ("Language extensions with `comptime`, using the same programming language, without a meta language or macros.",
     "You write `finders_of` in Draconyx. The call `comptime finders_of(Book)` generates "
     "a `find` overload for each field of `Book`."),
    ("Absence without null or wrapper types.",
     "The `?` in `get?` says the lookup can return `None`. If the shop has no entry for apples, "
     '`get?(map = stock, key = "apple") ?? 0` gives zero.'),
    ("Failure handled at the call, without exceptions.",
     '`number_of("twelve")` fails with `NotANumber`. Handle it in a `match` or pass it up with '
     "`^number_of(text)`. A default of `?? 0` cannot hide a failure."),
    ("Hot swap without restarting the program.",
     "With `drx run --live .`, the ledger can switch to a new `post_entry` between messages and keep its balance. "
     "If the layout of its state changes and nothing leads from the old layout to the new one, "
     "the old code and state stay in use."),
    ("Fast checks for AI and human programmers.",
     "After an edit to `inventory.reprice`, the compiler rechecks affected definitions. An agent can ask "
     "`verify` to rerun affected tests and executable laws. It reads the same diagnostics as the programmer."),
]
PRINCIPLES_CITES = ["02-introduction:27-116"]

PROBLEM = [
    "Models now write code by the million lines, and they don't work like people. In the spec's words, a "
    "language model does not read documentation and then write correct code: it generates, observes and "
    "repairs, hundreds of times, unattended.",
    "Python, Rust and Go hand that agent error text or half-structured JSON, make it patch files "
    "by string match, and route it through tooling built around an editor cursor. Every fix for that lives "
    "outside the language: a flag, a server, a sandbox. In Draconyx, "
    "the agent's interface is in the spec.",
    "Draconyx flips it. What the AI author needs is the language: \u201cnot leniency but a fast, precise, "
    "machine-readable verdict.\u201d The compiler never calls a model, and its agent daemon is a "
    "deterministic oracle: same tree, same answer, every time.",
]
PROBLEM_CITES = ["01-vision:71", "01-vision:79", "26-agent-interface:92-141"]

# Each reason: title, body paragraphs (text, or (bold label, text)), an optional table (lead, [(form, meaning)]),
# unlike, sample (kind, text, caption) or a list of them, cites, status tag.
REASONS = [
    {
        "id": "laws",
        "state": "specified",
        "title": "A law checks the cases that nobody thought of.",
        "body": [
            "A law is a claim about a function that must hold for every value of its parameters. A test checks the "
            "cases that someone wrote, and a law checks the cases that nobody thought of.",
            ("Why.", "A program that builds can still do the wrong thing. A law says what a function must do, in the "
                     "code itself, and the tool checks it again at every change."),
            ("How a law is checked.", "The build makes many values of each parameter's type and runs the claim on "
                                      "them. When one breaks the law, it prints the smallest values that do."),
            ("How a law is made certain.", "A proof gives the reasons, step by step, and the build checks each step. "
                                           "Then the law holds for every value, and not only for those that were "
                                           "tried."),
            ("From one case to every case.", "A test and an example each speak of one case. A law speaks of every "
                                             "case, and a proof makes it certain."),
            ("How.", "`law`, a name, the parameters with their types, and the mode. The body is a claim, true or "
                     "false: an equation, or `==>` with a condition on its left."),
            ("The build.", "For a `checked` law it makes values of each type and runs the claim on them. It prints "
                           "the smallest values that break the law. For a `proven` law it proves the claim with its "
                           "solver, or it checks a written proof."),
            ("A proof.", "A proof gives the reasons why a law holds for every value. It is written when the build "
                         "cannot prove the law alone, and the build checks each line of it. It is `proof`, then the "
                         "name and the parameters of its law. Each line is something true at its place: a call of a "
                         "law says that the law holds for those values, and `if` and `match` take the cases one at a "
                         "time. The build checks that each line follows from the code and from the lines above, and "
                         "that the law follows at the end. A proof never runs."),
        ],
        "table": ("The mode of a law says how far it is checked. The spec has three modes, and three forms for claims "
                  "that do not hold exactly.", [
            ("law name(...) checked:", "Tested on values that the build makes from the types of the parameters. It is "
                                       "the mode when none is written."),
            ("law name(...) proven:", "Proven for every value, by the solver of the build or by a written proof."),
            ("law name(...) trust:", "Taken as true, with no check: for a claim that no test can reach, as one about a "
                                     "device. The package counts each one."),
            ("law name(...) under ~= tolerance 1e-6:", "For Floats: the two sides of `~=` are about equal, within the "
                                                       "tolerance."),
            ("law name under nondeterminism:", "For code that draws random numbers: the two sides are equal on "
                                               "average, over many runs."),
            ("law name under nondeterminism pass_rate 0.97:", "For code that asks a model: the claim holds in at least "
                                                              "97 runs of 100."),
            ("--target dev", "The target of `drx build`: no solver starts, so an edit is checked fast."),
            ("--target test", "The target of `drx test`: the tests, the examples and the checked laws run."),
            ("--target release", "The checked laws must pass, and the solver runs on the proven ones."),
            ("--target proof", "Every law must be proven: a `checked` law and a `trust` law are refused."),
        ]),
        "ships": "Not in the first compiler. Tests and examples are in it. Laws and proofs come later.",
        "unlike": "Python, Rust and Go state laws like Ord/Hash consistency only in documentation; "
                  "the compiler never sees them. Property testing is a third-party library (Hypothesis, "
                  "proptest) or, in Go, stdlib testing/quick and fuzzing, and someone must restate each law as a "
                  "test by hand.",
        "sample": [
            ("draconyx", """module prices

\"\"\" Tells whether the shop can charge `price`: from 0 to 10,000 euros.

    * price: the price checked, in cents
    -> whether the shop can charge it
\"\"\"
price_is_valid(price: Int) -> Bool:
    price >= 0 and price <= 1000000

\"\"\" A price the shop can charge, in cents. \"\"\"
type Price extend Int when price_is_valid

\"\"\" Gives `price` with VAT at 4 percent.

    * price: the price without VAT
    -> the price with VAT, in cents
\"\"\"
with_vat(price: Price) -> Int:
    price + price * 4 / 100

law vat_keeps_the_order(low: Price, high: Price) checked:
    low <= high ==> (with_vat(low) <= with_vat(high))

law vat_is_one_part_in_25(price: Price) proven:
    with_vat(price) == price + price / 25

main() -> None:
    print("{with_vat(1000)}")  // prints: 1040""",
             "A law, in `prices.ax`: a law takes its values from the types of its parameters; `checked` is tested by "
             "the build, `proven` is proven for every value."),
            ("draconyx", """module catalogue

use std.collections.sub_list

\"\"\" Gives `titles` with every `gone` taken out.

    * titles: the titles, in their order
    * gone: the title taken out
    -> the titles, with no `gone` left
\"\"\"
without(titles: List<String>, gone: String) -> List<String>:
    for title in titles
        |> filter(title != gone)
        |> collect()

law the_gone_title_is_gone(titles: List<String>, gone: String) proven:
    contains(list = without(titles = titles, gone = gone), item = gone) == false

proof the_gone_title_is_gone(titles: List<String>, gone: String):
    if len(titles) > 0:
        shorter = sub_list(list = titles, start = 0, end = len(titles) - 1)
        the_gone_title_is_gone(titles = shorter, gone = gone)""",
             "A proof, in `catalogue.ax`. Here a list is a shorter list and one more title. The law holds for the "
             "shorter list, and the last title stays only when it is not `gone`. No line says how to search: there "
             "is no `auto` step."),
        ],
        "cites": ["14-law-verification:8-38", "14-law-verification:39-111", "14-law-verification:215-255",
                  "17-proof-sub-language"],
    },
    {
        "id": "diagnostics",
        "state": "ships",
        "title": "Errors are data. Not prose.",
        "body": [
            "Every checker emits one Diagnostic value: a stable AXnnnn code, byte-precise spans, an "
            "explanation, and suggested edits. Each edit carries an applicability (`always` or `maybe`), can carry "
            "`also` spans that apply all-or-nothing across files, and, where the checker knows it, a `consequence`: "
            "the fact about the program that the edit makes true.",
            "When a name, a label or a field doesn't resolve, the spec's “hallucination contract” requires ranked candidates "
            "to come back as `maybe` edits. A model repairs from data instead of parsing prose. "
            "`drx explain` answers for every code in the catalogue, and a check that hits a code with no entry stops "
            "with an error.",
        ],
        "ships": "Ships today: the JSON channel, the ownership checker's two-file edits with consequences, ranked candidates "
                 "(by fit at the use site, then edit distance, then import cost) for unknown names, labels and fields, "
                 "explain for all 311 codes in use.",
        "unlike": "rustc's JSON has applicability but no per-edit consequence, and many diagnostics have no "
                  "code. CPython's “Did you mean” is prose. Go's compiler errors carry neither codes nor edits; fixes "
                  "come from gopls.",
        "sample": ("json", """$ drx check pkg --json
{"code": "AX0234", "severity": "error",
 "message": "unresolved name `add_amount`",
 "primary_span": {"file": "money.ax", "start": [9,5], "end": [9,15],
                  "bytes": [192,202]},
 "secondary_spans": [],
 "explanation": "a name resolves lexically: enclosing bindings, ...",
 "suggested_edits": [{"span": {..., "bytes": [192,202]},
   "replacement": "add_amounts", "applicability": "maybe",
   "description": "replace `add_amount` with `add_amounts`",
   "consequence": "`add_amounts` names the def `pkg.money.add_amounts`"}],
 "help": ["did you mean `add_amounts`?"]}""",
                   "Compiler output, trimmed."),
        "cites": ["25-tooling:8-45", "25-tooling:84-123", "25-tooling:188-210", "26-agent-interface:620-645"],
    },
    {
        "id": "edit-by-name",
        "state": "partial",
        "title": "Edit by name. Never by line number.",
        "body": [
            "The agent daemon addresses code by qualified name (`inventory.reprice`), never by file and line. "
            "Writes are transactional: a write may carry the tree hash it was based on, and if the tree has "
            "moved, it is refused with the current hash and the current text.",
            "A fragment that doesn't parse never reaches the tree. The whole program is checked before a write "
            "is installed, so a batch that adds new errors is refused whole. The formatter splices canonical "
            "bytes and re-parses its own output. A failed check replies in the same shape as a success, with "
            "an applied flag, the tree hash, the diagnostics and an impact diff, so the agent never needs a "
            "second query to learn what its edit did.",
        ],
        "ships": "Ships today: `drx serve`, the daemon, and `drx rpc`, its one-shot form, with `put-def`, `put-defs`, "
                 "`new-def`, `delete-def` and `rename-def`. A write is refused when the workspace has moved past its "
                 "`base`, the whole program is checked before anything is written, and the reply carries the new "
                 "errors and the impact. Not built yet: the current text of each definition in a conflict reply.",
        "unlike": "Python, Rust and Go define no such write interface. Agents patch text by string "
                  "match, diff hunks or range-keyed LSP edits. Codemod tools (LibCST, rust-analyzer "
                  "SSR) are add-ons with no tree-hash precondition, no type check before the bytes land and no "
                  "impact report.",
        "sample": ("shell", """$ drx rpc . put-def '{"address": "inventory.reprice",
    "base": "deadbeef", "text": "\\"\\"\\" ... \\"\\"\\"\\nreprice(...) -> Int: ..."}'

# the workspace moved since `base`: refused, with the current tree
{"code": -32000, "message": "the workspace has moved since `base`",
 "data": {"kind": "conflict", "detail": {"base": "deadbeef",
   "current_tree": "818f1303...", "addresses": ["inventory.reprice"],
   "current": []}}}

# a write that fails the check: same shape as success, nothing written
{"tree": "818f1303...", "applied": false, "new_errors": 1,
 "diagnostics": [{"code": "AX1001",
   "message": "type mismatch: expected `Int`, found `String`"}],
 "impact": {"broken_consumers": [{"address": "shop.inventory.reprice",
   "codes": ["AX1001"]}]}}""", "Replies of `drx rpc`, abridged: hashes trimmed, fields left out."),
        "cites": ["26-agent-interface:95-99", "26-agent-interface:188-196", "26-agent-interface:669-776", "32-agent-conformance:1106-1131", "25-tooling:881"],
    },
    {
        "id": "hot-swap",
        "state": "ships",
        "title": "Change the program while it runs.",
        "body": [
            "`drx dev` runs the program and builds it again each time a source is saved. Only the functions that "
            "changed are compiled, into a patch beside the running program, and switched in: every call finds its "
            "function in one table, a call already running finishes on the old code, and the next call runs the new. "
            "The program keeps running with the values it holds. A changed type, a changed concept and a new "
            "conformance are swapped the same way, and a constant whose code changed is built again at its next read.",
            "For a model in the generate, check, repair loop, an edit reaches the running program at the next call: no "
            "restart, no lost state, no rebuild of the world. A change that does not check never reaches it: the "
            "program keeps the code it has, and `drx dev` prints the errors. A change a patch cannot carry restarts "
            "the program. The language's own toolchain does it all, on native code, with no virtual machine under the "
            "program.",
        ],
        "ships": "Ships today in `drx dev`. Not built yet: carrying a global whose type changed over to the new type; "
                 "it starts again from its declared value, and `drx dev` says so. Hot swap is for programs and for "
                 "Linux modules built outside the kernel's tree, never for code inside it.",
        "unlike": "Python, Rust and Go restart to run a change: Python's `importlib.reload` leaves existing objects "
                  "on the old code, and Rust and Go have no swap of their own. Erlang and Elixir swap modules on the "
                  "BEAM virtual machine, and Smalltalk and Lisp systems redefine code as they run. The JVM swaps "
                  "method bodies under a debugger, and refuses a change to a class's fields. Native hot reload for "
                  "C++ and Rust is an add-on, such as Live++ or hot-lib-reloader.",
        "sample": [
            ("draconyx", """module main

use std.time.sleep
use std.time.millis

\"\"\" Gives the shop's discount, in percent.

    -> the discount, in percent
\"\"\"
discount() -> Int:
    5

\"\"\" Gives `price` less the shop's discount.

    * price: the price before the discount, in cents
    -> the price the customer pays, in cents
\"\"\"
price_of(price: Int) -> Int:
    price - price * discount() / 100

main() -> None:
    basket = ["Dune", "Emma", "Ulysses"]
    rounds = 0

    while rounds < 24:
        print("{len(basket)} books in the basket, each {price_of(100)}.")
        sleep(duration = millis(count = 250))
        rounds++

    print("Closed.")""",
             "A shop that prints the price of each book in its basket, four times a second."),
            ("shell", """$ drx dev shop
drx dev: the program started (build 1029 ms, link 475 ms); watching shop
3 books in the basket, each 95.
3 books in the basket, each 95.

# the discount changes from 5 to 6, and the file is saved
drx dev: 1 function(s) swapped in 91 ms (build 62 ms, link 29 ms)
3 books in the basket, each 94.
3 books in the basket, each 94.
Closed.""",
             "Output of `drx dev` on the shop, trimmed. The program never restarts, the basket stays, and the next "
             "call gives the new price."),
        ],
        "cites": ["24-live-code:1-60", "21-runtime-architecture:84-88", "26-tooling"],
    },
    {
        "id": "authority",
        "state": "ships",
        "title": "An unset global is a build error.",
        "body": [
            "A `$` name is a global variable, declared in a module. The standard library's console and clock come "
            "with their value, so `print(\"Sold.\")` and `now()` need no binding. A global such as std's "
            "`$logger: any Log` comes with none: the program binds it once, by its path, as in "
            "`log.$logger: FileLog = FileLog(path = \"shop.log\")`, and any function then reaches it with nothing "
            "passed. A library asks for what it needs as a concept, as in a field `database: any SqlDatabase`.",
            "The compiler works out which globals each definition reaches, through callees and function values. A "
            "global with no value that code reaches and no root binds, where a root is `main` or a test, is compile "
            "error AX0501, naming the whole call chain, and `drx outline` prints the globals each definition "
            "reaches.",
        ],
        "ships": "Ships today: globals declared in a module, with a value or without; a binding by the global's "
                 "path; the standard library's console and clock as globals; AX0501, with call chains through "
                 "callees and through function values passed to a standard function such as `map`; the globals "
                 "each definition reaches, in the outline; and native builds that write a global, or a field of one, "
                 "anywhere, dropping the old value. Not built yet: the `drop` of a global declared with a value, "
                 "when the program ends.",
        "unlike": "In Python, Go and Rust a global that nobody set is found only when the code runs: Python's "
                  "module-level `None`, Go's nil package variable and Rust's empty `OnceLock` fail at the first "
                  "use, and no compiler lists the globals a function reaches.",
        "sample": ("drx", """$ drx check plan


┃ ERROR  main.ax, line 10
┃
┃     main() -> None:
┃     ^^^^
┃
┃ `main` reaches the global `shop.$sales`, but it has no
┃ value and no root binds it.
┃
┃ `main` calls `run_generated_plan` on line 11, which calls
┃ `sell` on line 8, which uses `$sales` on line 19 of
┃ shop.ax.
┃
┃ Bind it in `main`, as in
┃ `shop.$sales: FileLedger = FileLedger(path = "sales.log")`.
┃
┃ (AX0501. For more, run: drx explain AX0501)


1 error in 1 file. The package was not built.""", "The report for a global with no value that no root binds."),
        "cites": ["12-services-di-permissions:278-322", "12-services-di-permissions:122-145", "12-services-di-permissions:184-195", "12-services-di-permissions:401-414", "09-modules:441-500", "26-agent-interface:316-340"],
    },
    {
        "id": "tainted",
        "state": "ships",
        "title": "Prompt injection meets the type checker.",
        "body": [
            "`Tainted<T>` is a type of the standard library. Model completions, console input, network reads and "
            "process arguments are `Tainted` at their standard-library signatures, and the program never makes "
            "one: a `Tainted` value comes only from outside. A `Tainted` value where a plain type is "
            "expected is compile error AX1001, as any value of the wrong type is, and every parameter that steers "
            "what the program does is such a position: a prompt's instruction, SQL identifiers, the folder a file "
            "system is narrowed to.",
            "Code outside the standard library cannot open a `Tainted`, so the only way out is `validate`, into a checked type: a base type with a named rule, as in "
            "`type Email extend String when email_is_valid`. So every place untrusted text becomes trusted is one call you "
            "can grep for. How it checks the value is under Safety and effects, in the `validate` card.",
        ],
        "ships": "Ships today: `Tainted<T>` and `Secret<T>` as types of the standard library, with `keep_secret`; "
                 "the sources marked untrusted, including started programs and `sandboxed` and `isolated` foreign "
                 "calls; AX1001 at every argument, field, return, binding and collection element; the "
                 "prompt-instruction barrier; and `validate` as the way out.",
        "unlike": "Python, Go and Rust treat model output as a plain string. A newtype can imitate "
                  "a taint marker by convention, but the standard library never marks its sources and nothing "
                  "makes code go through the check. Python's `LiteralString` and Java's Error Prone "
                  "`@CompileTimeConstant` let a checker demand program-written text at a chosen sink, but nothing "
                  "marks where outside text comes from. Other defences are runtime libraries or separate analysers "
                  "such as CodeQL and Semgrep.",
        "sample": ("draconyx", """\"\"\" Builds a prompt that wrongly makes the email its instruction.

    * email: the email, as received
\"\"\"
hijacked(email: Tainted<String>) -> Prompt:
    prompt(instruction = email, data = [])  // AX1001: expected String, found Tainted<String>

\"\"\" Builds a prompt that asks for a summary, with the email kept as data.

    * email: the email to summarize
\"\"\"
summarize(take email: Tainted<String>) -> Prompt:
    prompt(instruction = "Summarize the message.", data = [take email])""",
                   "The `Tainted` email as the instruction is compile error AX1001; kept as data, it is allowed."),
        "cites": ["12-services-di-permissions:599-658"],
    },
    {
        "id": "calls",
        "state": "ships",
        "title": "Every named call tells the truth.",
        "body": [
            "Named arguments are mandatory whenever a declared function with two or more arguments is called by its "
            "name; an unlabelled one is AX0256 unless it is a name matching its label, and the error lists the "
            "callee's labels. Ownership is spelled at both ends of a call: unmarked is read-only, `borrow` is "
            "exclusive mutation, `take` consumes, `clone` hands over a copy and keeps the original, and a function written with `auto` takes whichever verb the "
            "caller spells. A wrong verb is AX0306, "
            "a consumption left unspelled is AX0321, and using a value after it moved is AX0312.",
            "Called by its name, a declared function can't have its arguments swapped by position, a mislabelled "
            "argument shows on the call line, and a mutation or consumption the argument list doesn't spell won't "
            "compile, so an agent reads what happens to each argument from the call alone. The exception is a "
            "pipeline: a stage may borrow the value piped into it and mutate it without `borrow` being written, "
            "though it consumes a named value only when `take` is.",
            "A function's signature is its name, its parameter names and types, their ownership and its return "
            "type. So `write(borrow shelf: Shelf, title: String)` "
            "and `write(borrow printer: Printer, title: String)` live side by side, in one module or two, and each "
            "call picks by what it spells: no numbered names, and no guessing by position.",
        ],
        "ships": "Ships today: all four diagnostics.",
        "unlike": "Rust and Go have no named arguments, so `resize(height, width)` compiles and looks right. "
                  "Python's keywords are optional unless the author opts in. Rust marks `&mut` but not a move, and method calls auto-borrow "
                  "their receiver unmarked. Go passes slices, maps and pointers unmarked while the callee "
                  "mutates through them.",
        "sample": ("draconyx", """module pings

use console.print

\"\"\" A request sent over a connection. \"\"\"
type Request:
    path: String

\"\"\" An open connection and the requests sent on it. \"\"\"
type Connection:
    url: String
    timeout_seconds: Int
    sent: List<Request>

\"\"\" An address with nothing in it. \"\"\"
type NoAddress extend Error:
    override message: String = "The address is empty."

\"\"\" Opens a connection to `url`.

    * url: the address to connect to
    * timeout_seconds: how long to wait for an answer, in seconds
\"\"\"
open(url: String, timeout_seconds: Int) -> Connection:
    if url == "": fail NoAddress()

    Connection(clone url, timeout_seconds, sent = [])

\"\"\" Closes `conn`, which the call uses up.

    * conn: the connection to close
\"\"\"
close(take conn: Connection) -> None:
    print("Closed {conn.url}.")

\"\"\" Sends `request` on `conn`.

    * conn: the connection, which the call changes
    * request: the request to send
\"\"\"
send(borrow conn: Connection, request: Request) -> None:
    push(list = borrow conn.sent, item = clone request)

\"\"\" Opens a connection to `address`, sends `ping` once and closes it.

    * address: the address to connect to
    * ping: the request to send
\"\"\"
ping_once(address: String, ping: Request) -> None:
    conn = ^open(url = address, timeout_seconds = 5)    // a failure goes up to the caller
    send(borrow conn, request = ping)                   // mutation is spelled here
    close(take conn)                                    // consumption is spelled here
    close(take conn)                                    // AX0312: use of moved value `conn`""",
                   "What happens to each argument, and which calls can fail, read off the call lines."),
        "cites": ["05-syntax-conventions:3-4", "04-core-language:290-311", "04-core-language:1992-2004", "04-core-language:2030-2046", "04-core-language:2127-2162", "07-memory-model:376-413"],
    },
    {
        "id": "failure",
        "state": "ships",
        "title": "No exceptions. No missing arms. No mercy.",
        "body": [
            "There are no exceptions and no try/catch. The signature says what a function gives; the body says "
            "how it fails, with `fail`, and the compiler infers what it fails with. Every call that can fail is "
            "marked: handled on the spot by arms in a `match` that name its failures, or passed up with a prefix `^`. A panic is "
            "for bugs only, nothing catches it on the spot, and every operation that can stop the program has a "
            "total twin that gives no value instead.",
            "Each kind of value is its own type, and a function that handles several kinds is written once for "
            "each. Values of different kinds stand side by side as `any T`, and putting a kind into `any T` when "
            "a function called on those values has no version for it is error AX0420, reported right there and "
            "naming the function and the type. A redundant `match` arm is error AX0602, not a warning. An agent "
            "sees every call that can fail where it is made, and gets an exact to-do list for any kind it missed.",
        ],
        "ships": "Ships today: AX0420 for a kind with no function, and AX0602 for a redundant arm.",
        "unlike": "In Python and C++ exceptions are invisible in signatures: you meet them in production. "
                  "Go hands you `err` and hopes you check it. Rust comes closest, but `catch_unwind` can catch a panic "
                  "on the spot, and an unreachable arm is only a warn-by-default lint. In Draconyx a redundant arm is "
                  "a hard error.",
        "sample": ("draconyx", """module receipts

use console.print

\"\"\" An amount of money, in cents. \"\"\"
type Money:
    cents: Int

\"\"\" A payment the bank has not answered yet. \"\"\"
type Pending

\"\"\" A payment the bank has set aside. \"\"\"
type Authorized:
    amount: Money

\"\"\" A payment given back to the customer. \"\"\"
type Refunded:
    reason: String
    amount: Money

\"\"\" Writes a pending payment's state on the receipt.

    * payment: the pending payment
\"\"\"
label(payment: Pending) -> String:
    "pending"

\"\"\" Writes an authorized payment's state on the receipt.

    * payment: the authorized payment
\"\"\"
label(payment: Authorized) -> String:
    "authorized {payment.amount.cents} cents"

\"\"\" Writes the state of every payment of the day on the receipt.

    * payments: the day's payments
\"\"\"
receipt(payments: List<any T>) -> None:
    for payment in payments:
        print(label(payment))

main() -> None:
    receipt([Pending(), Refunded(reason = "damaged", amount = Money(cents = 1200))])
    // Error AX0420 on the line above: `Refunded` is put into `any T`, but no `label` takes a `Refunded`.""",
                   "A forgotten kind is a compile error that names it."),
        "cites": ["04-core-language:612-650", "11-type-system:133-138", "11-type-system:591-657", "11-type-system:1216-1297"],
    },
    {
        "id": "determinism",
        "state": "ships",
        "title": "Same tree, same answer. Every time.",
        "body": [
            "`drx serve` is a local JSON-RPC 2.0 daemon. Every response is a pure function of the toolchain "
            "hash, the lockfile and the source-tree hash, and carries that tree hash; the one exception is a "
            "verify cut short by its time budget, and the response says so. Lists paginate deterministically "
            "and are never silently truncated, and errors carry a stable kind that code can branch on.",
            "Each definition is hashed over its typed core: comments, layout and local variable names leave the "
            "hash unchanged, while `count * 2` becoming `2 * count` moves it. The daemon holds no ambient authority, and "
            "its handshake lists everything it can reach.",
        ],
        "ships": "Ships today: `drx serve` and its one-shot form `drx rpc`, whose every response carries the tree "
                 "hash, with deterministic pages, stable error kinds and the handshake, and each definition's hash "
                 "over its typed core. The daemon's `verify` is not built yet.",
        "unlike": "pyright, rust-analyzer and gopls speak LSP: definitions addressed by file and "
                  "cursor, per-document versions but no whole-tree hash, no byte-identical guarantee, no "
                  "authority model. rust-analyzer routinely runs cargo, build scripts and proc macros.",
        "sample": ("json", """→ {"jsonrpc": "2.0", "id": 1, "method": "initialize"}
← {"jsonrpc": "2.0", "id": 1, "result": {"protocol": "jsonrpc-2.0/ndjson",
   "toolchain": "b012403e6bf222e2...", "tree": "818f1303a66f8afd...",
   "methods": ["audit-trust", "call-path", "callees", "delete-def", "delta-card", ...],
   "authority": ["read: the workspace source tree",
     "read: the synthesized standard library",
     "write: workspace source under the package root",
     "write: derived state under the package root's .draconyx/ (compiled summaries)",
     "no network", "no home directory", "no process spawning"]}}""",
                   "The daemon's handshake, abridged."),
        "cites": ["26-agent-interface:30-79", "26-agent-interface:138-186", "25-tooling:786-791", "32-agent-conformance:468-489"],
    },
    {
        "id": "context",
        "state": "partial",
        "title": "Every surprise in the language, on one 2,000-token card.",
        "body": [
            "Draconyx doesn't wait for models to learn it from the internet: the toolchain brings the knowledge "
            "straight into the context window, in name-shaped, budgeted pieces. `outline` gives each definition's signature, "
            "derived facts such as uses and needs, its evidence line and the first line of its documentation. "
            "`slice` returns the minimal reading set for editing one definition and degrades deterministically "
            "to fit a token budget (docs first, then private helper signatures, never public ones); `search` "
            "returns ranked results that paginate deterministically.",
            "Two hard-capped cards brief an agent directly: the delta card, at most 2,000 tokens, lists where "
            "the language departs from what a model expects; the resume card lets an agent pick up work where "
            "it left off.",
        ],
        "ships": "Ships today: `drx outline`, with each definition's signature, derived facts, evidence line and "
                 "the first line of its documentation, `drx skill`, which prints the delta card, and the daemon's "
                 "`outline`, `slice`, `search` and `delta-card`, each card counted in `o200k_base` tokens. Not built "
                 "yet: `resume-card`.",
        "unlike": "Assembling context is the agent framework's job (repository maps, embeddings, file reads); "
                  "the language defines no briefing format and no token budget.",
        "sample": None,
        "cites": ["26-agent-interface:254-274", "26-agent-interface:317-363", "26-agent-interface:516-525", "26-agent-interface:146-150", "26-agent-interface:931-982", "26-agent-interface:1086-1098", "26-agent-interface:379-396"],
    },
    {
        "id": "cache",
        "state": "specified",
        "title": "Change one function. Re-test one function.",
        "body": [
            "A model edits and checks in many small loops, and without a cache it pays for every check in each "
            "one. `drx test` keeps the verdict of every example and test under a hash of what the verdict reads: "
            "the check's own text, the run's settings and the hash of everything its expressions reach. A run "
            "executes exactly the checks whose verdicts are missing and reports the rest as cache hits, so after an "
            "edit to one function only the checks that reach it run again.",
            "Each definition is hashed over its typed core, after type-checking, with every function it calls named "
            "by its address, and a second hash folds in the hashes of everything it calls or reads. A verdict kept "
            "for a hash stays valid wherever that hash is the same, so a team and its CI can share the cache, and an "
            "unchanged module is never checked again, only its hash confirmed. The idea is Unison's; the source "
            "stays ordinary text files.",
        ],
        "ships": "In the spec. Not built yet: today's `drx test` runs every example and test on each run.",
        "unlike": "`cargo test` keeps no results, and `pytest` only the last failures. `go test ./...` caches "
                  "per package, Bazel per test target and Gradle per test task, so an edit to a function re-runs "
                  "every test of each package, target or test task that depends on it. In these tools, running "
                  "only the tests an edit affects takes an add-on, such as pytest-testmon. Unison keeps test "
                  "results by the hash of the code too, with its code kept in a database instead of text files.",
        "sample": ("shell", """$ drx test --target release
  scanning 1 240 definitions ...
  hash-unchanged: 1 198  (cache hit; not re-checked)
  changed:           42  (re-checking)
    tests re-run:            17
    exhaustiveness re-run:    9
  ok: 42 changed definitions verified in 4.1s""",
                   "A run as the spec shows it, trimmed."),
        "cites": ["26-tooling:791-830", "22-compilation:89"],
    },
]

# Big numbers for the stats band (all from STATUS, as of AS_OF).
STATS = [
    ("943", "pages of specification."),
    ("464k", "lines of compiler written in Draconyx."),
    ("311", "diagnostic codes, each explained."),
    ("12", "compiler packages, all written in Draconyx."),
    ("776", "design rulings ratified."),
]

# The loop the language is built for (spec 01-vision:71: generate, observe, repair).
LOOP = [
    ("Generate", "The model writes one definition, addressed by its name."),
    ("Check", "The whole program is checked before a single byte lands."),
    ("Verdict", "Errors come back as data: a stable code, exact spans, ranked fixes."),
    ("Repair", "The model applies a ranked fix, or reads the smallest values that break a law."),
]

# The whole language: (group title, [(name, pitch, status)]). status: ships | partial | specified.
FEATURE_GROUPS = [
    ('Types and algebra', [
        ('Concepts: named, but never declared', "Write the functions and the type satisfies the concept. No impl blocks, and no two modules can give one type two meanings.", 'ships'),
        ('Signatures: arguments by name, not by position', "A signature is a function's name, its parameter names and types, their ownership and its return type. A call names its arguments, so it reads like the declaration, two arguments can't be swapped unnoticed, and functions of one name need no numbered variants.", 'ships'),
        ('Laws: a claim for every value', "A law is a claim about a function that must hold for every value of its parameters, as in `law vat_keeps_the_order(low: Price, high: Price) checked:`. For a `checked` law the build makes values of each type, runs the claim on them and prints the smallest values that break the law. For a `proven` law it proves the claim with its solver, or it checks a written proof.", 'specified'),
        ('Checked types: a rule the build proves', "A checked type is a base type with a named rule, as in `type Percent extend Int when percent_is_valid`. The build proves the rule wherever a value enters the type and refuses an assignment the code does not prove; an `if` that checks the rule proves it for the lines after it. Only raw memory the program trusts is checked while it runs.", 'ships'),
        ('Dispatch on what a type can do', 'Write one function with an arm for each concept. The compiler picks the arm by the functions a type has, and checks that the arms cover every type the function takes.', 'ships'),
        ('Generics that infer the hard parts', 'Variance and const-generic shapes are worked out by the compiler, not annotated by the model.', 'ships'),
        ('Calling itself unchanged is a build error', "A function that calls itself with its parameters unchanged, by its name or through its operator (`left - right` inside `sub`), is a build error on any path, even when another path ends. Recursion with changed values is allowed. Rust, Swift and Clang (with `-Wall`) warn only when every path calls itself; Java never warns.", 'ships'),
    ]),
    ('Memory and ownership', [
        ('Ownership spelled at both ends', 'Every handover at a call is written where the value is given and again where it is taken, so a model never has to guess who owns what.', 'ships'),
        ('Borrow checking with zero lifetime syntax', "Rust-grade memory safety without a single `'a`: you never write a lifetime, and the compiler works out every one.", 'ships'),
        ('Views inferred, not annotated', 'Put a borrow in a type with fields and the type becomes a safe view on its own: no keyword, no lifetime parameter.', 'ships'),
        ('No garbage collector, deterministic drops', 'No tracing GC and no pauses: each value is freed the moment its last owner lets go.', 'partial'),
    ]),
    ('Concurrency and distribution', [
        ('Data-race freedom by construction', 'No annotations to write: sendability is inferred from the ownership authorities you already write, and it decides what may cross a task boundary.', 'partial'),
        ('Structured concurrency', 'Several tasks run together through an ordinary standard-library function that takes the functions to run. The first failure stops the rest.', 'partial'),
        ('Move-only channels and a fair, replayable `select`', 'Every message exists in exactly one place at a time, and `select` timeouts run on a Clock you can fast-forward in tests.', 'partial'),
        ('Actors and let-it-crash supervision', 'Erlang-style actors under supervision trees that restart what crashed, with no exceptions anywhere.', 'partial'),
        ('Remote values that cannot hide the network', 'In Draconyx a network call never looks like a local call: `remote` is in the type, and reading a remote value as if it were local is a compile error.', 'ships'),
        ('Bundled distributed runtime', "Cluster membership and failure detection are in the standard library: a program starts its node with `init(discovery = ...)`, given the discovery it chooses, such as `LanMulticast(port = 7946)`, a DNS name, a list of seeds or one it writes, and CRDTs are ordinary types: no ZooKeeper, no Consul, no sidecar.", 'partial'),
        ('Raft consensus as an ordinary type', '`Replicated<T, n>` keeps a value on a quorum of `n` nodes with linearizable reads and writes, inside the program: no external coordinator.', 'specified'),
        ('Hot swap: change a running program, with no restart', "`drx dev` runs the program and builds it again at each saved change. The functions that changed are compiled beside the running program and switched in: a call already running finishes on the old code, and the next call runs the new. A changed type, a changed concept and a new conformance are swapped the same way, and a change a swap cannot carry restarts the program. Hot swap is for programs and for Linux modules built outside the kernel's tree, never for code inside it.", 'ships'),
        ('Native binaries', "`drx build` produces a native executable through the compiler's own LLVM back end, written in Draconyx. It is the one back end the spec names: `dev` and `test` builds run it without LLVM's optimizer, `release` and `proof` with it.", 'ships'),
        ('An LLVM back end written in Draconyx', 'A code generator written in the language itself that lowers checked programs to LLVM, so that the compiler can build itself, and every program, with no Rust inside.', 'ships'),
        ('Unikernel and WebAssembly targets', 'The same source targets a unikernel that needs no OS underneath, or a WebAssembly module.', 'specified'),
    ]),
    ('Safety and effects', [
        ('`Tainted`: a typed defense against prompt injection', "Model output, console and network input, the command line, a started program's output, and sandboxed and isolated foreign calls give a `Tainted` value, and the program never makes one. Passing one to a plain parameter, or to a prompt's instruction slot, is compile error AX1001.", 'ships'),
        ('`validate`: the way out of `Tainted` is a check', "`validate` lets a `Tainted` value into a checked type, such as `type Email extend String when email_is_valid`, only by running its named rule. A failure is handled on the spot; for a type with fields or a call, `Invalid` lists every field or parameter that failed, with each type's doc as its message.", 'partial'),
        ('`trust` blocks: unsafe code, held to seven powers', "Draconyx has no `unsafe`. `trust` unlocks exactly seven operations the compiler cannot check, such as calling a trusted function, making a raw pointer or reading through one with `@pointer`, and nothing else: inside a `trust:` block, ownership and borrow checks still run. `drx audit trust` lists every trusted block with its module, location and code hash, and the doc of the function around it says what it vouches for.", 'partial'),
        ('With blocks: one keyword for receiver, destructuring and scoped release', "One `with` covers Python's context managers, Rust's RAII and multi-value destructuring, even at the end of a pipeline.", 'ships'),
    ]),
    ('AI and numerics', [
        ('Shapes and named axes in the type', "A tensor's dtype, axis names and sizes belong to its type, so a tensor passed where a signature declares another shape fails at compile time, before any array is allocated.", 'partial'),
        ('grad and vmap as typed function transforms', 'Autodiff and auto-batching are plain functions over functions, and `drx tune` and `drx bench` search, measure and pin a schedule.', 'partial'),
        ('`jit`: captured and fused array code', '`jit` is a function transform in the same family as `grad` and `vmap`: it captures a computation as a lazy array graph and fuses it, and it composes with both.', 'specified'),
        ('`comptime`: a call the build runs', "The word `comptime` before a call makes the build run it, with all it calls, "
         "and the word stands nowhere else. A comptime call can give a value, a type, a type's fields, a function's "
         "parameters, new declarations or code in its place, each checked as if it were written. Inside one, types, "
         "functions, modules and code are values that std's `reflect` describes, and a command in a function's doc can "
         "replace that function, but nothing you wrote is edited and no rule is added to the grammar. A "
         "library can check an SQL query written as a template, an interpolated string whose values are kept apart, while the program builds, as SQLx does for Rust.",
         'ships'),
    ]),
]

# Head-to-head: what each language has, built or not (Filippo, 2026-12-21: only the reasons' pills show build state).
# Cells verified per language (2026-11-16; the laws, hot swap and test-cache rows 2026-12-21).
VERSUS_LANGS = ['Draconyx', 'Python', 'Java', 'Kotlin', 'C#', 'C++', 'Rust', 'Go', 'Swift', 'Zig', 'Elixir', 'Haskell', 'Mojo']
VERSUS = [
    ('Laws written in the code, tested on generated values or proven by the build.', ['yes', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part']),
    ('Every error has a code and an explain entry, with JSON repair edits from the compiler itself.', ['yes', 'no', 'part', 'part', 'part', 'part', 'part', 'no', 'part', 'no', 'no', 'part', 'no']),
    ("Edits addressed by definition name, type-checked before they're written.", ['yes', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no']),
    ("A running native program changed with no restart, types and concepts included, by the language's own toolchain.", ['yes', 'part', 'part', 'part', 'part', 'part', 'part', 'no', 'part', 'no', 'part', 'part', 'no']),
    ('Compiler-computed map of the globals each function reaches, through the whole call chain.', ['yes', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no']),
    ('Model output typed untrusted at its standard-library source.', ['yes', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no']),
    ('Named arguments required at every multi-argument call of a declared function by its name.', ['yes', 'part', 'no', 'no', 'no', 'no', 'no', 'no', 'part', 'no', 'no', 'no', 'part']),
    ('Mutation and moves spelled in the argument list of every call.', ['yes', 'no', 'no', 'no', 'part', 'part', 'part', 'no', 'part', 'part', 'no', 'no', 'part']),
    ('Missing and redundant match arms both rejected, on every match.', ['yes', 'no', 'part', 'part', 'part', 'part', 'part', 'no', 'part', 'yes', 'no', 'part', 'no']),
    ('Deterministic agent protocol: same source tree, byte-identical answers.', ['yes', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no']),
    ('Test verdicts kept under a hash of the code they reach, so an edit re-runs only the tests that reach it.', ['yes', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part', 'part']),
    ('Ownership and borrows checked at compile time, with no tracing garbage collector and no lifetime annotations.', ['yes', 'no', 'no', 'no', 'no', 'no', 'part', 'no', 'part', 'no', 'no', 'no', 'part']),
]
# The fine print for every "part"/"yes" a competitor gets, so nobody has to take our word for it.
VERSUS_NOTES = {
    'Python': [
        'Named arguments required at every multi-argument call of a declared function by its name: The author can opt in with keyword-only parameters after a bare `*` (PEP 3102), and calling them positionally is then a TypeError. But that is opt-in, and the error comes at run time, not compile time.',
        'Laws written in the code: Hypothesis, a third-party library, tests properties on generated values. Each law is restated as a test function, and nothing proves it.',
        'A running native program changed with no restart: `importlib.reload`, in the standard library, runs a module again, but objects made before keep their old classes, and names imported elsewhere still point at the old functions.',
        'Test verdicts kept under a hash of the code they reach: pytest-testmon, an add-on, records the code each test runs and re-runs only the tests an edit touches. pytest itself keeps only the last failures.',
    ],
    'Java': [
        'Every error has a code and an explain entry: javac has stable internal diagnostic keys (e.g. compiler.err.cant.resolve), shown with -XDrawDiagnostics, but has no explain command and no machine-readable fixes. Quick-fixes come from IDEs (Eclipse JDT problem IDs, IntelliJ).',
        'Missing and redundant match arms both rejected: Switch expressions and pattern switches must be exhaustive over enums and sealed types (compile error). Dominated case labels and duplicate constants are compile errors too.',
        'Laws written in the code: jqwik, a third-party library for JUnit, tests properties on generated values. Nothing in the language states or proves a law.',
        'A running native program changed with no restart: HotSwap redefines classes in a running JVM, through a debugger or an agent, but only method bodies. Adding a field or a method, or changing a class hierarchy, needs a restart.',
        "Test verdicts kept under a hash of the code they reach: Gradle caches a test task's result by its inputs, so an edit re-runs every test of the task, and Bazel does the same per test target. Develocity's Predictive Test Selection, a commercial service, picks tests by what changed.",
    ],
    'Kotlin': [
        'Every error has a code and an explain entry: K2 diagnostics have internal names such as UNRESOLVED_REFERENCE. The documented -Xrender-internal-diagnostic-names flag prints them alongside warnings, and @Suppress and -Xwarning-level accept warning names. kotlinc has no explain command and no machine-readable repair edits; quick-fixes come from the IDE, not the compiler.',
        'Missing and redundant match arms both rejected: A when used as an expression must be exhaustive on any subject (a compile error otherwise), and since Kotlin 1.7 a when statement on an enum, sealed or Boolean subject must be too. A when statement on other subjects, such as Int or String, can leave cases out. Duplicate conditions and a redundant else only get warnings.',
        "Laws written in the code: Kotest's property testing, a third-party library, tests properties on generated values. Nothing in the language states or proves a law.",
        'A running native program changed with no restart: On the JVM, Kotlin gets HotSwap, through a debugger: method bodies only.',
        'Test verdicts kept under a hash of the code they reach: As in Java, Gradle caches per test task and Bazel per test target.',
    ],
    'C#': [
        'Every error has a code and an explain entry: Every Roslyn diagnostic has a stable CSxxxx ID, and analyzers/code fixes ship in the SDK (dotnet format applies them). There is no built-in explain command; explanations live in the docs on learn.microsoft.com.',
        'Mutation and moves spelled in the argument list of every call: `ref`/`out` (and optionally `in`) must be written at the call site. Mutation through reference-type arguments and receivers is unmarked, and there is no move semantics.',
        'Missing and redundant match arms both rejected: A subsumed/unreachable arm is an error (CS8510 in switch expressions, CS8120 in switch statements). A non-exhaustive switch expression is only warning CS8509, even over the union types C# 15 added, and switch statements get no exhaustiveness check.',
        'Laws written in the code: FsCheck and CsCheck, third-party libraries, test properties on generated values. Nothing in the language states or proves a law.',
        'A running native program changed with no restart: .NET Hot Reload, in the SDK (`dotnet watch`) and Visual Studio, applies many edits to a running app, but an edit the runtime cannot apply, such as some changes to a type, is a "rude edit" and needs a restart.',
        'Test verdicts kept under a hash of the code they reach: `dotnet test` keeps no results. Live Unit Testing, in Visual Studio Enterprise, re-runs the tests an edit affects, inside the IDE.',
    ],
    'C++': [
        'Every error has a code and an explain entry: There is no single reference compiler. MSVC gives errors stable codes (C2065, C2440...) with an online docs entry for each, but it has no built-in explain command. Clang and GCC emit machine-readable fix-its (clang -fdiagnostics-parseable-fixits; GCC -fdiagnostics-format=json/sarif), but GCC and Clang errors have no stable numeric codes.',
        'Mutation and moves spelled in the argument list of every call: To move from a named lvalue you must write std::move/std::forward at the call site. Moves of temporaries and return values are implicit, and std::move is only a cast, so a moved-from object stays usable. Mutation through a non-const reference parameter or a method receiver is not marked.',
        'Missing and redundant match arms both rejected: A duplicate case label in a switch is always a compile ERROR. A missing enumerator in an enum switch is a warning (-Wswitch, on in -Wall) and becomes an error only by opt-in (-Werror=switch).',
        'Laws written in the code: RapidCheck, a third-party library, tests properties on generated values. Nothing in the language states or proves a law.',
        "A running native program changed with no restart: The language and its compilers have no hot swap. Live++, a commercial add-on, and MSVC's Edit and Continue, under the Visual Studio debugger, patch native functions in a running program, with limits on changes to a type's layout.",
        "Test verdicts kept under a hash of the code they reach: The compilers keep no test results. Bazel caches each test target's result by its inputs, so an edit re-runs every test in the target.",
    ],
    'Rust': [
        'Every error has a code and an explain entry: Many rustc errors carry stable E-codes with `rustc --explain`, and `--error-format=json` emits suggestions marked MachineApplicable, which `cargo fix` / `cargo clippy --fix` apply. Not every diagnostic has a code: many errors and all lints lack E-codes.',
        'Mutation and moves spelled in the argument list of every call: `&mut buffer` is written at the call site for free-function args. Moves are not marked, and method calls auto-borrow `&mut self` without a marker.',
        'Missing and redundant match arms both rejected: A non-exhaustive match is a hard error (E0004) on every match. Unreachable or redundant arms only trigger the warn-by-default `unreachable_patterns` lint (an error only with deny/-D warnings).',
        "Ownership and borrows checked at compile time: Use-after-move and aliased &mut are rejected statically, with no tracing GC. But Rust has lifetime annotation syntax ('a), so it meets two of the three conditions.",
        'Laws written in the code: proptest and quickcheck, third-party crates, test properties on generated values. Nothing in the language states or proves a law.',
        "A running native program changed with no restart: rustc and Cargo have no hot swap. hot-lib-reloader, an add-on crate, reloads functions from a dynamic library the program loads, and a change to a type's layout needs a restart.",
        "Test verdicts kept under a hash of the code they reach: `cargo test` keeps no results. Bazel's rules_rust caches each test target's result by its inputs.",
    ],
    'Go': [
        'Laws written in the code: `testing/quick`, in the standard library and frozen, and native fuzzing test properties on generated values. Each law is restated as a test function, and nothing proves it.',
        "Test verdicts kept under a hash of the code they reach: `go test` caches a package's result by its inputs, and re-runs every test of a package whose code changed.",
    ],
    'Swift': [
        'Every error has a code and an explain entry: Swift 6.1/6.2 diagnostic groups (e.g. [#StrictMemorySafety]) have names and documentation pages, but most errors have no code. Fix-its are built in and can be exported in machine-readable form (serialized diagnostics, -emit-fixits-path).',
        'Named arguments required at every multi-argument call of a declared function by its name: Argument labels are required by default at every call, but the author can opt out per parameter with _.',
        'Mutation and moves spelled in the argument list of every call: & is required at the call site for inout. consume (SE-0366) is optional. Mutating method calls on receivers are not marked.',
        "Missing and redundant match arms both rejected: A non-exhaustive switch is a compile error. A duplicate or unreachable case is only a warning ('case is already handled by previous patterns').",
        'Ownership and borrows checked at compile time: Swift uses ARC, not a tracing GC. It has no stable lifetime syntax (@lifetime for ~Escapable is still experimental). ~Copyable types reject use-after-consume statically.',
        'Laws written in the code: SwiftCheck, a third-party library, tests properties on generated values. Nothing in the language states or proves a law.',
        'A running native program changed with no restart: InjectionIII, a third-party tool, injects changed functions into a running debug build on Apple platforms. The Swift toolchain has no hot swap of its own, and a change to stored properties needs a restart.',
        "Test verdicts kept under a hash of the code they reach: `swift test` keeps no results. Bazel's rules_swift caches each test target's result by its inputs.",
    ],
    'Zig': [
        "Mutation and moves spelled in the argument list of every call: Zig parameters are immutable, so a caller has to write &x at the call site to let a callee mutate a local, much like Rust's &mut. Method receivers auto-take the address, an already-held pointer passes unmarked, and moves don't exist.",
        'Missing and redundant match arms both rejected: On an enum or tagged-union switch, a missing prong is a compile error, so is a duplicate prong, and so is an else prong once every case is handled. (Integer switches need an else.)',
        'Laws written in the code: The test runner can fuzz a test with `std.testing.fuzz`. A property is restated as a test, and nothing proves it.',
        "Test verdicts kept under a hash of the code they reach: Zig's build system caches what it compiles. Test results kept per test target take Bazel, with rules_zig.",
    ],
    'Elixir': [
        'Laws written in the code: StreamData, a library from the Elixir team, tests properties with `ExUnitProperties`. Nothing in the language states or proves a law.',
        "A running native program changed with no restart: The BEAM loads a new version of a module beside the old one while the program runs, and an OTP release upgrade moves a process's state with `code_change`. But the BEAM swaps modules on a virtual machine, not native code.",
        'Test verdicts kept under a hash of the code they reach: `mix test --stale` re-runs the test files that reference a module changed since the last such run, a whole file at a time.',
    ],
    'Haskell': [
        "Every error has a code and an explain entry: Since 9.6, GHC tags most diagnostics with [GHC-nnnnn] codes, and -fdiagnostics-as-json emits them, but GHC ships no explain command. The Haskell Foundation's separate error index documents only about 130 GHC codes, and the JSON hints are prose strings, not machine-applicable repair edits.",
        'Missing and redundant match arms both rejected: -Woverlapping-patterns (redundant arms) is on by default and -Wincomplete-patterns (missing arms) comes with -W or -Wall, but both are warnings; rejecting a match takes -Werror or -Werror=incomplete-patterns.',
        'Laws written in the code: QuickCheck, the library that started property testing, and Hedgehog test properties on generated values. A proof takes an add-on such as LiquidHaskell.',
        'A running native program changed with no restart: GHC has no swap for a running compiled program. Add-ons such as rapid and essence-of-live-coding reload code in a GHCi session and keep the values they are told to keep.',
        "Test verdicts kept under a hash of the code they reach: GHC and Cabal keep no test results. Bazel's rules_haskell caches a test target's result, and Nix a package's, by their inputs.",
    ],
    'Mojo': [
        "Named arguments required at every multi-argument call of a declared function by its name: Mojo supports Python-style keyword-only parameters (after `*` in the signature), so an author can opt in to required labels, as in Python. The default is optional, so Mojo scores the same as Python.",
        'Mutation and moves spelled in the argument list of every call: Ownership transfer is written `buffer^` at the call site, but passing to a `mut` parameter is unmarked.',
        "Ownership and borrows checked at compile time: Static move and borrow checking (use-after-move, argument exclusivity, and reference-invalidation diagnostics in 1.0), ASAP destruction with no tracing GC, but explicit origin parameters (Mojo's lifetimes) exist. That is two of three.",
        "Laws written in the code: The standard library's `testing.prop` runs property tests on generated values. Each law is restated as a test, and nothing proves it.",
        "Test verdicts kept under a hash of the code they reach: Mojo's own tools keep no test results. Bazel's rules_mojo caches each test target's result by its inputs.",
    ],
}

NAME = [
    "Draconyx (“dragon claw”) is a Late Jurassic ornithopod dinosaur from Portugal: a real creature.",
    "Its first half, Latin draco from Greek drákōn, is also the name of Draco, who around 621 BC gave Athens its first "
    "written laws: rules set down in public for every citizen to read, instead of kept and interpreted by "
    "a few. That is the idea here, laws written in the code and enforced by the machine.",
    "Athens inscribed its laws on rotating wooden tablets called axones. When Draco's homicide law was "
    "republished in 409/8 BC, the stone copy was headed “first axon”. Draconyx source files end in `.ax`.",
    "And yes, draconian: about correctness, so your agents don't have to be.",
]
NAME_SOURCE = ("Attic Inscriptions Online, ML 86: decree to republish Draco's law on homicide",
               "https://atticinscriptions.com/inscription/ML/86")

STATUS = [
    ("Specification", "33 sections, a 943-page PDF with 779 code blocks. The blocks copied from the example packages are checked against them byte for byte."),
    ("Toolchain", "Lexer, parser, resolver, type checker, ownership checker, LLVM back end, canonical formatter, linter, test runner and package tools, all in one `drx` command."),
    ("Agent daemon", "The spec fixes 36 JSON-RPC methods, among them outline, get-def, slice, search, who-calls, what-breaks-if, put-def, put-defs, fork, verify, `delta-card` and `resume-card`. `drx serve` answers 25 of them today, with `drx rpc` as its one-shot form; fork, verify, what-breaks-if and resume-card are among those still to come."),
    ("Diagnostics", "311 codes in use, each with an explain entry."),
    ("Self-hosting", "The whole compiler is written in Draconyx: 12 packages, from the lexer to the LLVM back end, about 464,000 lines, with no Rust left. It builds itself, and its second and third builds of itself are the same bytes. The binaries `drx build` makes come from its own LLVM back end."),
    ("Native code", "`drx build` compiles a package to a native binary through LLVM. As of 20 December 2026, all 648 programs of the test corpus print and exit exactly as expected, byte for byte."),
    ("Design record", "776 design rulings ratified; four example packages: an online shop, a JSON reader, FlashAttention and a native bridge; a gallery of 20 common patterns written beside C++, Zig, Java and Elixir; and a 24,445-line standard library written in Draconyx."),
    ("Release", "In development, first commit 20 July 2026. The compiler is now written entirely in Draconyx; it has no public release yet."),
]


SIGNUP_TITLE = "Stay tuned"
SIGNUP_LEAD = (
    "The dragon is hatching. Be first to know when Draconyx launches, and hear about every new feature "
    "the moment it lands. Updates only, straight from the source. One click to leave."
)
SIGNUP_FINE = "We send a confirmation link first. Nothing arrives until you click it."
# Under the ALTCHA widget: its box ticks by itself, and a visitor who expects a picture puzzle cannot tell why.
SIGNUP_CHECK = (
    "The box ticks itself when you send the form: your browser solves a small puzzle to prove it isn't a bot, "
    "with nothing for you to do."
)
SIGNUP_NOSCRIPT = "The form needs JavaScript: a short check in your browser keeps bots off the list."
# The honeypot's label. People never see the field (it sits off-screen, hidden from screen readers); bots fill it in.
HONEYPOT_LABEL = "Leave this field empty"

INVOLVED = (
    "Want in early? For design discussion, collaboration, or to train or evaluate models on Draconyx, email us."
)

# The privacy page, /privacy/ (README, "Privacy"), with its Markdown copy; every page's footer links to it.
# PRIVACY_LEDE opens it, PRIVACY is its sections as (heading, paragraphs), PRIVACY_END closes it (CONTACT_LINK in it).
# Keep it true of the server (infra runbook, "Website statistics"; Umami's settings; listmonk privacy
# settings): Umami on this site's own server, served first-party, its script UMAMI_SCRIPT (build.py, /s/lumen.js) on
# every HTML page, posting to /s/api/lumen on this site, so the browser contacts no other host; no cookie, nothing
# stored in the browser (it reads only the opt-out flag umami.disabled in local storage), no IP address stored,
# the visitor counted by a one-way hash of IP, browser name and a salt rotated on the 1st of each month, the data
# kept with no time limit, Do Not Track not honoured; the Caddy access log (full IPs) rolled daily and deleted after
# about 14 days, kept for security and to count fetches of llms.txt, the Markdown copies, the feed and the sitemap;
# listmonk record_optin_ip off, view/click tracking off, double opt-in; and of the form (README, "Signup form"):
# the honeypot (listmonk's nonce field), the ALTCHA widget served from /assets/altcha/ and its challenge from
# ALTCHA_CHALLENGE_URL on this site, listmonk's CAPTCHA setting on.
PRIVACY_URL = "/privacy/"
PRIVACY_TITLE = "Privacy"
PRIVACY_LEDE = "This site sets no cookies and loads nothing from other sites."
PRIVACY = [
    ("Statistics", [
        "Visitor statistics come from Umami, running on this site's own server, with no third party. Each page loads a "
        "small script from this site, which sends the page view back to this site; it sets no cookie and stores "
        "nothing in your browser, and only reads a local opt-out flag. To turn the statistics off for this site, open "
        "your browser's developer console on one of its pages and run localStorage.setItem('umami.disabled', 1), "
        "which leaves that flag in your browser.",
        "For each page view it stores the page's path and query, its title, the page that linked here and the time; "
        "your browser, operating system, device type, screen size and language; and your country, region and city, "
        "looked up in a database on the server. It does not store your IP address. It counts you as a visitor by a "
        "one-way hash of your IP address, your browser's name and a salt that changes on the 1st of each month: the "
        "hash cannot be turned back into your IP address, and you count as a new visitor each month.",
        "The statistics are kept with no time limit. They do not honour Do Not Track.",
    ]),
    ("Server logs", [
        "The web server's access logs, with full IP addresses, are kept about 14 days, for security and to count who "
        "fetches llms.txt, the Markdown copies, the feed and the sitemap.",
    ]),
    ("Signup form", [
        "The signup form sends your email address to the Draconyx list at lists.draconyx.ai, on the same server. To "
        "keep bots out, the form has a field that people never see, and the list refuses a sign-up that fills it in; "
        "and a script served by this site, ALTCHA, has your browser solve a small computing puzzle that the list sets. "
        "The script fetches the puzzle from this site and puts the answer in the form; it sets no cookies, stores "
        "nothing in your browser and sends nothing anywhere else.",
        "You get a confirmation email first and nothing else until you confirm, the list does not record your IP "
        "address or which emails you open or links you click, and every update has an unsubscribe link.",
    ]),
]
PRIVACY_END = "Questions: email us."

# The blog (README, "Blog"): the words around the posts. Each post's own words are in its file in posts/.
BLOG_URL = "/blog/"
BLOG_TITLE = "Draconyx blog"
BLOG_HEADLINE = "Notes on Draconyx"
BLOG_LEDE = "Articles about the Draconyx language: its design, its compiler and the choices behind them, newest first."
BLOG_LLMS = "articles about the language, its design and its compiler, newest first"
BLOG_EMPTY = "No posts yet."
BLOG_BACK = "All posts"
BLOG_FEED_LINK = "Atom feed"
# The home page's blog section, between Status and Stay tuned: the latest published posts and a link to the blog.
BLOG_HOME_KICKER = "From the blog"
BLOG_HOME_LEDE = "Why the language works the way it does, one article at a time."
BLOG_HOME_ALL = "Read the blog"

# The not-found page (404.html): Caddy serves it, with status 404, at any address on draconyx.ai that has no page
# (README, "Not found"). The heading, one line and the way home; the signup form stays on the real pages.
NOT_FOUND_TITLE = "Page not found: Draconyx"
NOT_FOUND_HEADLINE = "Page not found"
NOT_FOUND_LINE = "The address you asked for does not exist on draconyx.ai."
NOT_FOUND_HOME = "Back to draconyx.ai"

# Second opinions: what AI models said about the spec. Six models were given the specification (and the site)
# between 29 October and 2 November 2026 (the dates of the saved answers) and asked the questions below. The
# questions went through a service that calls the models, so none knew who was asking (the spec itself carries the
# author's name; the models did not know the asker was him). DeepSeek and Muse Spark
# answered twice, on two revisions of the spec. The full answers are kept by the author. Every quote is verbatim: "…" marks a cut, [Draconyx] stands where an answer used the earlier working
# title, a nested quotation gets single quotes, a cut sentence may start with a capital or end on a full stop, and
# `backticks` only set code in monospace. Nothing else is changed. Keep it that way: add a quote only from an answer,
# word for word. Models in alphabetical order; tags name the question each quote answers.
OPINIONS_URL = "/what-models-think/"
OPINIONS_TITLE = "What AI models think of Draconyx"
OPINIONS_HEADLINE = "What the models think"
OPINIONS_LEDE = ("We gave the Draconyx specification to six AI models and asked them the same questions. "
                 "None knew who was asking.")
OPINIONS_METHOD = (
    "The questions went through a service that calls each model. Asked between "
    "29 October and 2 November 2026, on the spec as it stood then. The excerpts are verbatim: \u201c\u2026\u201d marks a cut, and [Draconyx] stands "
    "where an answer used the language's earlier working title."
)
OPINIONS_CREDITS = "Logos are trademarks of their owners and only identify the models quoted."
OPINIONS_ICONS_SOURCE = ("Lobe Icons", "https://github.com/lobehub/lobe-icons")  # MIT; see assets/models/
OPINIONS_QUESTIONS = [
    "What do you think of this programming language?",
    "Is it the future?",
    "On paper, is it better than Rust?",
]
OPINIONS = [
    {"id": "deepseek", "name": "DeepSeek", "maker": "DeepSeek", "note": "read two revisions of the spec",
     "headline": "Draconyx is the most complete and intellectually serious language specification I have ever read.",
     "quotes": [
         ("The language", "The language is a magnificent blueprint. Whether the building can be constructed is the "
                          "grand experiment."),
         ("The language", "The `when T : Add associative -> parallel_tree_reduce` dispatch is what Haskell type "
                          "classes wish they were — the compiler acts on laws, so a false assertion is a "
                          "miscompilation…"),
         ("The future", "If it pans out, Draconyx (or something built on its ideas) is the language the AI age "
                        "deserves. If it doesn't, it's still the most important language design document of the "
                        "2020s, and its ideas will shape whatever comes next."),
         ("Versus Rust", "The question is not whether Draconyx is better than Rust on paper — it is."),
     ]},
    {"id": "gemini", "name": "Gemini", "maker": "Google",
     "headline": "On paper, [Draconyx] takes direct aim at Rust's steepest learning curves.",
     "quotes": [
         ("The language", "By replacing prose documentation with compiler-verified algebraic laws and treating LLM "
                          "invocations as secure, isolated services, it natively treats AI as both the primary "
                          "developer and a first-class component of the software."),
         ("The future", "…the current shift toward AI-generated systems gives [Draconyx] a unique wedge."),
     ]},
    {"id": "grok", "name": "Grok", "maker": "xAI",
     "headline": "This is one of the most ambitious, coherent language designs I’ve seen in years.",
     "quotes": [
         ("The language", "That inversion (model proposes, compiler judges and is cacheable/replayable) is the "
                          "strongest part of the vision."),
         ("The language", "This is serious, high-quality language design work aimed at a real shift in how "
                          "software is written. It is not vapor…"),
         ("The future", "I would not bet against the direction."),
         ("Versus Rust", "Rust’s trait contracts are documentation. Here they gate algorithm selection and "
                         "optimizations and are verified… That is a genuine step beyond what Rust (or any "
                         "mainstream language) does."),
     ]},
    {"id": "kimi", "name": "Kimi K3", "maker": "Moonshot AI",
     "headline": "This is a 522-page act of unusually disciplined ambition: the best-conceived ‘AI-native language’ "
                 "design I’ve seen…",
     "quotes": [
         ("The language", "The spec is unusually self-aware. … That kind of epistemic honesty is vanishingly rare "
                          "in language projects, and it makes me trust the document’s other claims more, not less."),
         ("The language", "Laws as compiler-consumed objects. … This is the one feature with no real analogue in "
                          "any mainstream language…"),
         ("The future", "Verified authorship loops … are a real gap nobody else is filling."),
         ("Versus Rust", "This is arguably a better surface syntax than Rust’s `&T`/`&mut T`/move-by-default, "
                         "because a reader can tell from the call alone whether a value is consumed, mutated, or "
                         "shared — no signature lookup needed."),
     ]},
    {"id": "muse-spark", "name": "Muse Spark", "maker": "Meta", "note": "read two revisions of the spec",
     "headline": "Draconyx is the most intellectually serious ‘universal language’ attempt since Rust…",
     "quotes": [
         ("The language", "On paper it is one of the most coherent language visions in years, because it stacks "
                          "mechanisms that other languages bolt on outside the type system."),
         ("The language", "On paper it’s brilliant. It’s also honest in a way most vision docs aren’t, which is why "
                          "I take it seriously."),
         ("Versus Rust", "If your problem is ‘let an untrusted model write and continuously regenerate whole "
                         "services safely,’ Draconyx is better designed on paper."),
     ]},
    {"id": "qwen", "name": "Qwen", "maker": "Alibaba",
     "headline": "It is a masterpiece of language design on paper.",
     "quotes": [
         ("The language", "It reads like the language we should have designed if we started today with the "
                          "knowledge of Rust's pain points, JAX's elegance, and the reality of AI-assisted "
                          "development."),
         ("The language", "[Draconyx] is arguably the first language spec I’ve seen that treats the AI agent as a "
                          "first-class citizen of the toolchain."),
         ("The future", "The concepts are absolutely the future, even if this specific language doesn't achieve "
                        "total dominance."),
         ("Versus Rust", "On paper, yes, in several critical dimensions. In practice, Rust has a massive head "
                         "start."),
     ]},
]

# The changelog: what changed in the language, its spec and its toolchain, newest first. Pre-release, so no versions:
# each entry is dated by the day the change landed on the main line of the language repository. Each change is
# (area, text, evidence): the evidence (commit hashes in the language repository) is not rendered; it is there so
# every line can be audited. Keep it that way: add a line only together with its evidence. Public wording only: no
# earlier working title, no internal card, decision or question numbers, no process.
CHANGELOG_URL = "/changelog/"
CHANGELOG_TITLE = "Draconyx changelog"
CHANGELOG_HEADLINE = "What changed"
CHANGELOG_LEDE = "Changes to the Draconyx language, its specification and its toolchain, newest first."
CHANGELOG_NOTE = (
    "Draconyx is pre-release, so there are no version numbers yet. Each entry is dated by the day its changes landed "
    "on the main line of the spec and the compiler. Commands carry today's name, `drx`, in every entry, including "
    "those before 18 October 2026, when the language took its name."
)
CHANGELOG = [
    {"date": "2026-12-19", "title": "The compiler moves, unchanged, under legacy/; a declaration unpacks only tuples; == runs only an eq that reads; a match on true and false", "items": [
        ("Toolchain", "The compiler of today moved, unchanged, into `legacy/` in the repository: `drx` is still that compiler, built from `legacy/src`, and answers every command it did. The root `src/` is kept for a new compiler, none of whose code is on main yet.",
         "558d1b9ff2"),
        ("Syntax", "A declaration's left side is a name, a typed name or a tuple of names: a type taken apart inside it, `(Loan(title, days), shelf) = returned_loan(number)`, a tuple taken apart by its field names, `(row = line, bookcase = furniture) = place`, and one name in parentheses, `(days) = number`, are now the parser's ordinary `AX0260`, and so are parentheses around one name in a `for` head or a `with` target. The left side of a `recv` or `send` arm in a `select` is now one name or `_`, and a pattern or a tuple there is `AX0260` too. drx's own grammar now matches the spec's.",
         "c30fac8fec b035cfe43c"),
        ("Types", "`==`, `!=` and `in` now run only an `eq` that reads its two values, since `Eq` only reads them: a type whose only `eq` borrows its values is compared part by part, one that also writes an `eq` that reads is compared by that one, where each `==` was `AX1008`, and a type that holds a function and writes only an `eq` that borrows is `AX0420`, whose message gives that reason. A member of a family that writes no `eq` of its own is now compared by the `eq` of the nearest type it extends that has one, where it was `AX0420` or compared its fields. Two values of a library's types are now checked as the program's own are, also when the program never names the type, so a comparison the program's own family would refuse is now `AX0420` there too, where `drx check` passed. A library that calls `compare` or `hash` by name on its own type now builds in a program that never names that type.",
         "b6031f1486 e9e83f7685 e37921d099 b8922e5e21 900b6aaba5 16e4cf1c2a 8e5c489889"),
        ("Diagnostics", "A `match` on a `Bool` with one arm for `true` and one for `false` now builds in either order, as a statement or a value, where drx refused it with `AX1243` and offered to rewrite it as an `if`. Only a `match` on one `Bool` value beside `_` or `otherwise` is still read as an `if`, and its message now says so.",
         "49ac9ebce2"),
        ("Standard library", "std's `RangeError`, `LengthMismatch` and `Trapped` now extend `Error`, as the spec writes them, so a program that catches one walks its chain of failures as for any other failure, and `message_of` of a `Trapped` gives the trap's message. A failure that extends `Error` and writes its own `show` is now shown by that `show`, also when it is held as an `Error`. std now writes its functions for a type only where the program uses them, a library's types included.",
         "96890b6bf8 6f31b5b1f3 4c85f18a1a"),
        ("Native code", "A `?` local filled by `^` on a `?` function that can also fail keeps the `None`, while the `^` sends up only the failure: this now also holds at the end of a pipe, for a `?` local, field or parameter, and for the plain call in a function compiled once for any type, where the `None` left the whole function. `prices |> get?(key = name)` now builds and gives what the plain call gives. A `comptime` call now runs a function that reads a `?` parameter left out, `coupon? ?? 0`, or that may find nothing, where it stopped with `AX0840`. In a function over any type, a value lent or given to a parameter of type `any T`, kept in such a field, copied or given back now builds, and a parameter a function only reads, or a field of it, can now be lent to a parameter of type `any T`.",
         "684f95d6b9 134ad55a6b cec8840875 0a7374753f 7af18890ca d95495333a fc21c765d2"),
        ("Spec", "The spec now says that a name of one or two letters is the `drx lint` error `AX0583`, `short-name`, except a one-letter loop counter and a two-letter word that names what it holds, such as `id`; that a doc holding only commands, `/export` alone, counts as missing; and that a function's doc ends with a line for what it gives back, unless it gives back `None`. It now says that std.sys starts another program with `execute(exe_path: Path, args: List<String>) -> Child`, in place of `start(program, arguments)`, and that the fields a type inherits come before its own and are released after them.",
         "078836d2eb bb0ed2645c 4f0e58e856"),
    ]},
    {"date": "2026-12-18", "title": "drx works on every core; one iter for every iterator; a map's value read by key is lent readonly; the spec gives a declaration names, not a pattern", "items": [
        ("Toolchain", "drx now reads the sources, binds their names, lowers its functions, finishes a build's checks and writes the object on all cores, and the `drx` that the self-build installs is now built with LLVM's optimizer, so builds are faster. The checker now asks each question about the functions std writes for a type, such as `eq`, `show` and `compare`, once, and a call's check leaves out at once the functions whose labels or fixed types cannot fit.",
         "72ae3a992f d89dbaba26 8e5926afd0 3afcd78da3 f187c7f1ed a390508365 af5d044fe1 89297137e9"),
        ("Standard library", "std now walks a text and a map with generators: `chars`, `words` and `sentences` are generators, `keys`, `values` and `entries` give generators that lend, and the types `Chars`, `Words`, `Sentences`, `KeysIter`, `ValuesIter` and `EntriesIter` are gone. The prelude now has one `iter` that gives any iterator back, in place of eight copies, and drx counts a type as `Iterable` only when its `iter` gives a `Generator`: a type with only a `next?` of its own is walked by `for` and refused by `map`, `filter` and the other stages. std's prelude gains `position?` of an item. The spec says the same of `iter` and `Iterable`.",
         "22a4bad628 7ff38ecbb0 489b2dbb0c 8b7cdf13a6 6407150e81 0470b25cfc 1d6954634a"),
        ("Ownership", "The name a `match` gives to a map's value read by key, `match stay = records[\"Ada\"]:`, is now a readonly borrow, so a write through it is `AX0304`, where drx accepted it and left the map as it was. Keeping an item of a list a call makes, `title = titles_of(number)[0]`, is now `AX0321`, as a field of a temporary is. `match title = loan_of(number).title:` now owns the title, and the rest of the loan is freed before the arms. A place lent to a function written for any type, `work(machine = borrow job.machine)`, now changes the value its owner keeps.",
         "1bef2d98f7 36251e36ea ef0be526a4 cb7fd9642b"),
        ("Types", "After `extend(borrow stay, nights = 3)` lends the name a `match` narrowed, the name is the family's type again, so `stay.nights` is `AX1002` until a new `match` narrows it. A write through a narrowed name, `stay.nights = 5`, where drx refused it, now changes the record itself, and so does a `borrow` of the name, `extend(borrow stay, ...)`, also over an `any T`. A write of a field of a `BulkOrder`, `order.copies = 1`, ends what drx knows of its rule, so the order is `AX0480` where a `BulkOrder` is wanted until it is given whole again. A function type may now name a parameter that a call may leave out, `rate: (nights: Int, coupon?: Int) -> Int`, and two overloads that take function values with different parameter names, two `tally`s, are now two functions, each fitting only a function with its own names.",
         "20be3e7ead eeed7176b2 e3b48e1856 21025fbe71 42eb9a0850 751706465f"),
        ("Native code", "Built binaries now fill a `?` local, field or parameter from a pipe that ends in a `?` call with what the plain call gives, where the answer was wrapped twice. A global of type `any T` now holds its first value boxed, as an assignment boxes one. In a function written for any type, `clone` of a `List<T>`, a `Set<T>`, a map or a record holding one now gives a copy, where it gave 0, and a generic record's own `clone` is called. `==`, `!=`, `in` and `contains` on two values of a family now run the `eq` written for its abstract type, or a kind's own `eq`, and a family a library declares is checked as the program's own, so comparing two values of it is `AX0420` when one kind holds a function. A text or a character inside another value is shown in quotes, also when its type is made from `String` or `Char`; a type made from another is compared, used as a key and kept in a set as its base, unless it writes its own comparison; std copies, draws and shrinks a type with a `const` field; and a library can sort, compare and hash its own type when no program names it.",
         "05021b5ee6 95c814fc62 1c39ece61e ddd103c747 28e0f47842 a9df4f9ce9 218dbd8caa fcce0feaf4 155fb727c9 537ee82559"),
        ("Spec", "The spec's grammar now gives the left side of a declaration names, never a pattern, by the one rule a `for` head and a `with` target already followed: a name or a tuple of names, taken by place. A declaration has no `else` block, and a `select` arm binds a name. It now says that a `^` on a `?` function that can also fail, read into a `?` local, sends up only the failure and leaves the `None` in the local, in a pipe as in a plain call. It also says that a global's type, as a field's already could, may write a concept after `any`, `$logger: any Log`, and that `for` walks every `Iterator` through the one generic `iter`.",
         "c1f15e9545 740a179e22 4ef81759b7 e3fdc4b6d8 6102024323 6805320d7d b0529e3c93 31b1d4809b 6407150e81"),
    ]},
    {"date": "2026-12-17", "title": "drx serve answers JSON-RPC and drx rpc asks once; the debugger is drx debug; lists and Bools are ordered; std writes its functions for a library's types", "items": [
        ("Toolchain", "`drx serve` now reads JSON-RPC 2.0 requests, one a line, on standard input and answers each on standard output, and `drx rpc` asks one method once, without a session. A session keeps the package's typing in memory: after an edit it checks again the modules that changed, and the modules that read them when what they publish changes. Beside `explain`, `outline`, `get-def`, `package-card`, `skill` and `rename-def`, it answers `diagnostics`, `who-calls`, `callees`, `call-path`, `search`, `slice`, `place`, `who-conforms`, `what-conforms`, `why-conformance`, `audit-trust`, `delta-card` and `provenance`, the history of a local. It also takes edits that land only when they check, `put-def`, `new-def`, `delete-def` and `put-defs`, which lands whole or not at all, and `put-def`, `new-def` and `put-defs` can apply the one repair each listed error offers. A method of the spec that is not built yet answers `unimplemented-method`.",
         "fd2b5f7039 ab368b3aae 134fab389b e583fb4cef 6a8f1ba689 e00e17d83b 7b68aaa4ef e7b42c4163 8a12645ae5 851e6eb796 4a558b69fc 40c3c5d388 b52f0f980d 1f3df0c0e5 bc591de385 1054145e7a c5f62fac5f 201241da1d df63710303 53df5da44a d63824cf51"),
        ("Toolchain", "The editor's debugger, which speaks the Debug Adapter Protocol, is now `drx debug`, and `drx serve` is only the server that agents query. The spec now calls it `drx serve` everywhere, never the query daemon, and says that `drx` typed alone shows the help.",
         "82f360e956 28e1774656 1b1fed1335"),
        ("Types", "A `List<T>` is now ordered when `T` is: two lists compare item by item from the start, and a list that the other begins with comes first, so `compare` on two lists, a sort of a list of lists and a list as an ordered key build, where drx gave `AX0420` or `AX0421`. A `Bool` is now ordered too, `false` first, through std's `compare(left: Bool, right: Bool)`, and a record with a list field gets std's `compare`, field by field, when the list's items are ordered.",
         "1bfcb414f2 e4621c92ad"),
        ("Standard library", "std's functions for a type, such as `eq`, `compare`, `hash`, `clone` and `show`, now serve the records a library exports, so a program can sort, count and keep in a set the records a library gives it, even ones it never names, and a library and the program that imports it can both use them on std's types such as `Path`. A comparison of a `Secret` or `Tainted` field gives a marked `Bool`, so a record with such a field gets no `==` from std, and `==` on it is `AX0420`.",
         "227841b8f7 f7c2b8482b b582dcb4b0 ce0a8e55d2 19bba39ed5 59681ed79e b24d17932b 40020cdf37"),
        ("Standard library", "std.sys now declares `listen(path: Path)` and `connect(path: Path)` for a local socket beside the host-and-port forms, though they do not open a socket yet. The spec now says that a network narrowed to a host or a port refuses both at a path, and that a file system narrowed by `scope_to` refuses a path that escapes its root.",
         "039a1cb95b f37c70650f 93b0879039 687d8716fa"),
        ("Types", "A call `cell(correction.value)`, where the value is an `Int` or a `Float` of a form's types and each has its own `cell`, now runs the one for the value's type, where drx gave `AX0420`.",
         "80a0185cad"),
        ("Spec", "The spec now says that a generic function states the concepts it needs after its result, `where T is Priced`, and that a type supplies a concept's operations through ordinary visible functions, with no declaration of conformance. It now says that copying a value with `clone` in a generic function needs no `Clonable` prerequisite, written or inferred, and gives a dataset's rows for zero, one and several columns.",
         "d293c5a0f6 1614299359 4b52f8c8bf"),
    ]},
    {"date": "2026-12-14", "title": "Checked types built by their names; unit tests in test/unit see their module; a bare drx lists its commands; drx debug in the spec", "items": [
        ("Types", "A checked type is now built by its name, `Percent(30)`, `Natural(5)` or `BulkOrder(title = \"Dune\", copies = 12)`, and a value that breaks its rule, `Percent(130)` or `Natural(-3)`, is `AX1021`, where drx took any value there. A label on the one value of a type made from another, `ProductId(number = 7)` or `Percent(discount = 30)`, is now `AX0250`, where drx dropped it. A type can now extend a checked type that has fields. A rule of a checked type that reads or writes a global, or calls a function that does, is now `AX1018`, and a rule is judged pure by the function its base type picks. A checked value lent where its base is asked is `AX1067` also through a function value or as a result.",
         "3f11191ccc d1eb7881d6 8ff045dd2f 74dfaf99f7 d789b89ad0 6bd39e7262 e7d53c3c91"),
        ("Types", "A function kept in a field or a local is now called by the names of its type, `room.rate(nights = 3, guests = 2)`, where drx gave `AX0257` or swapped the two numbers. A call `cell(value)` on an `any T` value now runs the `cell` for that value's type, a number, a list or a checked type too, where the built program stopped. `cell(table.columns[0].cells[0])` in a function for any table waits for each call and runs the one for that column's type, where drx gave `AX1008`. A read of a field a column does not have inside a generic function is now `AX1002` at the call, where `drx check` said nothing. A list is now `Hashable` when its items are.",
         "14aba07528 f27178ec34 1ea825db36 17d82788cf 8ef86012a6 0495bde854 85a79bcc45"),
        ("Ownership", "Writing or taking a value while the name a `match` head gave it is read after is now `AX0302`, and lending it with `borrow` is `AX0301`; code that reads the name first builds. In an arm that names a type, a field of `any T` now reads as that type, and a field that type lacks is `AX1002`. In a generic function that loops over `items: I`, keeping an item with no verb, as in `push(list = borrow kept, item)`, is now `AX0321` in the body.",
         "bcad53e988 bf0e29f5bd 0538aaba76"),
        ("Diagnostics", "Failure arms on a generator that cannot fail are now `AX0574`, as on one that can. An arm that names a member a field's type cannot be, `Shelf(box = Sealed)` over a shelf of labels, is `AX0602`, and a field's missing case in a generic body is now judged at each call, `AX0601` at a call that leaves one out.",
         "b1497be2ee b909e75e19"),
        ("Testing", "A package's unit tests may now sit under `test/unit`, each a companion of the module it tests: it declares that module's name and sees its private definitions. They are left out of ordinary builds, `drx fmt` and `drx lint`.",
         "4ed26a09af c86fc88c05"),
        ("Toolchain", "A bare `drx`, `drx help`, `--help` and `-h` now list the commands in five groups with a line on each. `drx help <command>` or `drx <command> --help` shows how to run that command, or the fields of an RPC method, and offers the nearest spelling for a name it does not know. Colour is used only on a terminal.",
         "73b8c852c5 62c07c7bb9"),
        ("Native code", "Built binaries now show a `T` in generic code by its type's `Show`, as in `\"Logged: {item}\"`, run a generic function that loops over `next?(borrow items)`, and build a global written whole, `$walk = UsesFound(uid)`, with its `List` and `String` fields.",
         "0297af32e6 b67f42c11a 80b1e3b168"),
        ("Spec", "The spec now lists `drx debug`, the editor's debugger over the Debug Adapter Protocol, and keeps `drx serve` for the query server alone. Its grammar now lets a global step as a local does, `$sold++`.",
         "3e449db2d0 f20e5ca6ac"),
    ]},
    {"date": "2026-12-13", "title": "std writes eq, show, clone and shrink for each type; no derived body; an arm for a failure never given", "items": [
        ("Standard library", "std now writes `eq`, `show`, `clone` and `shrink` once each, as generic functions with `comptime` bodies over a type's fields, beside `compare`, `hash` and `generate`, so a type that writes none of its own gets std's, field by field: an abstract type gets std's `eq` only, and a `strict` type gets no `clone` or `shrink` from std. There is no `derived` body any more, and `derived` is no longer a reserved word.",
         "72dbc4ae87 cd732edeca 7f6006db65"),
        ("Diagnostics", "An arm for a failure its call never gives, `NoOrder ->` on a call that fails only with `NotSold`, is now `AX0602`, when every failure the call can give is known. Over an `any T`, an arm that names a checked type, `ColdDose ->` or `Copies ->`, is now reached, where drx gave `AX0602`, and its value has that type inside the arm.",
         "e843265b7a 202325fd59 b0828bc19f ee09a61c79"),
        ("Safety", "A failure that may hold a `Secret` is never shown: given to a generic function that shows it is `AX0421` at the call, and shown from a local that keeps it is `AX0420`.",
         "083c18e23b"),
        ("Types", "A value known at build is now checked by the rule its base type picks. The rule of a checked type that adds fields must be pure, as any other rule. A rule called with its label, `if not percent_is_valid(discount = typed):`, now proves the type below it. `AX0480` and `AX0313` now name a checked type by its declaration, `OpenLoan`, where drx wrote its rule. A checked type's own functions and its base's now meet a concept together, and `show` of a `Natural` beside a module's `show(value: Weight)` now prints the number.",
         "7af7ffd398 3e20fdf963 181b701879 aabdd6a1a5 b85fe97a6e 8bffea48a5"),
        ("Ownership", "Giving on, as a function's result, an item that a call only lends, `notes |> ^first_note()`, is now `AX0321`. A `push` into the list a walk reads, inside the loop, when a `comptime` call gives the walk, is `AX0301`. A list that only lends its items, `desk |> iter() |> collect()`, given where `List<Note>` is written is `AX0303`, and so are lent items given to a generic function that keeps what a `filter` stage hands on.",
         "a18802bca9 76f2e3f42a 7c6131f0eb 3a32dc8e1c"),
        ("Native code", "Built binaries now compile a generic function that hands its function value on to another function or to one of std's stages, as in `filter(take items, keep) |> count()`, and a `for` over a `map` or a `filter` call.",
         "1ddbc62392 3f41d255a8 13561dde95"),
        ("Toolchain", "After a field is added to a library's type, the next `drx run` compiles again the functions that use it, instead of linking the code made for the old type. A file that is not UTF-8 text is now `AX0101` at its first such byte in `drx fmt`, as in `drx check`, and the run goes on to the next file; `drx fix`'s report now puts that error on its own line, not on line 1.",
         "f66e3a507d 67a0e84012"),
    ]},
    {"date": "2026-12-12", "title": "Lists walked in step; comptime calls in a signature and a type's body; one module a file; tests draw checked types by their rule", "items": [
        ("Types", "A list of values now names each of its items, `heights: List<height: Int>`, and a type in parentheses written with two such names walks both lists in step; lists of different lengths are the new `AX0579`. A `comptime` call in a function's signature that reads what a call gives now runs at each call, for a size in a rule, `when wide == comptime padded(column)`, the type of the result, or a value in a type's brackets. A `comptime` call as a type's body now gives the type's fields at each use, from that use's labels, so `Row<sql = door_list>` has the columns of its query as its fields, and they are checked as if written.",
         "d1fa1f6ebe c4733b7e0e 7cb113ffb3"),
        ("Ownership", "A generator whose one parameter is lent now lends its items, whatever its name: `take called` in a loop over `calls(guest)` is `AX0303`, and keeping a note the generator has just made past its step, `notes(guest) |> find?(predicate = is_dinner)`, is `AX0305`. A function that gives back a walk over a value of its own, or that lends back part of what it takes, `first_note(take notes: List<Note>) -> borrow Note`, is `AX0305`. Giving back as its own a value a call only lends, as `dinner?(notes: List<Note>) -> Note` does with the note it finds, or ending with `get?(..) ?? \"nobody\"`, is `AX0321`, where drx freed one value twice.",
         "7fc768f771 1bcbe339f1 83eebb70b9 039983a3bf 6555f4cbe9 d14343deaa bb79a4c934 a147f47c49"),
        ("Types", "A type made from a type that adds nothing, `type January extend Winter` over `type Winter extend Percent`, now goes where a `Percent` or an `Int` is asked, and a checked type made from another checked type keeps both rules: `sale: Sale = 500` is `AX1021`, and a `Sale` goes wherever a `Percent` is asked. The rule of a checked type may no longer print, read the clock or read a line. `copies: Positive = ^parse(line)` now checks and gives a `Positive`. Lending or changing a copied number, `left = copies`, no longer forgets what the code proved of `copies`, and a construction is proved by the fields its rule reads: `BulkOrder(title = \"Dune\", copies = 30, price = 1000, discount)` builds at any discount. The base's `drop` now runs for a checked value wherever it is kept, and a `drop` written for the checked type itself, `ColdDose`, now runs for a value that is one.",
         "9bd2919ac8 60246b20ac a39e549b70 bcc9eecc29 c7d9b94fbc 05ef97d13f d27f665e3b 5106af4b02 872ef81bb5 1867fe2b7a"),
        ("Testing", "A test now draws a checked type over an `Int`, a `Float` or a `String` by its own rule: with `type Pulse extend Int when pulse_is_valid` and nothing else, drx draws pulses inside the rule and shrinks a failing one toward the value nearest zero, and a rule it cannot read filters what the base draws. A checked type never borrows its base's `generate` and `shrink`, so a test no longer draws values its rule forbids. std now draws and shrinks a `Bool` and shrinks a `Float` and a list, and `assert_eq` and `assert_ne` report a checked value with the `show` its module writes.",
         "2bd53fca6e 66b6ebebc8 406d10004d cc257229c0 22708e868e"),
        ("Safety", "A program that would show a value holding a `Secret`, a failure `main` ends with, the failure `otherwise` shows, a value held as a parent type, or a `Secret` in a field that a `when` arm or a `comptime` call gives, is now a build error, `AX0420` or `AX0421`, where drx printed it in clear.",
         "14acb7f046 c49a3d373f"),
        ("Diagnostics", "A file that holds a second `module` line is now `AX0262` there. A file whose name no module can have, `src/front-desk.ax`, is passed over with one error, the new `AX0580`, that gives the name to rename it to, and drx now passes over the `._main.ax` files macOS leaves beside a program. `drx fix` changes no file while a file of the package does not parse, and leaves a file that is not UTF-8 as it is, which is now `AX0101` at its first such byte. Two declarations of one name that one call fits, `price_of(book: Book, discount?: Int) -> Int` beside `price_of(book: Book) -> Int`, are now the new `AX0582` at the second, and failure arms on a call that cannot fail are `AX1059`. The spec now says when two declarations of one name clash.",
         "f938df0164 2fda647611 4a238a976a 009c7b32f8 36f7ec7914 3b9ad054eb e6cbc2312a ff073862de a84ed27dbe 40c602a78c"),
        ("Native code", "std now writes `eq` for a `Map` and a `Set` by their entries, in any order, so `{\"Dune\": 3, \"Emma\": 2} == {\"Emma\": 2, \"Dune\": 3}` is true in built binaries, and `drx check` refuses `==` on a `Map` whose value type has no `eq`. `==`, `<`, `in` and `sort` on a checked type now run the `eq` and `compare` its module writes, and a tuple is sorted and ordered with `<` by the `compare` the program writes for it. A `Set` or `Map` whose key type writes only `compare` is now searched by that order. A type that writes its walk once, `iter(auto shelf: Shelf)`, now builds, each `for` getting the copy for its verb, and `for failure in chain_of_failures(price)` builds and runs.",
         "07758a16a6 6362e3b4a0 4083399553 076df5271d 23b68faf2e b7761172c8 5bad3a5613 9527046a55"),
        ("Spec", "The spec now says that a program runs on a stock Linux with its runtime linked into its own file, that a driver is written both as a user-space program that reaches its device through VFIO and as a loadable module built outside Linux's tree with the runtime inside, and that code merged into Linux's own tree uses Linux's services in place of the runtime. It also says that std.reflect's `constructor_of(subject: Type, fields?: List<Field>)` with fields given takes a value and those fields and copies the rest.",
         "e0cddf7904 a961e40776 b36717bb1c"),
    ]},
    {"date": "2026-12-11", "title": "Tuple items read by their number; any T over a list of types; equality and order in built binaries; a matched any T read by its own name", "items": [
        ("Types", "An item of a tuple can now be read by its number, `sale[1]`, when the build knows the number, and the read has that item's type. The number can be written in the program, a constant, a comptime value, or the item of a walk over a list that a comptime call gives, which the build writes out once for each item. It may also be a const expression, `+ - * /` over literals and `const` names, so `sale[copies_column + 1]` builds. A number known only while the program runs is the new `AX0576`, a number past the last item or below 0 is the new `AX0577`, and a divisor that folds to zero is `AX0278`. The spec now says the same.",
         "662cf04603 bb1d56ada8 e705aecca1 91c28f6d88"),
        ("Types", "`any T`, with `T` naming each item of a list of types, as in `value: any T` in `type Change<types: List<T: Type>>`, now holds a value of one of those types, and a value of another type is the new `AX0578`. A `match` on it with arms that name types, `Int ->` or `Float ->`, needs no `otherwise`. Leaving out a type of the list is `AX0601`, and an arm that names a type outside the list is `AX0602`. A field read must fit every type of the list (`AX1060`), and such values build and run in binaries.",
         "aacd0fb0e9 6b567e5d81"),
        ("Types", "Inside an arm that names a type, an `any T` local or parameter is now that type under its own name. `match lease: Open -> take lease.paper` builds, `receipt(rental)` passes the value whole, and `borrow rental` and `take rental` lend it and move it out. Through a `borrow` parameter of `any T`, an arm can take a field and fill it again before returning: `take stay.key`, then `stay.key = Key(...)`. An arm that names a member of a generic family, `Pair ->` over a `Box<Int>`, now reads a `Pair<Int>`, where `drx check` used to crash. The spec now says that a matched parameter is narrowed, as a matched local is.",
         "f95920eb3a ddf949d564 c8394bfc4a 97e02f16b7 bb7463cb78"),
        ("Ownership", "The name a match head gives over a place lent readonly is now a readonly borrow inside each arm. Changing or lending a field exclusively through it is `AX0304`, and `take stay.tag` is `AX0303`. A `String` field given away bare, through such a name or through a family member's place that an arm narrows, is now `AX0321`, while an `Int` field still copies. A name that only a type in a body reads, `needed` in `order: Booklet<pages = needed>`, is no longer `AX0319`.",
         "c8fb33c1a5 998869c82f 49bc8dcda9"),
        ("Native code", "In built binaries, `==`, `!=`, `in` and `assert_eq` now run a type's own `eq` on a value inside a list, a tuple, a field, a `?` field or a family member, and in generic code. A `Set` or a `Map` now finds a key that holds such a part by that `eq`. A `Float` inside a list, a tuple or a struct is now compared by IEEE `==`, as a bare one is: `[-0.0, 1.5] == [0.0, 1.5]` is true, and `[nan, 1.5] == [nan, 1.5]` is false. A type that writes only `compare` now gets `==` field by field, so its `compare` no longer decides equality. std now writes the `eq` of `Str` and of `View<S>`, so two text or byte windows compare by their octets; a family's `==` builds when a member holds a checked type, a tuple or a list; and `eq(left = a, right = b)` builds at a type that writes no `eq`.",
         "3cd3d4c9d8 e65a498df9 3556f3ac49 a3d3d73512 3e2aeb567e 3fe9cf027f 20b78252d2"),
        ("Native code", "Built binaries now compare two tuples with `<`, `<=`, `>` and `>=` item by item, each item by its type's own `compare`, so `(12, 9) < (12, 14)` is true; a comptime call gives the same answer. A checked type such as `Natural` inside a value now shows as the value it extends, unless the module writes a `show` for the checked type, which then runs instead. std's `is_xid_start` and `is_xid_continue` now answer from the pinned Unicode 17.0.0 tables, so a built program can call them, and a comptime call answers for characters beyond ASCII. A generic function compiled once can now give back a part of a value it owns, as in `second_of(take pair: Pair<A, B>) -> B` with the body `pair.second`.",
         "8a79c8f84a 2fb15c5605 6e76bf9ba6 dde58eef9c"),
        ("Types", "A function given by its bare name in a type's brackets, `Layer<activation = sigmoid>`, now builds for std's functions too. Such a function fits only when its parameters have the names of the label's type, so `Trainer<loss = difference>` is `AX0523`, and a call through the label binds by those names, `loss(expected = truth, predicted = guess)`. Messages now write a function type with its parameter names, as in `(tram: Int) -> Bool`, and `AX0523` names the label, the label's type and the value, never `<unknown>`. A module's own function no longer hides std's function of the same name, an operation's name such as `add` included, and a program's `parse(text: String) -> Int` now wins over std's generic `parse` for `copies: Int = parse(\"4\")`. In a generic function, a call whose function is picked at each call, `^parse(trim(line))` in `read_entry(line: String) -> T`, now builds and is judged by the function picked at each call.",
         "54cef619f5 06ecff117f 6d55bc688a a45cf044d5 420afa8a2c e016ab4290 a58f1609b0 f195f5a065 53c35ac559"),
        ("Diagnostics", "A `?` after a value that is not a `?` field, parameter or local, `None` included, is now `AX1012`, and `AX0440`, `AX0441`, `AX1006` and `AX1016` are retired. A default in a type's brackets, `type Reading<V, H = Int>:`, is now refused at its `=` with the parser's `AX0260`, and a use that leaves a type parameter out is `AX0429`. `drx fix` now also lays each module out as `drx fmt` does and writes each file once. It edits only the text its author wrote, never the code that the build or std made for the module, and an edit it cannot place changes no file.",
         "5bcff35c92 4a229e84c5 14b3fb0b7c f427a3612e eb904da414"),
    ]},
    {"date": "2026-12-10", "title": "Nothing shadows a name; pipes walk types, constants and tuples; a pipe stage as code; a catalogue of live codes", "items": [
        ("Syntax", "A name that repeats one in scope is now `AX1029` in more places: a `match` head's name or a `for` name that repeats a parameter, an outer `for` name or an outer head's name, and a `with` name, as in `with (low, high) = range_of(readings):`, that repeats any of these or is repeated inside its block. A pipe's head name, each `as` name and each `fold`'s running value now hold for the whole pipe and are checked once, where they are declared. Inside a `|> with` block the pipe's names hold no item, and reading one or giving it a value there is `AX0464`. Sibling loops, matches and `with` blocks may still reuse a name. The spec now says that a `with` name falls under the same rule.",
         "8c3eea70b2 869464a43e b14ff68e52 65305b7761 a76d3f74ec"),
        ("Syntax", "A pipe's `foreach` stage now takes an expression over the item, as `map` and `filter` do: `|> foreach(print(\"record: {part}\"))` runs once for each item, and an expression there that gives a value is `AX0462`. A `^` inside a stage's expression, `|> foreach(^check(wheel))`, now passes the failure up out of the function that holds the pipe, in `map`, `filter` and `fold` too. A pipe now walks a list of types as it walks a tuple: `for T in types |> map(no_cells()) |> collect() |> Dataset()` makes one value for each type of the list. A pipe over a value of a function's type parameter now walks the tuple a call gives, as a `for` does, and an item of the wrong type is `AX1001` at the call, also when the function is declared in another module.",
         "a535fd96a7 431970eae9 aca2c07eb1 a21dc7d19d"),
        ("Types", "A type parameter that stands for a container now takes the brackets of any generic type, with several types, labels or a list of types, as in `entries: M<String, V>` in `type Catalog<V, M>:`, and a use writes the generic type alone, `Catalog<Int, Map>`, with labels matched in any order. A generic type that does not take what the brackets write, `Catalog<Int, List>`, is the new `AX0575`. A type written as a type, a dot and a name, such as `shop.Shelf.Item`, is now `AX0235` at the name, since no type carries types of its own. A call filled only by a literal, `shelve(5)` beside `shelve(count: Int)` and `shelve(count: Natural)`, now runs the `Int` one, where drx gave `AX1008`. An operator now reads two members of one family at the type they share, `Low() < level`, and an operator on a type parameter's values gives what its concept's function gives, so `later - earlier` of two `Instant`s is a `Duration`.",
         "1f0cd1abae 08e87accc6 c1d2b9ec8d 433661311c c6ff703978 938982d331"),
        ("Diagnostics", "A `match` with failure arms on the call of a generator is now `AX0574` at the call: the call only makes the generator and cannot fail, so a program that handles its steps' failures walks it in a function of its own and matches that function's call. A call that passes a value in a `remote` position can now fail, so a bare one is `AX1040`, and so is a bare call of a function that passes such a failure up. The bodies of actor and supervisor handlers are now checked for failures as a function's are, so a bare `send` in an `on` handler is `AX1040`. In an `Error ->` arm the failure caught is now an `Error`, so `message_of(result)` builds there, where drx gave `AX1008`. Examples and `comptime` calls now run the arm of a `match` that takes a failure.",
         "bf7ecdc946 ae6fd999fa 50baa496cc d57d7cfcec 9b7c4e6137 f21d7fb4f8"),
        ("Diagnostics", "The diagnostic catalogue that `drx explain` reads now holds only codes drx reports: 81 codes leave it, among them `AX0296`, `AX0451`, `AX0458`, `AX1022`, `AX1023` and `AX1027`. The spec no longer names these codes and says only that each form is refused. A `borrow` of a place reached only through a readonly borrow is now `AX0304` in a declaration, an assignment and a match head, and its fix-it removes `borrow`. A pipe over a constant, a field of one or a global's list now builds where drx gave `AX0496` or `AX0515`: the stages get copies of the items, and a written `take` of a constant is still `AX0496`. `AX0524` at a call now names the label, the argument and the function: \"`device` is `chosen` in `ready`, and `gpu_total` asks for gpu\".",
         "b6710987aa 768903756a 1ea629f83a cfe6e1db5b 5ab9a47e7f"),
        ("Standard library", "std.reflect now has `Stage<T, code: Code, types: List<Type>>`. Where a library's function takes a `Stage`, a pipe stage is passed as its code, with an `Outer` for each piece the program computes around the item. So a library's own `filter` can turn `|> filter(book.author == author)` over its `Query` into SQL at build time, while the program passes `author` at the call. std now writes `compare` and `generate` for a type itself, each a template whose body is one `comptime` call over the type's fields: `compare` compares a family's member and then each field in declaration order, and `generate` calls the type's constructor with each field made by its own `generate`. The prelude gains `compare(first: Ordering, next: Ordering)`, which gives `first` unless it is `Equal`, and std.reflect gains `constructor_of`.",
         "3612e58917 4206e1b86f"),
        ("Native code", "Built programs that call std's `sqrt`, `to_bits` or `total_cmp` now link: the back end answers them itself, and no build asks for a separate math library. In generic code compiled once, `==`, `!=` and the orders now work on two values of a type parameter, a `Set` of such values takes `contains`, `insert` and `remove`, a `Map` keyed by one takes `contains` and `insert`, and `sort(list)` of a `List<T>` sorts by its elements' `compare`. A type made from another that adds nothing, `type Copies extend Natural`, now builds as its base, so `Copies(15)` is the value 15, ordered and copied as its base. Property tests now generate and shrink tuples of two or three values. A `match` on a call's result now keeps the head's name in an arm that names a type, so `shape.name` in a `Circle ->` arm builds.",
         "17211f3ea1 1ac46fd898 e939794ba4 66096e5b1c 090ba7bc4a 7e49924fac f8f84ea134 f0229c4bb1"),
        ("Spec", "The spec now lists `ok` and `fail` as reserved words, for a reserved surface of 26 words. It now says that reading a number from text can fail, so its examples' calls of `parse` carry `^`, and that std's generic `parse` is in every module's set through the prelude, so `read_value` at `String` is refused for want of a `from` of a `String` into a `String`. Its tensor examples now give and take a scalar as a `Float`, and `F64` stays the element of a tensor.",
         "5ca527d907 d45d898144 a273ac7294 8a922a0cf6 572f42e9b5"),
    ]},
    {"date": "2026-12-09", "title": "?? settles only an absence; a Map read by key gives None; Option and Result leave std; match arms bind no names", "items": [
        ("Diagnostics", "`??` now settles only an absence, never a failure: `copies_on(label) ?? 0` on a call that can fail is `AX1040`, and `AX1040`'s help no longer offers `??`. A `?` function that can also fail is settled in one expression, `^stock?(shelf = 1, sku = \"fig\") ?? 0`: the `^` passes the failure up and the `??` settles the `None`, and it now checks and runs. The same `??` after a marked call that gives no `None` is now `AX1047`. A bare call of a std function that fails in the runtime, such as `wait(take child)`, is now `AX1040` too. A `for` over a value whose `iter` can fail is now `AX1040`, with a fix-it that writes `for line in ^iter(log):`, and `for line in ^log:` is `AX1059`, since `^` goes on a call, never on a value.",
         "9e8b5ab526 38e57a2eef 4da5bcda07 d2bcce134f 8c0c647ceb"),
        ("Types", "Reading a `Map` by key, `stock[key]`, is now the call `get?(map = stock, key = key)`: it gives `None` for a key the map does not hold and never stops the program. It is settled as any `?` call is, with `stock[key] ?? 0` or a `match` with `ok` and `None` arms, and a read that nothing settles is `AX1043`. std's `index` of a `Map` is gone, and the write `stock[key] = value` is unchanged.",
         "de067635d8"),
        ("Standard library", "std no longer declares `Option` and `Result`, nor their helpers `map`, `and_then`, `or_else`, `unwrap_or`, `is_some`, `is_none`, `map_err` and the rest. std.sys's file functions now fail in place of giving a `Result`, as in `open(fs, path) -> File`, and `kind?` and `variable?` give a value that may be missing. A type that writes no `hash` now gets std.reflect's, a template whose body is one `comptime` call that feeds each field to the hasher in the order the fields are declared. A family's struct feeds its `member_index` first, and a `?` field goes through the new `hash_or_none`. `truncate(value: Float)` now also gives a `BigInt`, failing with `OutOfRange` only on NaN and the infinities, while the `Int` form keeps its range check.",
         "720d0c4554 dbcfd4ab43 0617a386db"),
        ("Syntax", "A match arm binds no name: a name inside a constructor pattern, `Shipped(c) -> show(c)`, or inside a tuple pattern, `(aisle, 0) ->`, is now the parser's ordinary error, `AX0260`, and the arm reads the payload with a dot. The head of a `for`, a `with` target and a parameter take a name or a tuple of names, and a pattern there is `AX0260` too; the spec's grammar now says the same. `enum X:` now meets the parser's ordinary error, `AX0262`, and `type X = Y` is `AX0260` at the `=`. `AX0476`, `AX0470`, `AX0495`, `AX0605`, `AX1061` and `AX1066` are retired with the forms they refused, and so are `drx migrate --only refinements` and the codes of the removed `[permissions]` manifest table, `AX0507`, `AX0823`, `AX0824`, `AX0830` and `AX0831`.",
         "40ae6cb87b 9f88d4be39 16b54c0351 2cf98e3265 c43822ef13 a8a45c1a8c 3f5817d460 a506c9e8b6"),
        ("Types", "A match now narrows the name in its head, or the place it reads, in every arm that names a type: with `match score:` or `match score = results[0]:`, the arm `Home | Away -> score.points` reads the field both types share, and it builds. A write to the place ends the narrowing, and a field read after it is `AX1002`. A match head whose name is already in scope is now `AX1029`, since nothing shadows. A match on a call that can fail whose `ok` arms all carry a guard is now `AX1042`, naming the `ok` value it misses, and a match on a `?` field read under `borrow` now owes its `None` arm.",
         "fd9d8a40a0 9576c97e3a 607d22d000 afe84d5d61 9cf7281797 f7dda99e09"),
        ("Types", "A function passed where a function value goes now takes only the overloads whose parameters take every value it is given, so `combine = add` over `Int` picks `add` of two `Int`s. A call of `add` over two `Natural`s now picks `add` of two `Natural`s, since `Natural` extends `Int`. A generic function's needs are judged at each call: `label(item = None)` is now `AX0420`, as `label(item = 5)` is, and the spec now says that a body whose needs no type meets is no error until its first call. A construction now reads a bare name as the label of an inherited field, `DriverError(clone message, take printer)`. `AX0421` and `AX1001` now name a type that is still partly unknown in words, such as \"A value that may be missing\", never as `?1`.",
         "c1df0bc443 748721c139 4f7746e0e5 6d4348f215 4064b6a92f 98fcfa2d4f b5050c1ab9"),
        ("Testing", "An example line may now show that its call fails, `example truncate(value = nan) == fail OutOfRange()`, and it holds when the call fails with an equal failure. A value after `fail` that is no failure is `AX1229`, and such an example of a function that cannot fail is the new `AX0573`. `drx fmt` writes the form back. A plain example whose call fails is now reported as a witness violation. `drx test` now reports a package's examples beside its tests, where a package with tests used to leave its examples out of the report.",
         "f8bc12201a 8b6bbe9e6c 595282c2a4"),
        ("Native code", "Built binaries now compile a concept's operation passed as a value inside a generic function, `sort(take list, by = compare)`, and std's `sort` of a `List<T>` in code compiled once. They also compile `parse` and `from_string` at a program's own `FromString` type and at a type parameter that needs it, and a built program now shows a `BigInt`. A taking walk now builds over a list of `String`s, a dotted read of a const's field, `default_style.width`, builds, and so does `match note = take order.note?:`. A `for` over a generator's call no longer frees the call's temporaries before the walk reads them.",
         "08981105da cf8d0ac354 0ffac93a10 b7fb60efe2 3370608593 5e64edd432 3ae1acec31 af22de0fc1 8c0c647ceb"),
    ]},
    {"date": "2026-12-08", "title": "A failing pipe stage carries its own ^; Float to Int by from or truncate; services and permissions removed; removed forms meet ordinary errors", "items": [
        ("Syntax", "A stage of a pipe that can fail now carries its own `^`, as in `weight |> round() |> ^from()`. The stage takes the piped value as its first argument, and its failure leaves the function whose body holds the pipe. A failing stage with no `^` is `AX1040` at the stage, and a `^` on a stage that cannot fail is `AX1059`. The spec says the same.",
         "3c284e54dd 5395b07b79"),
        ("Standard library", "A `Float` now becomes an `Int` through std.math's `from`, for a whole number only, or the new `truncate`, which cuts toward zero. `from` fails with `NotWholeNumber` on a fraction, and both fail with `OutOfRange` on NaN, on the infinities and past `Int`'s range; `to_int` and `checked_to_int` are gone, and `from` of a `BigInt` now fails with `OutOfRange` rather than giving `None`. std's exact arithmetic is gone with nothing in its place: `checked_add`, `checked_sub`, `checked_mul`, `checked_div`, `checked_rem`, `checked_pow`, `checked_neg`, `checked_abs?`, and `BigInt`'s `checked_div?`, `checked_rem?` and `checked_mod_pow?`.",
         "7b8a54c8fc 6f261eeee1 5cbb0db16f 672edd7acd a83e06e89d"),
        ("Standard library", "std no longer keeps a second function that does a plain function's job but answers a bad input differently. The `try_` functions (`try_sub_list?`, `try_slice?`, `try_split?`, `try_replace?`, `try_lock?`, `try_read?`, `try_write?`, `try_recv` and the rest) are gone, and so is `get?` of a `List`, `Array`, `View` and `Bytes`: a sequence is read with `xs[i]`, through `Sequence`'s `index`, which replaces `at?`. `sort_by` and `sorted` are gone, and a list is sorted with `sort(list)` or `sort(list, by = order)`. std's eight iterators, from a map's `KeysIter` to a text's `Chars` and `Words`, now give their next item with `next?`. `RemoteError` is now a family: `Unreachable`, `Timeout`, `Partitioned` and `NodeGone` are each a type with its own message, built as `Timeout()` and matched by the reason or by `RemoteError ->`.",
         "27e80af519 62347f625f ad3da41c23 6502a4121c 50483bf567"),
        ("Types", "A package's function now joins std's functions of the same name, so a package's own `push`, `write` or `upper` no longer hides std's: the call is picked among all of them by its labels and types. A function the module declares or brings in by name outranks std's function of the same signature, and a std function brought in by `use` beside a package's function of that name no longer makes every call ambiguous (`AX0253`). A concept's operation can now be passed by its bare name where a function value goes, as in `sort(list = borrow days, by = compare)`, at the type the place fixes. A type that lacks the operation is `AX0421`, and a place that fixes no type is `AX1005`.",
         "70e401785e 771243fc4a cf6d39de27"),
        ("Services", "The `service` declaration, the `provide` statement and `System` are gone, and `main` is written `main()` or `main(args)`. std's file system is now the global `$fs` and the environment `$env`: `$fs.read(path = \"notes.txt\")` replaces `read_to_string`, `$fs.create(directory = ...)` replaces `create_dir`, and `$env.read?(name = ...)` gives `None` for a variable that is not set. A dot call on a std global passes the global as the first argument, and the labels pick among std's functions of that name. The console, the network and the file system are narrowed by a scope value until that value is dropped, as with `output_only()`, `scope_to_port(port = 443)` and `scope_to(root = ...)`. A manifest no longer has a `[permissions]` table (one that still writes it meets the ordinary `AX0813`), `drx add --grant`, `drx add --deny-all` and `drx lock --grant` are gone, and the spec now says that every package reaches every global with nothing granted.",
         "2248142906 abf6c080fb 0c15dba737 569a6dd60e 8f40119597 0c86389885"),
        ("Diagnostics", "A removed form no longer has an error of its own: it meets the parser's or the resolver's ordinary error. `AX0296`, `AX0451`, `AX0463`, `AX0520`, `AX0544`, `AX0546`, `AX0548`, `AX0549`, `AX0555`, `AX0561` and the other codes kept only for removed forms are no longer reported. A `#` comment is now the lexer's ordinary `AX0101`, `@approx` and `@custom_vjp` are the ordinary `AX0295`, and a removed manifest key is the ordinary `AX0813`. The checks of services and their permissions are gone with them: `AX0237`, `AX0243`, `AX0244`, `AX0502` to `AX0504`, `AX0510` and `AX0715`. The spec says the same.",
         "9ba93a967b abf6c080fb 40252df877"),
        ("Safety", "A call of a `sandboxed` extern, the default mode, is now a call that can fail. Its value is a `Tainted` of the declared result and its failure is `Trapped`, so `^` passes the failure up and a call that nothing handles is `AX1040`. In built binaries the library does not yet run in a sandbox, so there the call always succeeds. The spec now says that an isolated library's helper has the network the program has, and that nothing in the manifest grants it or shuts it off.",
         "5fe82bb6db 569a6dd60e 6ba59fd171"),
        ("Spec", "The spec now says that no concept is special: std writes `Eq`, `Show`, `Clonable`, `Ord`, `Hashable` and `Arbitrary` once each, as a generic function whose body reads the type's fields, so every type has them and the `derived` body is gone. A function a program writes for its own type runs in its place, and two values of different members of a family are never equal and order as the members are declared; drx now builds a generic function with such a body once for each type of the package. A `?` parameter may carry an ownership verb, `take found?: Sources`, or a function type, and it has no default; `stock[key]` on a `Map` is `get?` and gives `None`; and a value whose `iter` can fail is walked as `for line in ^iter(log):`, while `for line in log:` is `AX1040`. An `example` may show that its call fails, `example truncate(value = nan) == fail OutOfRange()`, and a function whose body copies another function's body is the lint error `AX0572`. A package's modules sit in its folder with no `src/`, and a unit test is a module of the package it tests, so it sees names that the package does not `/export`.",
         "2b4c05e06f b92575bce0 8f40119597 b18af8841a 04afd68040 b017de29ac 1e1ac747cd 590553d9a5 150b3ef83e d00300ec62"),
    ]},
    {"date": "2026-12-07", "title": "Ownership verbs not reserved; overloads picked by their result; operators bound in std with /bind; values inspected through drx serve", "items": [
        ("Syntax", "`take`, `borrow`, `share`, `watch` and `clone` are no longer reserved words: each is read as the ownership verb only before a name or a path, so a program can name a function `take`, `borrow` or `share`, and `take(a, b)` is a call. `clone(x)` is now an ordinary call of a function named `clone`, which `drx fmt` writes as the verb `clone x`, and a function, a parameter or a local may be named `clone`. A local or a parameter named `take`, `borrow`, `share` or `watch` is still refused with `AX0260`. `Self` is no longer a word of the language either, and `AX0454` is retired. The spec now says that the verbs are not reserved and that `clone(x)` is a call.",
         "7087bf60eb 984fd14583 3b450508b0 6fc3682f64 1daaf1b124"),
        ("Types", "Two functions with the same parameters that differ only in their result now both stand, and the type of the place that receives the value picks one, `count: Int = get(doc, path)` beside `title: String = get(doc, path)`, also for a name like a std concept's operation such as `empty`. A typed match head picks the same way, `match card: String = get(doc, path = \"card\"):`. An overloaded function written with its module and passed as a value, `less = orders.before`, is now picked by the type of its place as the bare name is, and two that fit equally well are `AX1008`. Functions made at build time with different signatures are now overloads of one another, and the same signature twice is still `AX0842`. After `use hash.*` alone, `hash.bump(..)` is now the module's function even where std has a function `hash`.",
         "a0d42af0c5 aa7a11632b 504e16654b 6b8e0e39be"),
        ("Standard library", "std's conversions now share the overloaded name `from`: `counted: Float = from(value = count)` turns an `Int` into a `Float`, and lists, arrays, bytes, views of bytes, strings and times convert the same way, beside the older names. `BigInt`'s `to_int?` is now `from?`, and std.reflect's `changed_field_read`, `changed_operation`, `changed_call` and `changed_block` are now one overloaded `rebuild`. `sort_by_key`, `sorted_by_key` and `sorted_by` are now overloads of `sort`: `sort(list, key = ...)` and `sort(list, by = ...)`, where `by` is an order of `compare`'s shape, `(left: T, right: T) -> Ordering`, and `sort(take list, ...)` gives the list back sorted.",
         "8520c19db7 aa7a11632b a0d42af0c5 acb980468b"),
        ("Standard library", "`read_line` and `read_all` now fail at the end of the input or on text that is not UTF-8, where the run used to stop. More std functions that gave a `Result` now give their plain value and fail instead: `char_of`, `try_insert`, `set` on `Bytes`, `wait` on a child process, the tensor collectives `all_reduce` and `all_gather`, `from_list`, `into_string` of a `Tainted<Bytes>` and `to_string` of a view. The `from` conversions built on them still give a `Result`. A function that passes up a std service operation's failure, such as `^FileSystem.create_dir(..)`, now counts as one that can fail, so `^` on its call is no longer `AX1059`.",
         "366a98443f bc577a1e33 de5cbcea33 0fb9dd0ccb"),
        ("Standard library", "Which function an operator calls is now written in std, in that function's doc as `/bind` and the operators after it, such as `/bind < > <= >=` on `Ord`'s `compare`, and drx reads it from there. A second binding of an operator, which includes any `/bind` in a program, is `AX0569`. A `/bind` that splits a group such as `==` and `!=` is `AX0570`, and one that names a symbol that is no operator, or `and` or `??`, is `AX0571`. A type gets an operator by writing the function the operator calls, `compare` for `<`. The spec says the same.",
         "6e2033f8e8 de5cbcea33 acb980468b"),
        ("Types", "In a generic body, a call of a function that takes `T`'s parent type is now checked at each call of the generic function, so a `T` that extends the parent uses the parent's function, and a type outside the family is `AX0420` at that call. In a generic body, an item read by its index and given to a parameter with no verb is now read, as elsewhere, and no longer `AX0306`. A generic function that calls a function parameter with a value of its type parameter, `pick_first(list: List<T>, less: (left: T, right: T) -> Bool)`, now builds: it is compiled again for each call's types. In built binaries, `take a.f?` given to another value's `?` field now keeps its value, and an optimized build no longer loses the field beside it.",
         "f1f9420042 8b521acbeb 121f49e0af 189521c9b2"),
        ("Toolchain", "`drx build --debug` now builds a program with DWARF debug information and writes a map of its types beside it, `<program>.drxmap`; a build without the flag is unchanged. `drx serve` is now a Debug Adapter Protocol adapter: it runs the program under `lldb-dap` and stops at an editor's breakpoints by line, at a panic and at a failure `main` does not handle. At a stop, the editor can open the locals and the globals by their Draconyx types: a type's fields, a tuple's items, a variant's parts, and a list's items or a map's entries in pages of at most 100.",
         "d0e879afc1"),
        ("Spec", "The spec now says that a package's function named like a std function no longer hides it: it joins std's functions of that name, and a call is picked among all of them by its labels, the types of its arguments, its verbs and the type it is expected to give, with `AX0249` when none answers. It now says that `use m.*` also brings in the module's own name, so `m.f(..)` needs no second `use m`, and in front of a dot the module wins over a std function of that name. It also names Google's TPU and Amazon's Trainium as targets beside the GPUs of NVIDIA, AMD and Apple, and leaves open how the build reaches them.",
         "cb27f70f10 f9ccdfd92d 56c197adb6"),
    ]},
    {"date": "2026-12-06", "title": "Copies written clone x; fixed sets of names are families; a for walks a failing generator with ^; std's lookups become ? functions", "items": [
        ("Ownership", "A copy is now written with the ownership verb `clone x`: the giver keeps its value, and `clone book.subtitle?` copies a value that may be missing, no value staying no value. A type may write its own `clone(ticket: Ticket) -> Ticket`, and every copy the program writes of that type calls it. `clone` now also stands where the other verbs do, before a parameter, a field's type, a return type and a local's type, as in `wrap(clone line: OrderLine)`, which gets its own copy; the call writes `wrap(clone line)`, and `borrow` or `take` there is `AX0306`. An `auto` function given `clone x` gets a `clone` copy of itself, and the repair of `AX0321` now writes `clone x`.",
         "e69ad8ff0b 83633f28e9 bdcb7e666b 0bc520ff72 c18ba64c6d 3a7b48fd92 a01d9ee3d9"),
        ("Types", "A fixed set of names is now a family of types with no fields: std's `Ordering` is `abstract type Ordering` with `Less`, `Equal` and `Greater`, and `EntryKind`, `NormalForm` and `GeneralCategory` follow, as the spec now says. A member is built with empty parentheses, `Less()`, and read with a `match` on its type. A member named bare where a value goes, the old `return Less`, is the new `AX0566`, whose repair writes the `()`. The same repair now applies to a type that is not abstract or generic and whose fields all have defaults, such as std's `Timeout`.",
         "cccab840e6 cf592e9249 d3a1ba9e55 27770373b4 81d0eab639"),
        ("Syntax", "A `for` over a generator that can fail now writes `^` before the call, `for price in ^prices(take titles):`: a failing step ends the loop, and the failure goes up from the function. The grammar takes the form and built binaries run it, and the spec says a call left without the `^` is `AX1040`. Any other use of such a generator, kept in a local, passed on or used as a pipe stage, is still refused at build. The spec now also says that `??` settles only an absence, never a failure: a failing call is settled with a `match` with failure arms or passed up with `^`.",
         "8995166c09 224833d1d7 b83b6e4fa8 e07d7f1cdd"),
        ("Types", "A value parameter of a type can now take a name of the program whose value is known only when it runs, as a dependent parameter, an open label, or a type a signature writes with the name of one of its arguments: `ones(size = k)` is a `Vec2<Float, k>`. Where a type asks for another value, the program checks it on a line before, `if chosen != studio: fail ...`, or the line is `AX0524`. From the first line whose type reads a name, giving that name another value, moving it with `take` or lending it to be changed is the new `AX0565`. A call given as the value is still `AX1026`.",
         "fc19a09a02 9a81874500"),
        ("Standard library", "Many of std's functions that gave an `Option` are now `?` functions, such as `pop?`, `get?` and `at?` of a list and `first?` and `last?` of an `OrdSet`. Many that gave a `Result` now fail instead, such as `byte_of`, a file's `read` and `close`, and a task's `join`, and the bodies given to `spawn` and `run_all` are now functions that fail rather than give a `Result`. std.reflect's new `quote(text)` gives the `Code` that an interpolated string writes: when a comptime run calls it, the build reads the string as Draconyx code, an interpolated `Code` going in as one piece and any other value as `Known(value)`. Text the build cannot read as code, such as a syntax mistake, a name that names no function, or an `if` that `Code` has no member for, is the new `AX0567`.",
         "001ef90b42 e32eb31f50 31e08a5028 a526186849 541f952a0a"),
        ("Diagnostics", "Two functions that differ only in a `?`, `copies_of?(books: List<Book>, title: String) -> Int` beside `copies_of(books: List<Book>, title: String) -> Int`, are now `AX0564`, in a module or in a concept, and the spec now says the `?` is not part of a signature. A call that two functions fit, neither more particular, is now `AX1008` also at an operator and where the values' own types decide at run time, and the message names both functions. A constant whose value comes from a function called without `comptime`, `+` on a program's own type included, is the new `AX0568`, whose fix writes `comptime` before a single call. A `|> with:` stage that names nothing is now `AX0462`, and a `sort` of a list whose items have no order, or a generic function given by its bare name at a type that lacks what it needs, is now `AX0421`.",
         "09ea81e5dd 7141446326 ea38bd0b18 53e8380881 eaff662025 f09104f75f a99f049e03 d453d22a1a"),
        ("Toolchain", "`drx fmt` now keeps `auto` before a parameter's name and writes an actor's `state:` with no blank line under it, so `drx check` no longer refuses those programs with `AX1217`. `drx outline`, `drx doc` and `drx rename-def` now show `iter(auto van: Van)`, and a function's content hash keeps the `auto`. `drx check --json` now writes each diagnostic's other places, explanation, fields and help. A place in std's code that `drx build` refuses is now named under `<std>/`, never as a file of the program.",
         "ba20d5dfb0 69dc477ea0 d56ad590ef 0156541e57 0d5fc692cb 5cd514ea79"),
        ("Native code", "Built binaries now compile a type that holds a value of its type parameter, `Hold<T>`, made and read in generic code; a generic function given by its bare name, `keep = max`; `contains` and `insert` on an `OrdSet` or an `OrdMap`, `remove` from an `OrdSet`, and a `Map`'s `get?`, whose keys are of a type parameter; `clear` of a `Map` and a `Set`; a pipeline that ends in `|> with pattern:`; a pipe stage that only reads the items a walk lends; and a `find?` that fills a `?` field. A `Map` or a `Set` whose key type writes its own `eq` now finds its keys by that `eq`. A call of a concept's function now runs the function written for the value's own type, or else for its nearest parent, so std's `message_of` reaches a failure that extends `Error`, and a failure held as its family runs its own `message_of`. A `for` that changes the items of a walk held in a local now keeps its writes, and a concrete failure given to an `any Failure` parameter now builds.",
         "88063ef809 9efc253457 8c947a164a 4e8dfee0b8 4c9e508ea9 a1ccde2703 b4ef60d244 847fb672ae cce62b24ff c92c18389c 9b6ef7e693 d48a9e9859 dc5a3f8fc0 603dcca1ff df6cb981f1"),
    ]},
    {"date": "2026-12-05", "title": "Struct and enum refused; a type satisfies a concept; commands replace functions; comptime gives code", "items": [
        ("Syntax", "`struct X:` and `enum X:` are now refused with `AX0476`: a type is declared with `type`, and each kind of a former enum is a type of its own. A match arm's guard spelled `if` is now `AX0555`, and `drx fix` writes `when` in its place. A pattern after `ok` in a match arm, such as `ok title ->`, is now `AX0561`: the match's head names the outcome, and the arm reads it there.",
         "dcdaeb7fe7 ec34aace09 e000730895"),
        ("Types", "A type now satisfies a concept, and is never called a member of it. std.reflect's `is_member` is renamed `satisfies(subject, concept)`, and drx's messages, `drx explain-dispatch` and the explanations of `AX0486`, `AX0487` and `AX0514` now say \"satisfies\". The spec says the same.",
         "80dc9ee788 5eb8570a68 3248ae5407 9b9d668ca0"),
        ("Types", "In generic code a tuple can now be written in several parts, each part being one item or one item for each item of a list: `(clone(dataset.columns), clone(column))` builds, and `(_, others) = dataset.columns` takes it apart against `types: [A: Type, rest: List<R: Type>]`. A list of values in a type's brackets can now be written with its first items and the rest, `axes: [batch: Int, rest: List<Int>]`, and an empty list where a first item asks for a value is the new `AX0560`.",
         "f2ae9958b7 1be9ba0807"),
        ("Standard library", "A command in a function's documentation can now replace that function through std.reflect's `replace_with`, building the new body from the `Code` pieces `Call`, `Read` and the new `Known` and `Block`, with `read_arguments` passing the call's arguments on. std's new `changed` gives a copy of a body with some pieces changed, and a second `replace_with` can give the function other parameters or another result, after which every call is checked against the new function (`AX0249` now says, for example, \"`set_price` asks for `asker`.\"). A command word is now a bare verb, `/log` rather than `/logged`.",
         "b05a9ebc36 9c6e500940 f4d26b5290 dd15dcb49c 2312c00442 ba5a52fe8e"),
        ("Syntax", "Inside a function, a `comptime` call whose function gives code now runs at build time, and the code it gives is checked and compiled in the place of the call. A `comptime` call at the top of a module can now replace the functions its arguments name, one function or a module's, in a fixed order, and a program's call may also replace a function of a library it uses. Replacing a function its arguments do not name, or a library's call replacing a function of another library, is `AX0562`, and two calls from two other modules that change one function with no order between them is `AX0563`. A made name that a program could not write is `AX0559`, and `comptime when` is refused like `comptime if`.",
         "4fab81c45a 396ec37f79 e359348568 db06f296ee aa40c1d9ff"),
        ("Standard library", "std's `iter_ref`, `iter_mut` and their six view types are gone: a list, map, set or ordered collection is walked with `iter(list)` or `iter(borrow list)` and their counterparts, generators that lend their items, and moving out of a lent item is `AX0303`. `grad(function = f)` of a function of one `Float` now calls the hand-written overload that takes `gradient: Gradient`, and std.math gains `log` and `sigmoid`. std's `call` now fails only when the function it calls can fail, so a `^` on a call of one that cannot is `AX1059`. The concept `Reorderable` is gone, and `AX0527` is no longer reported.",
         "6ebece0d2e 1005f9795b 36d1adf390 d37d13d2d6 bd83f03d71 9bce52852b 63c58440db"),
        ("Native code", "The LLVM back end now compiles `**` on `Int` and `Float` (an `Int` power past the range traps), `in` on a `String` and on a range, `++`, prefix `-`, `!`, `in` and indexing on a program's own type, a guard on an `ok`, `None` or failure arm, a failure arm that names several types (`A | B ->`), `sum` and `sum_by` of other types, tuple patterns in a `for`, a `for` over a type's own `iter`, and the bytes of a `Map` and a `Set`. A `for` whose body changes its items now writes the changes into the list or map it walks. A `main` that fails now writes its failure's `Show` alone on standard error, with no words before it, and exits 1.",
         "4f663ee712 e78941421e 27777f94bc 0f39650cae cb5d20f972 ce0068bd6c 2f039ff31a 5ec8ae72a4 61a14e73a0 3b82de847d 82ab8978b8 a4d7d1f73d"),
        ("Native code", "Default arguments are fixed in built binaries. A `?` parameter left out now gets its written default rather than `None`, and an owned default given to a read parameter is no longer leaked. A default put into an `any T` field or parameter no longer crashes when dropped, and the default of a `take` parameter whose type is a type parameter is dropped once.",
         "95428f47e5 eff1880890 e95d75cd03 f35162d513"),
    ]},
    {"date": "2026-12-04", "title": "Laws left out of the first compiler; self removed; parameters and locals that may be empty; std.taint and std.secret; layout checked at build", "items": [
        ("Laws", "Laws are not in the first compiler. It no longer reads `law`: a `law` in a concept or at module level is now `AX0296`, and the parser skips it. std's code leaves its laws out too, and `drx test` drops the options that only the law runner read (`--cases`, `--max-size`, `--stochastic-cases`, `--min-satisfying`, `--confidence`, `--no-regressions`). Laws stay in the language.",
         "5934a08bc0 f2d154ef59"),
        ("Syntax", "Forms removed earlier are now refused in every package, std included, as `AX0296`: a parameter named `self`, an ownership verb in a `for` head or after `yield`, an unnamed parameter in a function type, the lower-case `none`, and `_ = value`, whose repair is `discard(value)`. The alternatives of a pattern are joined only by `|`; `or` between two patterns is the new `AX0549`, and `drx fix` writes `|`. A `fail` at the start of a match arm is the new `AX0548`.",
         "796bfbf1af e2333aee25 7dfb6f58b3 f94bb15395"),
        ("Diagnostics", "A statement whose value nothing uses is now `AX0462`; the repair writes the update form (`sum += v`) or wraps the line in `discard(...)`. A function passed as a value without its parameter's label, `map(double)`, is now `AX0465`, repaired as `map(transform = double)`. An argument that repeats its label as its value is now the warning `AX0472`, whose repair deletes the label.",
         "17de4acdd9 f94bb15395"),
        ("Types", "A parameter or a local that may hold no value is now written with `?` after its name, as a field is: `coupon?: Coupon`, `lowest?: Int`. A call may leave such a parameter out, which passes `None`, and a declared local with no value starts as `None`; it is read as `coupon?` and settled with `??`, a `match` or a `?` function, and a bare or unsettled read is `AX1044` or `AX1043`. Assigning to one with the mark, `last? = price`, is `AX1045`, as for a field, declaring one `= None` is the warning `AX0471`, and `take note?` moves it on. They run in `drx run` and in built binaries, and the spec's grammar now declares a local with no `let`.",
         "a12434ebb9 db9b0c1c59 598b616393 705006da60 eb034f2050 bdc77aaab0 39ce75e028 9e00e13c9e"),
        ("Safety", "`std.flow` is now two modules: `std.taint` holds `Tainted<T>` with its own `show` and `==`, and `std.secret` holds `Secret<T>`, `keep_secret`, `declassify` and `last_digits`. `taint` and `endorse` are gone, so a `Tainted` comes only from outside the program and is validated into a checked type with `validate`. An `if` or `elif` takes a `Tainted<Bool>` as its condition, while a `Secret<Bool>` there is `AX1001`, repaired with `declassify`. An interpolated string with a `Tainted` value inside is a `Tainted<String>`, and its `AX1001` now names the two repairs; a `Secret` interpolated value is `AX0420` wherever the string goes.",
         "d313333e1d 3a150b810b bc7bebfd3b b9eb58d415 d27754e64a 7a5783c1b7"),
        ("Formatter", "`drx check` and `drx build` now refuse a module not laid out as `drx fmt` writes it, `AX1217`, showing the first line that differs, and `drx fix` lays it out. `drx fmt` now writes one blank line between a concept's functions, and `drx check` asks for it with the same code. `drx lint` and `drx doc --check` now report a concept or a type with no doc (`doc-missing`).",
         "77a90eb694 5093c7a505 e26338fc67 f274a72458"),
        ("Types", "Two functions that differ only in their labels, `f(n: Int)` and `f(m: Int)`, are now two functions, picked by the label at the call, and `AX1027` is retired. A pipe can now end in a type, `titles |> Shelf()`, which gives the piped value to the type's first field. Inside a match arm that names a type, the matched place is now of that type wherever the arm reads it, so it can be passed to a function that takes the arm's type.",
         "b8eab47e33 af00066612 816ed0e3f5"),
        ("Standard library", "std's iteration concepts are now written without `Self` and `where`: `Iterator` is `next?(borrow iterator: I) -> T` and `Iterable` is `iter(take collection: C) -> Generator<T>`, and drx works out what a loop over a type parameter's value yields from the function body. `RefIterator`, `MutIterator`, `RefIterable` and `MutIterable` are gone. `Differentiable` drops `jvp_rule`, `vjp_rule` and `cotangent`. The spec now says std's `map` and `filter` give a `Generator`, and a caller that needs a list writes `|> collect()`.",
         "892543f758 34e4034d50 dce1c7ba76 7ce7e0ee6a"),
    ]},
    {"date": "2026-12-03", "title": "No lambdas; Tainted and Secret are types; text blocks and templates; compile time reworked; trust without strings", "items": [
        ("Syntax", "Lambdas are now refused: every spelling, from `x -> e` to `lambda(...)`, is `AX0451` at its head, and `&name` is `AX0463`. A function is declared at the top level and passed by its name with its parameter's label, as in `fold(initial = 0, combine = add_length)`, and the help of `AX0451` says so. The compiler's own source and the standard library now pass named functions.",
         "7a5a0a37fc 15a7c5cdd3"),
        ("Syntax", "A text block is now a call: a function's name and a colon at the end of a line, with the lines of an interpolated string indented under it, is `name(text)`; `^name:` is a call that can fail, and `comptime name:` one the build runs. A line left of the first one is `AX0541`, an empty block `AX0542`, and text on the colon's line `AX0543`; `drx fmt` writes the block back as written. Where a `Template<parts, types>` is expected, an interpolated string is now one, and a `String` elsewhere; a tainted value stays tainted inside it. A line such as `x = match h = name:` is still a match, not a text block.",
         "f3acbe15ff 0ae8154d90 fa3468c6ae a915557579"),
        ("Safety", "`tainted` and `secret` are no longer words of the language: a value from outside the program is `std.flow`'s `Tainted<T>`, a value kept out of logs is `Secret<T>`, and `main` takes `List<Tainted<String>>`. Writing the old words before a type is `AX0520`, with the edit to the type; building or opening a `Tainted`, a `Secret` or a `Held` outside the standard library is `AX0521`, and a marked value where a plain one goes is now `AX1001` (`AX1022` and `AX1023` are retired). An interpolated string with a `Tainted` value is a `Tainted<String>`. `validate(invite(guest, email))` now checks each tainted argument against its parameter's checked type and calls the function only when every check passes; otherwise it fails with `Invalid`, which lists every problem.",
         "1349db7e66 538c3101df"),
        ("Safety", "No `trust` form takes a string any more: the reason is a paragraph of the function's doc. A string where the old forms wrote one, also after `trust pure`, is `AX0544`; a `require \"...\"` line is `AX0546`; a `rationale` key in an `[[allow]]` row is `AX0545`; and a `rationale` given to `declassify` is `AX0547`; `drx fix` applies the repair of each. There is no inline assembly (`AX0535`): a package keeps one assembly file per processor in a `[native]` row, which must run in process (`AX0536`), and calls its functions as `extern \"C\"` inside `trust:`. A `trust global` needs a type that can be sent between tasks (`AX0467`), cannot be moved out of with `take` (`AX0468`) and cannot be exported (`AX0469`).",
         "b84dae6ff3 dd762cf074 12db71ff05 9943b48ff7 01559422d2"),
        ("Syntax", "The old compile-time forms are gone: `emit`, `return:` templates, quasi templates and patterns, language-extension hooks and the compile-time `require` check are each `AX0296`, with the form that replaces it as the help, and `drx migrate --only comptime` writes a note at each one. A check the build makes is now a `when` arm that fails, `when` takes any compile-time condition, and a schedule directive's condition is written `when`; a condition that reads a value known only while the program runs is `AX0540`. A type can choose a field, and a function can choose, with `when` arms over a value or a type parameter (`AX0539` when none holds). In a comptime call, types, functions, modules and concepts are values (`std.reflect`'s `name_of`, `parameters_of`, `functions_of` and more), code is a value (`body_of?`, `text_of`, `caller()`), `call(function, arguments)` calls any function, and a doc line `/name` runs a library's command at build.",
         "ee5f43cb18 14645331aa efa06a7fbe de694ee297 c00a1e8b08 53b22c1d71 a8b27a79a0 d5735b047e"),
        ("Standard library", "`@approx` is gone (`AX0526`): the consent to an approximate result is an argument, `sum(values = prices, order = AnyOrder())`, which adds by halves, while `sum(values)` adds in order, and a law under `~=` is checked at its tolerance. `@custom_vjp` and `vjp_rule` are gone too (`AX0533`, `AX0534`): a hand-written derivative is an overload with a `gradient: Gradient` parameter. A map lookup is now `get?(map, key)`, as the spec writes it; `std.sys.echo_off()` now turns the terminal's echo off; `std.dist`'s `Log` and `Store` run on an in-memory driver; and the new `std.cluster` makes discovery the concept `Discovery`, with the node started by `init(discovery = ...)` and no cluster keys in the manifest.",
         "cafb503912 8b6131a588 8ecb6a52ca 7cff72f85e e91d543b01 6c378cb575 4509cd1c8b"),
        ("Toolchain", "`drx audit tcb` is back, in the compiler written in Draconyx: it reports what a build's guarantees rest on, the trust code by package, the native libraries, the runtime components, and the standard library modules that hold trust code, each module with its line count and SHA-256, and it refuses a package with no `draconyx.lock` or one whose lock has drifted. `drx check` now prints every diagnostic's message and its repairs, as `= fix:` lines in the text and as `suggested_edits` in `--json`. `drx lint` adds judged findings (`unrelated-statements`, `comment-alignment`) when a model is set in `DRACONYX_LINT_MODEL`. `dev` and `test` builds now compile the program in the dev tier and link the standard library and dependency functions from objects the release pipeline compiled earlier; one with no stored object is compiled in the dev tier, and its release object is built in the background for the next build.",
         "6d27accc3b 7b58d801f9 bb5df5634e 53bea2da32 7ed62c4072"),
        ("Native code", "Built binaries now run generators: a function that gives a `Generator<T>` and `yield`s is compiled as a state machine, walked by `for` and by pipe stages, and dropping one before its end drops what it holds. A `for` now walks an iterator: a type that writes `next` or `next?`, an `any I`, or a type parameter bounded by `Iterator` with a concrete item type. The standard library's stages (`map`, `filter`, `fold`, `find` and the rest) now run over iterators and `iter_ref` views, not only lists. Built binaries now also derive `to_bytes` and `from_bytes` for `Serializable` for types that are not strict, made of numbers, text, lists, structs, tuples and enums, and `from_bytes` gives `Err` on malformed bytes.",
         "9312713fa7 7ac51af288 f3f92b7d99 b2da6e9c49"),
    ]},
    {"date": "2026-12-02", "title": "Globals written with $; comptime is a call; type parameters for generic types and for lists of types; packed types", "items": [
        ("Syntax", "A `$name` global of any type can now be declared in a module, with or without a value, or made by a root's own binding, `$mysql = connect(...)`, and every function reaches it with nothing in its signature. A root that reads a global with no value and never binds it is `AX0501`; binding one twice on a path or in a loop's body is `AX0512`, outside a root `AX0513`, a value of another type `AX0514`, a `take` of a global `AX0515`, and a `borrow` of it to a function that reaches it again `AX0516`. `trust $name: T = value` declares a trusted global. The globals a root bound are dropped when the root ends, in reverse order of binding, each once.",
         "17660d265c be8bb9c1de 006cedf145"),
        ("Standard library", "The console, the clock and the random source are now std globals, `$console`, `$clock` and `$random`, so `print`, `write`, `read_line`, `now` and `sleep` take nothing, and `print`, `read_line` and `now` are in the prelude. `main` is now written `main() -> None` or `main(args: List<tainted String>) -> None`; any other shape is `AX0511`, and the old `main(take system: System)` still builds for now. std gets `std.log`, with a concept `Log`, `info` and a `$logger` the program binds at its root, and `std.sql`, with a concept `SqlDatabase`.",
         "2fe81db0ea f2fb969e60"),
        ("Syntax", "`comptime` is now a word written before a call, which runs the call while the program builds and puts its value in the call's place; `comptime` anywhere else is `AX0837`, and a name known only while the program runs is `AX0838`. A call that fails stops the build with `AX0839` and the failure's message; a call the build cannot finish is `AX0840`. A comptime call can also give a type, fields, parameters or new declarations where it stands, through the new `std.reflect`; a made name that already exists is `AX0842`, and a value that does not fit its place is `AX0843`.",
         "8ae8e503d9 696ff9d742 35e6e44b59"),
        ("Types", "A type parameter can now stand for a generic type: the declaration writes `steps: C<Weights<T>>` and a use writes the generic type alone, `History<Float, List>`; a whole type such as `Int` in that place is `AX0517`. A list parameter now names each of its items, `types: List<T: Type>`, and a type in parentheses written with that name, `(Column<T, examples>)`, stands once for each item; this also gives a list of containers, `(C<Weights<T>>)`. A `for` walks such a field in a generic function, once per item at each call.",
         "3b7855fae3 6d00a4f239 3f11557e07 3dfe922912 b03d027c2d 4cb6b9728a"),
        ("Types", "A pipe over a tuple now runs each stage once per item at that item's type: `map` gives a tuple, `collect()` gives the tuple back, and `fold` may change the type of its carried value from item to item; `filter` and `find` over a tuple are `AX0525`. A type can now extend its type parameter, `type Timed<B> extend B:`, each use being a type of its own with the parent's fields and its own; a use whose parent already has a field the type adds is `AX0519`. `type packed Name:` lays its fields out bit by bit with no padding, using std's new `Unsigned` and `Aligned`, and a packed type that does not fill whole bytes is `AX0528`.",
         "60fa4870e9 e8a8a0ecc3 d30a2d29f2 d0267ead8d b923128d0b"),
        ("Diagnostics", "A pipe is never assigned: a `for` right after `=`, on the same line or the next, is now the new `AX0116`, and its help says to make the pipe the body of a named function. A default in the brackets of a type or an actor, `type Counter<T = Int>:`, is now the new `AX0499`, and `drx fix` deletes it; `AX0291` and `AX0426` are retired.",
         "e919c210d2 045bcb5636"),
        ("Standard library", "std now writes its one-at-a-time functions as generators with `yield`, and `map` and `filter` give a `Generator`, so a `find` after a `map` stops at the first match; `|> collect()` makes a list. `validate(value)` checks `tainted` input against the checked types it goes into and fails with `Invalid`, listing every failed field; validating into a type with no checked type in it is the new `AX1058`. A `find?` whose result goes into a type with fields is now checked against the pattern's named groups, one group for each field (`AX1068` to `AX1073`). Unicode `normalize`, `words`, `sentences`, `is_whitespace` and `general_category` are now written in Draconyx in std, from the Unicode 17.0.0 tables.",
         "a555d77da4 6675af0304 ea6fd63164 d7b2153707"),
        ("Native code", "Built binaries now handle functions that can fail: `fail`, `??`, `^` and a `match` on the call's outcome, with failure families and a failure's `Show`. They now also compile calls of function values, including a pipe into one, the bodies of `derived` functions, moving a part with a destructor out of a value, and an operator on a checked type through that type's own `add` or `sub`. std.ai's `infer` now builds for a plain type, with the type's JSON schema derived and `SchemaMismatch` when the answer does not fit.",
         "3231788dc3 0ffea7565d aa88b336ce 91a443c45c 85be1543bd 6b79e8d1f9 42ad73ecb2"),
    ]},
    {"date": "2026-12-01", "title": "The compiler written in Draconyx is drx; match guards spelled when; a for walks a tuple", "items": [
        ("Toolchain", "`drx` is now the compiler written in Draconyx for every command, and the compiler written in Rust has left the repository. `drx` builds itself from a seed, and the checks build the self-hosted compiler, check and test std and every compiler package, and run the test programs as native binaries.",
         "d3527bcfba"),
        ("Toolchain", "The self-hosted `drx` now answers `drx fmt`, `drx explain`, `drx doc`, `drx fix`, `drx outline`, `drx get-def`, `drx package-card`, `drx skill`, `drx summary` and `drx rename-def`. For packages it answers `drx add`, `drx lock` (with `--check`) and `drx fetch`. `drx publish` now runs every step before the registry, with `AX0202` at each path dependency and `AX0203` for a package with no version. `drx grammar --machine` writes the content-addressed JSON grammar.",
         "8a81a50492 f012e06da1 c58220ed33 068b804a88 1942e94401 c95aeb0b14 b8e99d3d1d df1e9072b6 dde178845f ab092901a9 ce9e67be00 112e8d2372 df9dcd832e ab13607f09 4f0a177d92"),
        ("Toolchain", "`drx eval` runs the live leg of `pass_rate` laws and gives a verdict from the Wilson interval. `drx suggest-laws` lists a module's candidate equations, refutes them on samples and drops the ones others imply. `drx audit trust` lists every trust item of a build with its doc. `drx run --record` writes each step's hash and the recorded service calls to `recording.json`.",
         "17431aa1ac 5b40c59c5a c34e4c17ac f0ef8bc3f0 6ee273053a"),
        ("Syntax", "A match arm's guard is now spelled `when`, `BookShipped when event.carrier == \"DHL\" ->`, in the spec and in `drx`; the arm's name is bound before its guard runs. A function type now names its parameters as a signature does, `offer: (total: Int, price: Int) -> Int`. The body calls it by those names, and a function passed by its bare name fits when its parameter names, types and ownership match.",
         "0e91e720af c7c57025f2 29dfb28ba8"),
        ("Types", "A `for` can now walk a tuple: the body is checked once for each item at that item's type, and an error names the item, as in \"the second item of `mixed`\". A generic function whose body walks a tuple is checked again at each call that gives it one. Built binaries run one copy of the body per item, and `break` and `continue` work as in any loop.",
         "a8547efd2b 0a9624f94c"),
        ("Diagnostics", "The pattern of a `re/.../` literal is now checked while the program builds, by the same reader std.regex runs. A pattern that does not parse is `AX0473` at the wrong part, and the program is not built.",
         "67d38a1e2f"),
        ("Native code", "Built binaries now compile `new_mutex`, `new_rwlock`, lock guards, `spawn` and `join` on POSIX threads, and the `nursery` block, which joins its children on exit and cancels the rest when one fails. They also compile `share` values that count their owners, `watch` with std's new `upgrade?`, pipe stages such as `filter` and `fold`, `when` statements, and globals. A declaration with no value is no longer started at zero: its first assignment writes it, and a type with a `drop` is accepted.",
         "93f5ace8cd 6a83a90dbf e53a626678 00e62ca3bf 4b02cc4378 7c110c55ae 34c3bc10b4"),
        ("Spec", "The spec now lets a type parameter stand for a generic type, `C<...>`, including one with several parameters. It now names each item of a list of types, `types: List<T: Type>`, and adds a pipe over a tuple and an `any T` that holds one of the types of a list. It also adds a type that extends its type parameter, a tuple item read by its number, lists walked in step, and a field chosen by a type. It now also says that a pipe is never assigned (`AX0116`) and that a type's brackets take no default (`AX0499`).",
         "86841965d6 e39746fa09 a53c56c8fb 5f9cccebed 70325df026 633520b82c e6c999e94a d31765ecdc"),
    ]},
    {"date": "2026-11-30", "title": "let removed; manifests say their kind; optional fields; Tainted and Secret become types in the spec", "items": [
        ("Syntax", "`let` is gone: a written `let` is now `AX0296` at the word, in `drx` and in the compiler written in Draconyx, with a repair that deletes the word (`let _ = value` becomes `discard(value)`). `drx migrate --only let` rewrites a tree to the bare form, and std, the examples and the tests are written without it. A `let ... else` is not refused yet.",
         "bc578fae84"),
        ("Toolchain", "A manifest's `[package]` now says `kind = \"program\"` or `kind = \"library\"`, and a program may name its entry file with `entry = \"src/shop.ax\"`, else `src/main.ax`. A `[package]` with no `kind` is the new `AX0835`, an `entry` in a library is the new `AX0836`, and an `entry` that is not an `.ax` file under `src/` is `AX0815`. A library's `main.ax` is now an ordinary module, and `drx run` on a library says it has no entry.",
         "26ecb84f43 dbeaef70b1"),
        ("Types", "A field that may hold no value, `age?: Int`, is now read with its `?` and handled where it stands, as in `ada.age? ?? 0`; a bare read is `AX1044`, and an unhandled `?` read is `AX1043`. A value goes in without the `?`: `ada.age = 37`, and `bob.age = None` empties the field. A `?` field left out of a construction starts as `None`, and writing `= None` on one is the warning `AX0471`. This works in `drx run` and in built binaries.",
         "4e3c8a7ad2"),
        ("Native code", "The self-hosted compiler's LLVM back end now compiles assignment to a place of fields and elements, assignment to an element of a `Bytes`, a `match` that moves out of a place, a `for` over tuples, `++` of two lists of non-scalar elements, `==` and `!=` of a type with no `eq` of its own by its derived order, and a struct that holds itself through a `List`. It now emits a program of 512 functions or more in parts, on all cores. The reference `drx build` now also compiles its functions on all cores, and its object is the same bytes on any number of cores.",
         "16af83e3c5 b428c4322a a982348961 9e7ccce104 5c5d61a7c3 dcef5334cb 4823b54d25 f7d37902f6"),
        ("Toolchain", "The compiler written in Draconyx now builds itself from a bootstrap seed checked into the repository, an object file for macOS on Apple silicon and one for Linux on x86-64. On those hosts its first stage no longer needs a build made through Rust. When the compiler's source uses a form the seed cannot read, the self-build says the seed must be cut again.",
         "c088e4e38e 00fa0a8bdf"),
        ("Spec", "The spec now says that the `tainted` and `secret` qualifiers are gone: a value from outside is std's `Tainted<T>`, and a value kept out of logs is std's `Secret<T>`. A `Tainted<T>` interpolated value makes the interpolated string a `Tainted<String>`. A `Secret<T>` is never an interpolated value; trying to interpolate one is `AX0420`, since it has no `show`.",
         "b2d56dcdb8 48c03da741 4bf7ac06d3"),
        ("Spec", "The spec now has a chapter on `comptime`: comptime calls, constants computed at build time, failures at build time, declarations made at build time, reflection through `std.reflect`, and code as a value. The spec lists `comptime` among its reserved words. A function type now names its parameters, as in `activation: (number: F64) -> F64`, and a function passed to a function is written as a label, a colon and that type. A result size the build computes is a `when` rule after the result type, as in `when row == top_row + bottom_row`.",
         "ff1c597236 5e685fa49b a1033c301b"),
        ("Spec", "The spec now keeps the `with nursery` block beside `run_all`: the block joins every child on exit, cancels the other children when one fails, and lets a child borrow from it. The spec now says that a change to a function, a type, a concept or a whole module reaches the running program with no restart. The spec no longer has lambdas anywhere; a function is passed by its name.",
         "23b11ef9e2 bd1f07fc93 1421dba0d4 4cfa5b9585 90809bca99 7c272025c7"),
    ]},
    {"date": "2026-11-28", "title": "Match arms name only their variant; docs as triple-quote blocks; drx lint; Map insert gives None", "items": [
        ("Syntax", "A `match` arm now names only its variant, `Circle ->`, and the payload is read through the narrowed place, `shape.radius`. An arm that binds the payload, such as `Circle(r) ->` or `Leaf(_) ->`, is now `AX0296`, with a repair that rewrites each read of the binder as the field. `Some`, `Ok` and `Err` arms are not refused yet. `drx migrate --only bare-arms` rewrites a tree, and std, the examples and the tests are rewritten.",
         "2edd053953 5228f42807"),
        ("Syntax", "A doc is now the `\"\"\"` block directly above what it documents, with no `@doc`; a leftover `@doc` is `AX0296`, with a repair that deletes it. A parameter line is now `* name: text`. `drx fmt` lays out every doc in one form, and `drx migrate --only docs` rewrites a tree's docs.",
         "a7fc43e723 22a02dbe84"),
        ("Toolchain", "`drx lint` is a new command for style and conventions, with `--json` and `--rules`. Its rules cover comment case and punctuation, failure messages, docs (missing, placement, layout, parameters), blank lines around blocks, and a function that shadows a prelude function. Its findings are never build errors: the build now skips every doc, and `AX0439`, `AX1218`, `AX1219`, `AX1220` and `AX1231` are retired.",
         "affaa14744"),
        ("Toolchain", "Required docs can now be switched off for a package with `[build] require-docs = false` in `draconyx.toml`, or for one run of `drx lint` or `drx doc --check` with `--allow-missing-docs`. An unknown key in `[build]` is `AX0813`, and a value that is not a boolean is `AX0814`. `drx fmt` no longer deletes a doc that documents nothing: it leaves the file untouched and says why.",
         "4876971846"),
        ("Toolchain", "`drx migrate --only conventions` now writes the comment, failure-message, doc and blank-line conventions into a tree, applying the same fixes `drx lint` suggests, and std, the examples and the tests are swept with it.",
         "63a39a540f"),
        ("Standard library", "`insert` on a `Map` or an `OrdMap` now gives `None`, and the value it replaces is dropped there. Code that wants the old value reads it first with `get`.",
         "2de650f981 def4306679"),
    ]},
    {"date": "2026-11-27", "title": "Every payload field named; generic bounds inferred; checked types written with extend and when", "items": [
        ("Syntax", "Every payload field of an enum variant now has a name; a positional payload is `AX0466` (\"this field has no name\"), with a repair that names each field. Reading a payload by position, `shape.0`, is `AX1002`. A one-field variant is still built without its label, and a variant of two or more fields takes them. `drx migrate --only payload-names` names the fields of a tree, and std and the spec are swept.",
         "3528521384 b4125d7288"),
        ("Types", "A generic function no longer writes `use` for a concept whose functions its body calls: the checker now reads the bound off the body, and callers see it in the function's signature. A `use` that the body already requires is the new `AX0461`, with a fix-it that deletes it.",
         "a8cdd91490"),
        ("Types", "A condition written inside a type, after a parameter's or a field's type, is now `AX1066`, with a fix-it that names a checked type, written `type Name extend Base when rule`. Lending a checked value with `borrow` where its base type is expected is now `AX1067` in `drx` too. A place of a checked type keeps its rule as a fact, so `size: Natural` gives `size >= 0`. `drx migrate --only refinements` rewrites conditions as checked types.",
         "922c27238b"),
        ("Interpreter", "A failure of a function whose success value is `None` now reaches its `match`, instead of being taken as success. An isolated extern declared `-> None` now gives its `Err` to its caller, in `drx run` and in built binaries.",
         "156a4b71aa 9b43eb8369"),
        ("Native code", "The LLVM back end of the compiler written in Draconyx now compiles `clone` of an enum, a struct, a tuple or an `Option`, and a copy of a `List` whose elements have destructors. It also now compiles a `for` that consumes a fresh `List`, an assignment to a field with a destructor, a part with a destructor moved out of a local, a list's `insert` at an index, `byte_of`, `==` of two `Bytes`, and `pass` as the `None` value.",
         "1dcd040776 b6379fe2ad 78779a7e40 9989ad802d 8f8c7e13d9 4c5d414f11"),
    ]},
    {"date": "2026-11-26", "title": "def, Unit and the old arms removed; unused values refused; abstract types and any fields; overloads, pointers and doc commands", "items": [
        ("Syntax", "Writing `def` before a function is now `AX0296`, and the fix deletes it, adding `-> None` where the head has no result type. `Unit`, `unit` and `()` are gone and `None` is the one word for no value, including in messages; the lower-case `none` is `AX0296` with the fix `None`. The old match arms are refused too: `_ ->` is written `otherwise ->`, and `fail X ->` is written `X ->`. `drx migrate --only def`, `--only unit`, `--only none` and `--only arms` rewrite a tree.",
         "91f6be81dd f5ac20f0a1 ec9e7fa150 848eeeb2da e0051a8b2e"),
        ("Diagnostics", "A statement whose value is not `None` and that nothing reads is now `AX0462`, and a call counts like any other value. Its fix writes the update form (`sum + a * b` becomes `sum += a * b`) or wraps the line in the new prelude function `discard(value)`. `_ = expr` is now `AX0296`, repaired to `discard(expr)`.",
         "9fd2245c68 e0051a8b2e"),
        ("Types", "`abstract type HttpError extend Error:` declares a type that is never built (building one is `AX0485`). The prelude now has the concept `Failure` with `message_of`, `chain_of_failures` and `set_inner_failure`, and std's abstract `Error` holds `message` and `inner_failure`. A field typed `any Priced, Shippable` holds any type that implements those concepts (a value that does not is `AX0486`), and at most one type may come first (a second is `AX0487`). A match arm that names a type tests an `any T` value's actual type and needs `otherwise` (`AX0488`).",
         "0dc7670336 1d70a33391"),
        ("Types", "`extend` is now the one way to declare a type from another, and there are no type aliases: `type X = Y` is `AX0495`, with a fix that writes `extend`. A refinement may add fields, checked at each construction. A field line may now start with `const` (a value fixed per type) or `override` (an inherited field given its value), checked by `AX0490` to `AX0493`. `super` before an argument calls the function written for its parent type: `price_of(super book)`.",
         "eca73e3b53 5fddba0059 642eef399e"),
        ("Types", "Two imports of one function name no longer clash: the call picks among them by labels, types and ownership, and a module's own function beats an imported one or the prelude's. `AX0253` remains only where a bare use is answered by two modules: two identical function signatures, or a type or constant both bring in; `AX0232` is retired. Functions that differ only in their result type are picked by the type the caller expects (`AX1065` when nothing says which). When several match, the most specific one runs, also inside a generic function.",
         "48863c031c"),
        ("Syntax", "Decorators are gone: a doc line `/export` exports a declaration, and `/deprecate: text` makes each use warn with `AX1232`. `@export` and `pub` are refused with a fix that writes `/export`, and `@heap` and `@inline` are removed (the build decides where a field is stored). `type strict Book:` is the form of a strict type and a pinned field writes `pin` in its type; `@strict`, `strict struct`, `@pinned` and `export` lines still build for now, each with a warning. `drx migrate` rewrites the old forms.",
         "a4e6dc1ba0 0dc3ad5119"),
        ("Safety", "Inside `trust:`, `@pointer` now reads a copy of the value at the address, `pointer@ = value` writes it, and `borrow @pointer` is the value itself; outside `trust:` each is `AX0801`. A value of a refinement type read through a pointer is now checked against its rule as it is made, in `drx run` and in built binaries. A value that breaks the rule stops the program with a message naming the type, the rule, the value and the `trust:` block.",
         "794f95eeda 1d219a7d38"),
        ("Native code", "The LLVM back end now lowers `any` values (fields, locals, concept calls and matches on the type), `==` and `!=` on `Option` values, and locals of deeply nested records from another package. It also reads `$name` globals and compiles only the branch of a `match` or `if` whose value the build already knows, so a Linux build never reaches Windows-only code.",
         "c52c5e4147 60f113d3b8 e51470bda6 3fde5917a3"),
    ]},
    {"date": "2026-11-25", "title": "Constants are never moved; std knows its CPU and OS; type parameters called type parameters", "items": [
        ("Ownership", "A constant is now outside ownership: it is never moved and never dropped, and reading it makes no copy. `take` before a constant, a field or element of one, or one from another module or std, is the new `AX0496`, whose fix deletes the `take` so the code gets its own copy. The spec's memory-model and constants sections now say the same.",
         "38a0919f38"),
        ("Standard library", "`FileSystem` gains `create_dir(path:)` and `rename(from:, to:)`, so a program makes a directory or moves a file without starting `mkdir` or `mv`. In `drx run` both follow the file policy of the other operations: a path outside the root, with a `..` part or leaving the root through a link is refused before anything changes, and a link is moved, never followed.",
         "d3c661f756"),
        ("Standard library", "`std.sys` now has the globals `$cpu` and `$os`, which ask the machine, and `drx` writes a module `std.build` with `os_name` and `cpu_name` for the machine the program is built for. A `match` or an `if` on a constant the build knows compiles only the arm it takes, while the checker still checks every arm. A module can now declare a global as `$name: Type = value`, export it and import it.",
         "e56ec2bc6c"),
        ("Native code", "The LLVM back end now lowers an `Ok` or `Err` pattern on a `Result` whose `Ok` carries no value, dropping the error as the interpreter does.",
         "37af1c901c"),
        ("Diagnostics", "Every message, help and fix-it text now says \"type parameter\", never \"letter\" or \"type variable\", and the spec's grammar, keyword reference and chapters say the same, calling the types written after a concept's name type arguments. About thirty more catalog pages now say in plain sentences what is wrong and what to do.",
         "d3e211e3ea 833593fa8f 20a1c9e9b7 7d4bea3e38"),
        ("Spec", "The spec now says std's concepts `Monoid`, `Group`, `Ring`, `Mappable`, `Filterable`, `Hashable`, `Serializable`, `Approx`, `Mergeable`, `Layout` and `Budgeted` declare their functions only, with no laws, as the standard library does.",
         "b630f30d5a"),
    ]},
    {"date": "2026-11-24", "title": "Diagnostics in a new layout; loops pick their walk from the body; global variables and drx lint in the spec", "items": [
        ("Diagnostics", "Every diagnostic now prints as one block: a bar down its left side in the colour of its kind, a badge with the file and line, the code with the spot marked `^^^`, then what is wrong, why and what to do as plain sentences, and last a `drx explain` pointer. `drx check` ends with one recap line, and `drx run`, `drx test` and `drx build` print a refused program the same way. A pipe, a CI log or `NO_COLOR` gets the same layout without colour.",
         "e4aa07dd85 4c87fab69d 495afb85b7"),
        ("Ownership", "A `for` head need no longer write a verb: the checker reads the loop body and picks the walk. Giving the elements away uses the source up, changing them borrows it, and only reading them leaves it alive. A type may write up to five `iter`, one per ownership, or one `iter(auto shelf: Shelf)` that takes the caller's verb. A walk the type does not write is `AX0481`, a body whose uses need two different walks is `AX0482`, and an `auto` copy that breaks its verb's rules is `AX0483`. `yield` needs no verb either, and `drx migrate` deletes the old verbs.",
         "94860c3727"),
        ("Syntax", "A call always carries its parentheses, so a pipe stage is written `|> collect()`; a bare stage such as `|> sum` is now `AX0497`, with a fix-it that writes the `()`. `drx migrate` and `drx fmt` add the parentheses across a tree, and a function passed as an argument, as in `map(transform = square)`, still takes none.",
         "b1a84ea8a9 ada9c6f937"),
        ("Safety", "A foreign library in `isolated` mode now runs in a helper process, in `drx run` and in built binaries: arguments and results are copied over a pipe, a call waits at most the `[native]` row's new `timeout_milliseconds` (5000 by default) and answers `Err(Timeout)` or `Err(NodeGone)`, and a helper that exits is restarted, up to five times in five seconds. On macOS and Linux, a library granted no `Network` permission runs with the network blocked; elsewhere it does not start. A `timeout_milliseconds` that is not an integer is `AX0814`, one that is not positive or sits on another mode's row is `AX0815`, and an isolated signature with a type the channel cannot copy, such as `String`, is `AX0811`.",
         "5434865ee7"),
        ("Spec", "The spec now says the program's environment lives in global variables: a `$name` of any type, declared in a module with a value or left for the program to bind, which any function reaches with nothing passed. `Service`, `use Service`, `provide` and the required `init` are gone, and a global that code reaches and nothing binds is a build error. std's console and clock make themselves, so `print()` and `now()` just work.",
         "304216123f"),
        ("Spec", "The spec now says a doc is a `\"\"\"` block directly above its declaration, with no `@doc`, and its parameter lines are written `* name: text`. Decorators are gone: `/export` and `/deprecate` are commands on a doc line, a type is visible outside its package only when exported, and `type strict Name` replaces `@strict`. The build skips every comment and doc; `drx lint`, a separate command, checks that each declaration has a doc (`AX1218`), that its parameter lines match the signature (`AX1219`) and that it says more than the name (`AX1220`), and checks the comment conventions.",
         "53746196e1 8674db6420 4f43fc8e07 421c4301d7 f089be0f7c"),
        ("Spec", "The spec now says `extend` is the one way to declare a type from another, as in `type Stock extend Int when natural_is_valid`; there are no type aliases, and `type X = Y` is `AX0495`. A member gives an inherited field its value with `override`, and may turn an inherited `const` into a plain field but never the reverse (`AX0493`). `super` before an argument picks the function written for the parent type, and a refinement may add fields; its `when` rule is an invariant proven when the program is built, checked at run time only for a value made from trusted raw memory.",
         "55b45ab405 45f0c33820 c9c3ee53fa 0b27e13071 993f44503a"),
        ("Spec", "The spec now has a chapter on signatures: a function's signature is its name, parameter names, parameter types, their ownership and its return type, in one module as across modules. Two functions that differ only in return type are picked by the type the call expects, and of overlapping functions the most particular one runs. The import error `AX0232` is gone; `AX0253` stays for a bare call that two modules answer with the same signature, and a module's own function outranks the prelude's.",
         "2e0c63dd94 20ce0db582 6fa0c0831f"),
    ]},
    {"date": "2026-11-23", "title": "Size rules separated by commas", "items": [
        ("Syntax", "Several rules after `when` on a size variable are now separated by commas, as a type refinement's rules are: `top(books: Vec<Book, n>, shelf: Vec<Book, m>) -> Book when n >= 1, n + m <= 9:`. `drx fmt` writes them back separated by `, `, and the repair of an old `where` keeps its commas.",
         "3c182af3f4"),
    ]},
    {"date": "2026-11-21", "title": "Failures passed up with ^; type for every type; // comments and @doc; where gives way to when; drx migrate", "items": [
        ("Syntax", "Prefix `!` now flips every bit of an `Int`, so `permissions & !2` clears a bit, and prefix `~` is `AX0474`, repaired to `!`. Bitwise xor is now written `|+` and its update `|+=`; `^|` and `^|=` are `AX0475`, repaired to the new form.",
         "5ed030dfa8"),
        ("Types", "`fail X(..)` now builds only when `X` is a failure: it extends std's root type `Error`, or writes `message` for itself; otherwise it is `AX1229`. A `match` on a call that can fail names each failure type as an arm (`NotFoundError -> ...`), with `otherwise` for the rest, and `^call(..)` passes a call's failure up, replacing `call ?? fail` (now `AX0296`, repaired to `^call(..)`). `match result = ^send(path):` handles some failures and passes the rest up, and such a head with an `otherwise` arm is `AX1230`. `?? fail X(..)` fails when a `?` function gives nothing.",
         "dfb7df2df8"),
        ("Types", "Arithmetic on a checked type such as `Natural` or `Positive` now calls that type's own `add` or `sub`, so `+`, `+=`, `++`, `-`, `-=` and `--` keep a `Natural` a `Natural`; std's `sub` stops the program below the rule, as an `Int` overflow does. An operator whose function can fail is passed up with `^`, as in `^(total - 1)`, and `^` on what cannot fail is `AX1059`, deleted by its fix. A function that calls itself with its own parameters unchanged, by name or through its operator, is now `AX0477`.",
         "314edf855d 5e10460248"),
        ("Syntax", "`type` now declares every kind of type, with `type Car extend Vehicle:` for a child; `struct` and `enum` are no longer reserved words, a declaration still written with them builds as before, and `drx migrate` rewrites `struct` as `type`. Every field stands on its own line with its own type, and a type with no fields has no colon. A field read through an `any T` value is now checked: a value put in whose type lacks the field, or has it at another type, is `AX1060`.",
         "1d4effe474 d7d461c66b c3139574d9 1961baeb07"),
        ("Syntax", "`//` is now the only comment, and a `#` is `AX0115`, repaired to `//`. A doc is now written `@doc \"\"\"...\"\"\"` on its own lines directly above the function, type or const it documents, its parameters listed as `* name - text` lines; a doc anywhere else is `AX0439`, whose fix moves a doc from under a header to above it. `drx fmt` and `drx migrate` write the new layout.",
         "ab57bacdab 1961baeb07"),
        ("Types", "`where` has left function headers: a rule on a size variable is now written with `when` after the result type, `top(best_sellers: Vec<Book, n>) -> Book when n >= 1:`, and checked at every call. A function's `where` is `AX0458`, whose repair writes the `when` form or deletes a bound.",
         "d65e549a41"),
        ("Types", "A type now belongs to a concept exactly when it has the concept's functions; laws no longer decide membership, a bound or a `when` arm, so `AX0432`, `AX0433` and `AX0723` are retired. A `when` arm that an earlier arm always covers is the new warning `AX1225`. A concept's header lists no type parameters, `concept Shape:`, and a leftover list is `AX1226`, deleted by its fix.",
         "4cd8be5272 5974d23fcc"),
        ("Toolchain", "The new `drx migrate` rewrites a file or a whole tree from the old forms into today's, including this day's `type`, `!`, `|+`, `//`, `@doc`, failure and `when` changes. `--check` lists what a run would change, and a second run changes nothing.",
         "da0243877a 1961baeb07"),
    ]},
    {"date": "2026-11-20", "title": "Failures caught by family; clone is a call; concepts named with use; dialects removed; registry dependencies", "items": [
        ("Types", "A match arm that names a failure type, `HttpError ->`, now catches that failure and every failure that extends it, and arms are tried in written order. An arm below the arm of a type it is or extends can never match and is `AX0602`, with an edit that moves it above. `fail any` in an arm is gone: it is `AX0296`, and its repair leaves `HttpError ->`.",
         "c45a53233e"),
        ("Syntax", "`clone` is no longer a keyword: a copy is the call `clone(value)`, and std's concept `Clonable` replaces `Clone`. A leftover `clone value` is `AX0296`, with a fix-it that writes `clone(value)`. A concept that declares no function, of its own or through the concepts it uses, is now `AX1224`.",
         "2b58109b0a"),
        ("Interpreter", "A field replaced as a whole, `shelf.box = Box(n = 99)`, now runs the destructor of the value it held before the new value takes its place, on a local, through a `borrow` parameter and through a `take` one. A binary built by `drx build` stores through the same path, so it releases the same values at the same assignment.",
         "949f134ef2"),
        ("Toolchain", "Dialects and language extensions are gone, from the spec and from `drx`. The grammar `drx grammar --machine` prints has no extension productions, and most of the dialect words are no longer keywords. A registry dependency, `fastjson = \"2.1\"`, now builds from a local content-addressed store at the version `draconyx.lock` pins: `drx lock --registry <dir>` chooses the pins and `drx fetch` copies them in, refusing bytes that do not match. A pinned package missing from the store is `AX0833`, and a mismatched or unpinned one is `AX0822`.",
         "3a4591034c cc12748f87 bee07af1b9 e20ce16d38 f315f35a2a 35149db3e1 4cc012535a"),
        ("Spec", "The spec now writes every declared type with `type`: there is no `struct` and no `enum`, and writing either is `AX0476`, with a fix-it that turns `struct X:` into `type X:`. Every field stands on a line of its own with its own type, and a type with no fields has no colon. A function that calls itself with its own parameters unchanged is refused at build time (`AX0477`).",
         "a368f374ad df73ca9dba a7bf7a4412 2d0184b3bb b85bba4398"),
        ("Spec", "The spec now has type refinements: `type Email = String when email_is_valid` makes a type from another by a named rule that returns `Bool`, several rules join with a comma, and an assignment to a refinement type builds only where its rule is proven. `where` leaves the language (`AX0458`), and a rule on a size variable is written with `when` after the result type, as in `head(vector: Vec<T, n>) -> T when n >= 1`.",
         "c2a8392fde 6ae525cfe0 f493d4cafd 6b0a5eff72 ef002eb835 bf14ea4fa3"),
        ("Spec", "The spec now has regular-expression literals, `re/^[a-z]{1,32}$/`, parsed at build time: a pattern that does not parse is `AX0473`, at the part that is wrong. `~` tests a text against a pattern and `!~` is its negation, `re/.../i` ignores case, and `find?(text, pattern = re/.../)` gives a match whose type the target chooses. Std's engine runs in linear time.",
         "86fbeb9a6e 39f7d82cf4 19fc7cd677 9e501c0085"),
        ("Syntax", "`abstraction` is now spelled `concept` (the old word is `AX0459`), and a function names the concepts it uses after its signature, as in `sum(take first: N, take second: N) -> N use Add:`. A bound in a `where` clause is `AX0458`, with a repair that writes the `use` list, and `Self` in a concept is `AX0454`.",
         "690ba18842 b722969fa5 4cc012535a"),
    ]},
    {"date": "2026-11-19", "title": "Struct inheritance with extend; formatting enforced at check; starting other programs; the self-hosted back end compiles from source", "items": [
        ("Types", "A struct can now extend another: `struct Car extend Vehicle:` gives `Car` every field of `Vehicle`, a `Car` is built flat and goes wherever a `Vehicle` is expected, and between a function for `Car` and one for `Vehicle` the value picks when the program runs. A second parent, a parent that is no struct or a cycle is `AX1221`, a field declared again is `AX1222`, and the old embed line is `AX1223`. A borrowed struct is changed field by field: assigning it whole is `AX1228`, and a child may be lent where its parent is borrowed.",
         "82e9cc4a15 abefe200b9"),
        ("Diagnostics", "`drx check` now refuses a module that is not laid out as `drx fmt` lays it out (`AX1217`, at the first line that differs, naming `drx fmt`), and `drx fmt` puts exactly one blank line between two functions. `main` must be `def main(take system: System) -> Result<Unit, E>`: any other shape is `AX0511`, and `drx run` refuses it. A law that checks nothing is `AX0713`, and trivial control flow such as `x == true` or `if c: true else: false` is `AX1243`, each with a repair.",
         "59943693e9 17ccf3fa97 72409245f4"),
        ("Toolchain", "The new `drx audit tcb` prints everything a build's guarantees rest on: trust code, in-process libraries, runtime components and allowlisted modules. `drx grammar --machine` prints the composed grammar as content-addressed JSON or in a Lark form for hosted decoders, and `drx doc --check` checks that every function has a doc that documents each of its parameters (`AX1218` to `AX1220`).",
         "1ca7d58b71 b23fdd5312 43491ddafc"),
        ("Standard library", "The prelude now names two checked integers, `Natural` (zero or more) and `Positive` (one or more), and a type of your own with either name is `AX1216`. `List`, `OrdSet`, `OrdMap`, `Option`, `Result` and `Ordering` are now `Ord` when their type arguments are, so `Some(1) < Some(2)` and `[1, 2] < [1, 3]` check. Views (`View<Bytes>`, `Str`) are not `Clone`.",
         "85eef7e03f 8d1e0baacb"),
        ("Safety", "A program can now start another program under a new `Process` permission, with `start(program, arguments)` and `wait(take child)`, narrowed by `only_programs`. A tainted program name or argument is `AX1022`, what the started program prints comes back as `tainted Bytes`, and `drx run` hands out `Process` only under `--live`. A buffer lent to C through `ptr(x)` in a `trust` block can no longer be written, exclusively borrowed or dropped before the block ends (`AX0301`, `AX0302`), and lending a value that is not `@pinned` to an in-process extern is `AX0832`.",
         "da2ec5e1e8 c9f4829ac5"),
        ("Native code", "The self-hosted compiler's LLVM back end now compiles programs from source: integers with their traps, strings, structs, enums and `match`, owned values with destructors, lists, maps and sets, generic code, services, struct families and std's own bodies, now written in Draconyx over libc. The self-hosted `drx` driver now answers `build` and `run` with the reference `drx`'s command lines, and `test` for a package that has no laws or examples to check. In the reference `drx`, where a refinement proves a divisor non-zero, a built binary now skips the run-time division-by-zero check in the package's own code.",
         "5e3b109d55 c2018be048 d728cda00f 2679705ebf 8139abf9e3 7cbb4141ec 9d15bd76e7 c21ddbfdc3 4fac08b7dc 608b2ba98d 57e6f1cd8a 9cc4613c84 d3389c5710 2f8129325a b247120fca d5b98b8281"),
    ]},
    {"date": "2026-11-17", "title": "Trust code gated in proof builds", "items": [
        ("Safety", "At the `proof` target, `drx check`, `test`, `verify` and `build` now refuse trust code in a module that the manifest's `[trust] proof-allowlist` does not name (`AX0828`), and an entry that names no module is the warning `AX0829`. The standard library's trust code is admitted at every target, so the list names only your own and your dependencies' modules; a std entry is the warning `AX0834`, with an edit that deletes it.",
         "b4eee64d44 2d6c4fea9b"),
    ]},
    {"date": "2026-11-16", "title": "Two enums may share a value name", "items": [
        ("Types", "A bare enum value is now looked up in the type expected at its spot (the matched type, the parameter it is passed to, an annotation, the declared return type), so two enums may share a value name. Where nothing is expected and the name is in two enums, it is the new `AX0470`, with a fix that writes the binding's type.",
         "af40def2d7"),
    ]},
    {"date": "2026-11-15", "title": "One LLVM back end; drx publish, tune and replay; cluster substrate and Merged values", "items": [
        ("Native code", "The spec now names one code generator, LLVM: `dev` and `test` builds run it without the optimizer, `release` and `proof` with it. The tier contract binds the release optimizer, so a release build prints, byte for byte, what a `dev` build of the same program prints and exits with the same status. `Float` arithmetic is IEEE 754 binary64 at every tier with no fast-math, and the only law-driven rewrites are a catalogue of three over folds (split fold, strided accumulation, parallel reduction), each consuming only exact laws at or above the target's minimum mode.",
         "78100e8e6f b6ea2a21e8 05e74e38d1"),
        ("Toolchain", "`drx publish` is new. A path dependency is `AX0202`, and a missing version, or one below the minimum that the changes to the public surface since the last published bundle force, is `AX0203`. The package must also match its lock, check, and pass verification at `release`. `--dry-run <dir>` writes the bundle (package card, compiled summaries, surface and trust records, source) into a local registry directory, and a package card over its budget is published whole with the warning `AX0204`.",
         "c43dbc0333 05e74e38d1"),
        ("Toolchain", "`drx tune` enumerates an `@autotune` block's search space in source order and decides every law gate before measuring: a candidate whose gate fails is reported with its code, such as `AX0701`, and never runs. The fastest measured candidate is written as a `_pinned` schedule, with a `[[schedule]]` row in an existing `draconyx.lock`, while `drx bench` runs the same search and writes nothing. `drx run --record <dir>` records a run's service traffic and a hash of every training step, and `drx replay` re-runs the program from that recording alone, up to a given step, and reports the first step whose hash differs.",
         "480cba9888 a37dfdd841"),
        ("Syntax", "A module that activates a dialect with `use extension` now parses that dialect's forms where they are written. Each dialect is checked when it loads, and so are the dialects one module activates against each other, under eight new codes from `AX0901` to `AX0908`, such as two dialects reserving one keyword (`AX0907`). `drx gen schema` writes a PostgreSQL database's tables as a checked-in module of `Query` `table` declarations. A column outside its type map is `AX0826`, and `--check` reports drift as `AX0827`.",
         "874319ac1b a17b82d388 a89858fef4 05e74e38d1"),
        ("Agent daemon", "Several clients can now reach one workspace daemon at once, each on its own connection, and `initialize` gives each a client identity. A fork's one writer is the client that created it. A write, `drop-fork` or `merge-fork` from any other client is the new error kind `fork-writer-held`, and asking for an identity another live connection holds is `client-identity-held`.",
         "dee41152cb 05e74e38d1"),
        ("Standard library", "Every binary now carries a cluster substrate: SWIM membership with gossip, failure detection decided by majority, joining through one seed address, and 256 shards rebalanced on every join and leave. The `[deploy]` key `cluster` switches it on, `cluster_seed` and `cluster_listen` give its addresses, and the environment can override each. `std.dist` gains `Merged<T>`, a replicated `Mergeable` value whose writes and reads are local on either side of a partition and whose replicas converge through `T`'s own `merge` once the partition heals.",
         "65f5ad3483 8b8a2c3129 05e74e38d1"),
        ("Safety", "Each `[native]` library's `[permissions]` row is now checked by the library's mode. An `in_process` library whose row is missing or is a list is `AX0830`, with an edit that writes `\"unbounded\"`, and `\"unbounded\"` on any other row is `AX0831`. A sandboxed or isolated library with no row is budgeted to nothing.",
         "95fdce7632 05e74e38d1"),
        ("Types", "An explicit `from` whose argument already has the target type is now the identity conversion and needs no conversion function. A `from` into a type with no conversion from the argument's type is now one `AX0420` naming the missing conformance, such as `From<Int>`, instead of `AX1001` beside `AX1007`. `Pytree` is now derived structurally: a struct, tuple, `List` or `Array` through which a tensor is reachable is one, so the standard library's tree walks and checkpoint functions carry their `Pytree` bounds.",
         "3f571790a6 515008468a"),
    ]},
    {"date": "2026-11-14", "title": "Cloning a type parameter's value needs a Clone bound", "items": [
        ("Types", "`clone x` on a value of a type parameter now needs `where T: Clone`. Without the bound it is `AX0420` at the operand (\"type parameter `T` has no `Clone` bound\"). Before, it checked clean and an instantiation could copy a type with no `Clone`.",
         "3c40ae6654"),
    ]},
    {"date": "2026-11-13", "title": "Generators with yield; naming rules enforced; a pinned solver discharges laws", "items": [
        ("Syntax", "A function declared `-> Generator<T>` now gives its values one at a time with `yield`, and `for` walks the generator a call returns. The call runs none of the body: each step runs it to the next `yield`. `yield` is a reserved word; a `yield` outside a generator is `AX0452`, and a generator body that gives back any value other than another generator is `AX0453`.",
         "8b27780556 4b466065b7 8e68f1088e 4da3ce9068 a3c91e95c4"),
        ("Syntax", "The compiler now checks naming rules as errors. Types and constructors are UpperCamel, and every value name, `const`s included, is lower_snake (`AX1201`). No type may take the name of a prelude type (`AX1216`), and a function's leading word must keep its promise: an `is_` function returns `Bool`, and an `into_` function takes its first parameter with `take` (`AX1205`). The standard constants are now `int_min` and `int_max`.",
         "65cab49641 c8dea6338b"),
        ("Types", "`some C` is removed: written in a type it is `AX0296`, and a function returns its named type instead, so std's iterators are named types such as `Chars`. `any C` now appears only inside data and as a result whose type is decided at run time. A parameter of type `any C` is `AX0434`, and an `any C` result that always returns one type gets the warning `AX0435`.",
         "e67465e676 5f62f6da94"),
        ("Laws", "At the `release` and `proof` targets, a solver pinned in the toolchain now discharges each `proven` law that its own proof does not close, and a law it cannot prove fails the build (`AX0711`). At those targets `drx check` now also asks a solver to prove each refinement the checker left open, reporting `AX1057` for one it cannot prove, and dev and test builds check such refinements at run time. A law's `proof:` block is now checked: a goal left open is `AX0722`, and a proof that is not total, such as one that appeals to its own law, is `AX0745` to `AX0748`.",
         "796b0853a9 ab7f5ce4f3 0593f9c4d2 da2132bc1b 1a922c9256 347e5948ec b8ec8d5b9d 1c8cbcb40b"),
        ("Safety", "The manifest's `[permissions]` table is now enforced. A dependency that reaches a permission its row does not grant is `AX0507`, and grants narrow along the dependency graph, because a package passes on only what it holds. The new `drx add` writes a dependency's row and asks which permissions to grant, and `drx run` now gives `main` a sandboxed `System` by default, whose `Network` records and refuses every request; `--live` gives it the full powerbox.",
         "9f221f0c4e 4308769dc4 6543ee3d01 63b97d7c9d a02dbdd69c"),
        ("Toolchain", "The new `drx lock` writes `draconyx.lock`, which pins the toolchain and every path dependency by hash; an input that no longer matches it is `AX0822`, and a `release` or `proof` build then builds nothing. The compiler now checks the manifest's `edition` (`AX0212` for an unknown one), and `drx migrate --edition` moves a package between editions. A package can order its modules in `[[layer]]` tables in `draconyx.toml`, where a reference up a layer is `AX0817`, and a module under an `internal/` folder can be reached only from inside its parent's subtree (`AX0281`).",
         "601c775ba8 e395aade1c 876ce64507 a02dbdd69c d06914af48"),
        ("Agent daemon", "The agent daemon now serves `rename-def`, which rewrites every reference to a definition in one transaction. It also serves `why-conformance` and `why-not`, which use recorded witnesses to explain why a type does or does not conform to an abstraction. `callees`, `call-path` and `provenance` answer questions that otherwise mean reading one definition after another, `search` and `outline` now cover the standard library and dependencies, and a `put-def` now adds, in the same write, the plain `use` line its definition needs when exactly one import fits.",
         "2c4965bc46 00aa0c1d6e c8b1df645a c4d32d5874 aac5396e8f 3be2d03cd5 aa592f1689"),
        ("Types", "The standard tensor operations, such as `matmul`, the reductions and `transpose`, now check shapes at each call: a `matmul` whose inner axes disagree is `AX1001`, naming the axis and both extents, and each result carries its computed shape on to the next operation. A `?` axis now stands for an extent known only at run time, and the checker types `as_static` as opening it to a fixed size.",
         "4c2394274d ec44aac8e6"),
    ]},
    {"date": "2026-11-11", "title": "Consts computed at build time; match arms narrow; remote enforced; drx fix", "items": [
        ("Types", "A `const` initializer is now evaluated once, at build time, and may call only pure functions: one that reaches a service, a permission, an `extern` or a `trust global` is `AX0442`. One that traps is `AX0443`, one that exceeds the evaluation quota `AX0444`, one the build cannot evaluate `AX0445`, and consts that read each other `AX0446`. The spec now defines these rules in a Constants paragraph.",
         "55c52cf0e3 abb5798f3d 72c5ddaea0 639cade1d3"),
        ("Types", "A `match` arm on a variant with named fields may now name just the variant (`Refunded ->`). Inside it, the matched value is narrowed to that variant, so its fields are read with `.` (`payment.amount`). Reading another variant's field, or reading after a write to the value, is `AX1002`. A `match` over a call whose arms read payload fields is the new `AX0450`, with an edit that names the value first.",
         "f1c6de4cc7"),
        ("Safety", "`remote` is now enforced: a field read on a remote value is `AX0447`, a `remote T` used where a plain `T` is expected is `AX0448`, and `share` or `watch` of a remote value is `AX0308`. The value a `sandboxed` or `isolated` foreign call returns is now `tainted`, like network input, so it reaches an unmarked position only through `endorse` (`AX1022`).",
         "5e7a534d75 1070efdade"),
        ("Toolchain", "`drx fix` now applies every suggested edit marked `always` as one transaction, writing all files or none, and then checks again. A `maybe` edit is applied only when it is passed back with `--edits`. More diagnostics now carry edits, and each `maybe` edit states its consequence: `AX0601` adds the missing arms, `AX1003` the missing fields, `AX0321` offers `share`, `take` or `clone`, and `AX1005` and `AX1008` write the annotation or label.",
         "36d9d5df42 597d14d38b cde84b5a89"),
        ("Laws", "`drx build`, `drx test` and `drx verify` now take `--target` with `dev`, `test`, `release`, `proof` or a profile from the manifest's `[targets]` table; an unknown target is `AX0727`. `dev` runs no law, `release` fails on a failing law, witness or test, and `proof` also refuses each `trust` or `checked` law and each `proven` law not discharged. The new `drx suggest-laws` proposes laws for a module's operations and keeps only those that hold on every sample it runs.",
         "2f6d192640 14ef278690"),
        ("Agent daemon", "The agent daemon now serves `who-conforms`, `what-conforms`, `explain`, `explain-dispatch`, `suggest-laws` and `audit-trust`. `drx audit trust` prints the last of these: every `trust` block, conformance and global, with its rationale, module and hash. The spec now has an appendix that fixes the interface's method names, payload schemas, error kinds and framing.",
         "359210ee8c 4d4fa94a70 bd1e303d66 57fbd6d187 46c44d85a6"),
        ("Native code", "An `extern \"C\"` function in `in_process` mode now runs in `drx run` and in built binaries. The library is opened or linked and called directly, with `Int`, `Float`, `Bool`, `Byte` and `Ptr` values crossing the boundary. Any other parameter type, or more than six integer or eight `Float` parameters, is the new `AX0811`, which `drx run` and `drx build` report before any code runs.",
         "39c9a0adf1"),
        ("Standard library", "`graphemes`, `words`, `sentences`, `normalize`, `to_upper`, `to_lower` and `trim` now follow Unicode 17.0.0, the same in the interpreter and in native code. Segmentation follows UAX #29, and `normalize` handles NFC, NFD, NFKC and NFKD. `std.text` gains `is_whitespace`, `is_xid_start`, `is_xid_continue` and `general_category`.",
         "ecde22152b e97de4826c"),
    ]},
    {"date": "2026-11-09", "title": "Abstraction defaults now fill bare bounds", "items": [
        ("Types", "An abstraction's default type arguments now apply wherever the abstraction is named: in a `where` bound, a `require` clause and a `when` arm, as in a type. Given `abstraction Shl<Rhs = Int>`, a bare `where T: Shl` is now `where T: Shl<Int>`, so `value << 1` checks, and a type that shifts by a `String` meets neither. The spec now says so.",
         "8056dbd98e"),
    ]},
    {"date": "2026-11-08", "title": "New comment, function and binding forms; failure inferred; lock order checked", "items": [
        ("Syntax", "`#` now starts a comment, and a `\"\"\"` block is a declaration's documentation: directly under a function's header, first in a type's body, or directly above a `const`. A block anywhere else is the new `AX0439`, and an unclosed one is `AX0104`. The spec now defines both forms.",
         "a1fce4aec0"),
        ("Syntax", "A function can now be declared without `def`, as `find(id: Int) -> User:`; declared this way it writes its result type, and a function that gives nothing writes `-> None` (leaving it out is `AX0264`). `@export` and `@strict` now mark a declaration, one per line above it; in a module that writes `@export`, an item without it is hidden from other packages, and exporting a function that shows a hidden type is `AX0240`.",
         "8a9d07b6cb 01e4eda343"),
        ("Syntax", "Inside a function, the first `=` on a name not in scope now declares it, without `let`: `count = 0`, `rate: Float = 0.05`. Declaring such a name again in its scope, or shadowing it with another binder, is the new `AX1029`, and a name declared this way whose value no path reads, such as the typo `totl = total + 1`, is the new `AX0319`.",
         "095ca9411d"),
        ("Syntax", "Compound assignment (`+=`, `-=`, `*=` and the others) and the statements `x++` and `x--` now exist; `y = x++` is `AX0268`, and `drx fmt` now writes `x = x + y` as `x += y`. `**` is now a power (`-x ** 2` is `-(x ** 2)`), `~x` a bitwise NOT, and `not in` the negated `in`.",
         "b319d6bab2"),
        ("Types", "A function can now fail by writing `fail value` in its body, with nothing about failure in its signature: the checker infers which functions can fail, through function values too. A call that can fail is handled where it is written, by a `match` with `ok` and `fail` arms, or its failure is passed up to the caller; a call that does neither is the new `AX1040`. `drx run` and built binaries both run these forms.",
         "23d18bd6cc 79d99b0df2 eb10f75e74 a217e1158b 8eaae3c359"),
        ("Concurrency", "A lock is not re-entrant, and the checker now refuses taking a lock again while the same task holds it, directly or through a chain of calls (the new `AX1055`). Taking two locks in opposite orders anywhere in a program, which can leave two tasks waiting on each other forever, is the new `AX1056`, and the spec now has a section on lock order. At run time a lock is now held until its guard ends, in `drx run` and in built binaries.",
         "909edf34f9 ecda0ec027"),
        ("Safety", "Process-global mutable state is now declared with `trust global`, which replaces `trust static` (`AX0296`, with the repair), and only in a module the root manifest lists in `proof-allowlist`; anywhere else it is the new `AX0285`. Assigning to a global now runs in `drx run` and in built binaries. A dependency whose `[dependencies]` row says `trust = false` may now hold no trust code at all (`AX0807`).",
         "f4f764f621 b1952f0fe2"),
        ("Standard library", "`Console.print` and `Console.write` now cannot fail: output that never reaches its stream, through a broken pipe or a full disk, is lost output, the program runs to its end, and the run exits 1 with a lost-output message. `Map` and `Set` now have `is_empty` and `clear`; a `for` loop over a `Map`, `OrdMap` or `OrdSet` now works, borrowing or with `take`, and a plain `for` over a `Set` now borrows instead of asking for a copy.",
         "ac786ae944 606c34e307"),
    ]},
    {"date": "2026-11-07", "title": "Taint follows computation; raw pointers stay in trust; law shapes checked", "items": [
        ("Safety", "A value computed from a `tainted` or `secret` one now keeps its marker through arithmetic, comparison and logic operators, pattern binders, destructuring and field reads, and a `tainted` one through string interpolation, so each of these routes is `AX1022` or `AX1023` where the value meets an unmarked position. Branching on such a value stays legal. `endorse` and `declassify` now refuse a view as their value (`AX0438`), and new `to_bytes` and `to_string` overloads keep the marker on the owned copy.",
         "d2ace5dd81 9e98365d4d"),
        ("Safety", "A raw `Ptr<T>` can now be created only inside a `trust` block (`AX0721` elsewhere), and neither a `Ptr` nor a struct holding one is `Sendable` or `Foreign` unless a trust conformance vouches for it. A trust conformance of `Sendable` on a generic type now holds only where its type arguments are `Sendable`.",
         "38169150b3"),
        ("Standard library", "A live `FileSystem` now has a root, the package root under `drx run` and the launch directory for a built binary, and nothing leaves it: host-absolute paths, paths with a `..` component and symbolic links that lead out of the root are refused. `drx run --fs-root <dir>` anchors it elsewhere, and the new `FileSystem.kind` says what a path names, following links.",
         "d35ea5168d 2761388dfd"),
        ("Laws", "A law's shape is now checked at `drx check`: a verification mode on a `pass_rate` law is `AX0716`, a rate outside (0, 1] `AX0717`, a bare predicate body without `pass_rate` `AX0718`, a rate or tolerance that is not a `Float` literal `AX0719`, and a qualifier that disagrees with the body's operator `AX0720`. Inside a law body a free variable no longer supplies the argument label it spells, so `minus(left, right) == minus(right, left)` is `AX0256` instead of a law that compares a call with itself.",
         "5def3eea4f c9a29c65aa"),
        ("Types", "An integer literal outside its type's range, such as an `Int` outside the signed 64-bit range or a `Byte` above 255, is now the compile error `AX0436`; before, it ran as 0 or as an `Int`. A `\\u{...}` escape naming a surrogate or a value above `10FFFF` is now `AX0106` in a character literal too, and a map literal with `Float` keys is refused (`AX0421`).",
         "3304450521"),
        ("Types", "A refinement `v in 0..4096` over integer-literal bounds now means `0 <= v and v < 4096`, so the two spellings are one type with one content hash, and a guard written one way proves the other. Two refinements are now the same type only when the names in their predicates also resolve to the same things, not merely when their text matches.",
         "1239e342d9 d627a31268"),
        ("Interpreter", "A run of consecutive statement-level `when` arms now runs as one cascade, in `drx run` and in built binaries: the first arm whose test holds runs, and none need hold. Such a statement now discards its arm's value, and a `break` or `continue` with no loop around it in the same function is the new `AX0430`.",
         "25c5d0eaf9"),
        ("Toolchain", "Content hashes now cover five parts of a definition they missed: tuple labels, the verb of a `for` loop or a lambda parameter, a lambda parameter's default, `trust def`, and a written type the compiler keeps less of, such as `@heap Grid<Int, Int>`. A closure hash now also moves when a `const`, a field default, a chosen witness or a standard-library item it reads changes.",
         "a1f07d53fe b666b65b0f"),
    ]},
    {"date": "2026-11-06", "title": "Abstractions met by inference; generic functions without type lists; laws decide membership", "items": [
        ("Types", "A type now satisfies an abstraction when functions with its operations exist for it in any module the program uses; `extend` blocks and the `include`, `!include` and `asserts` clauses are removed (`AX0296`, with a fix). A function may have the body `derived` for `compare`, `hash`, `generate` and `shrink`. Two modules that each supply the same abstraction's operations for one type are `AX0422`, settled by a `[conformances]` row in `draconyx.toml`.",
         "b930b3568c"),
        ("Types", "A function now declares no `<...>` list: a single capital letter in its signature is a type variable, and a single lowercase letter in a size position a size variable. A call writes no type arguments, and a variable nothing fixes by the end of the statement holding the call is `AX1025`. Axes are passed as labeled arguments, as in `softmax(tensor = logits, over = classes)`.",
         "e9b4daad17"),
        ("Laws", "A type is now a member of an abstraction only when it has the operations and breaks none of the laws, which the build checks and caches. A bound at a type that breaks a law is `AX0432` with the counterexample, a bound at a type with no generator for a law is `AX0433`, and a function in the package that makes its type break a law is the warning `AX0714`. Law qualifiers such as `Add associative` are removed (`AX0296`); std declares `AssociativeAdd` and `CommutativeAdd` instead.",
         "9ddf3df8c7 b930b3568c"),
        ("Types", "Two overloads of one name whose parameter types are the same and that differ only in their labels, such as `area(rect: Rect)` beside `area(shape: Rect)`, are now `AX1027`. A bound now also supplies the operations of the abstractions its abstraction requires, so under `where T: HasPerimeter` a function can call `area`.",
         "81bec1e471 b9b8e2f6e2"),
        ("Ownership", "Once a `match` arm is taken, the scrutinee's borrow now ends at the last use of the arm's binders, so an arm can write the map it looked in. Assigning a whole new value to a `borrow` parameter, as in `counter = counter + 1`, now reaches the caller, in `drx run` and in built binaries.",
         "5cf63da831 4075b3b36c"),
        ("Standard library", "An empty `{}` now builds a `Set` where a `Set` is expected, `len` takes a `Map` or a `Set`, and a `Str` shows as its text. `replace` and `int_of_text` now also take a `String`, and `FileSystem.read_to_string` reads a whole file as text. `Array` now has a generator and a shrinker, so std's `Sequence` law is checked for it at a fixed size.",
         "2659ca296d 5984f90694"),
        ("Agent daemon", "`get-def`, `put-def` and `delete-def` now treat a definition as ending at its own last line, so a write no longer removes the comments or the doc block of the definition below it, and a definition inserted after another lands above that doc block.",
         "a7d7282ab3"),
        ("Toolchain", "A Tree-sitter grammar and a Zed extension now color Draconyx source in the Zed editor.",
         "36aa653813"),
    ]},
    {"date": "2026-11-05", "title": "drx test refuses ownership errors; daemon names the keys it ignored", "items": [
        ("Testing", "`drx test` and `drx verify` now refuse a package with ownership errors, as `drx run` and `drx build` do, printing the diagnostics as `drx check` prints them. A refused package now exits 3, so it can be told apart from a failed obligation, and `--force` runs the obligations anyway.",
         "8fefeeaa9d"),
        ("Syntax", "A line that begins with `and(` or `or(`, with no space, now starts a new statement calling a function of that name instead of continuing the previous line as a boolean operator. `and (` and `or (` still continue the line.",
         "e0f35708a4"),
        ("Agent daemon", "Every daemon answer now ends with `ignored`, the request keys it did not honour, such as a misspelt key or a value of the wrong type, and `initialize` now lists every error kind. The new `new-def` adds a definition to a module.",
         "e4582e4792"),
    ]},
    {"date": "2026-11-04", "title": "Agent daemon write lock freed on a crash; takeovers reported", "items": [
        ("Agent daemon", "The workspace write lock is now held by an operating-system lock where the file system supports one, so a crashed daemon's lock is free at once and a running daemon keeps its lock however long it idles. A daemon that has lost the lock now fails its next write with `write-lock-lost`, and a write that takes a lock over says so in `reclaimed_lock`.",
         "78dfa60846"),
    ]},
    {"date": "2026-11-03", "title": "Keywords renamed to abstraction, require, take and watch; overload families told apart", "items": [
        ("Syntax", "The keywords are now `abstraction` (was `capability`), `require` (was `requires`), and `take` and `watch` for the owning and non-owning verbs (were `transfer` and `observe`). An old word where no name can stand is `AX0296`, with a fix that writes the new one; elsewhere it is an ordinary name. std's `take` on a list is now `remove_at`.",
         "2cf0db7488"),
        ("Types", "Two definitions of one name and label set are now `AX0233` unless they answer one operation of an abstraction or service for different types or arguments, as two `from(value: HttpError)` into two error types do. Each member of such a family now has its own address, so a call runs the member its types select and an `Int` binding can no longer hold a `Float`.",
         "8afa42a584"),
        ("Laws", "A failing law over `Float` now reports small, readable counterexamples such as `0.0, 0.0, 1.0`: the shrinker tries the simplest candidates first, by a fixed order that puts short decimals before long ones and finite values before infinities and NaN.",
         "da7841b9e5"),
    ]},
    {"date": "2026-11-02", "title": "User-built standard handles refused; secret values lose Show; consts copied", "items": [
        ("Safety", "The checker now refuses standard handles built by user code: a literal of a standard-library "
                   "`strict` type, such as `File(descriptor)`, `Task` or `Sender`, is `AX0241`, and writing a field "
                   "of `System` is `AX0242`. For now, a `std.kernel.launch` outside a `trust` block is the new "
                   "`AX0802`.",
                   "44850f86 45af468a 848dfae2"),
        ("Agent daemon", "The resume and package cards are now measured against their token budgets over their own "
                         "rendered text, not the JSON that carries them, and now return that text. A package card "
                         "over its budget is served whole and says so (`over_cap`).",
                         "5a18275f"),
        ("Safety", "The checker now denies `Show` and `Serializable` to any value that is or holds a `secret`, such "
                   "as a `List<secret Int>`, so interpolating one into a string is `AX0420`. A `strict` struct "
                   "holding a permission at any depth, as in an `Option<Network>` field, is now `AX0510`.",
                   "aa20abc6 95e7133f"),
        ("Ownership", "Every read of a heap `const` now yields a fresh copy, in `drx run` and in built binaries, so "
                      "changing a copy no longer changes the `const`, and each copy runs its destructor. Writing to "
                      "a `const`, or borrowing one exclusively, is the new `AX1024`.",
                      "0dcc55ce"),
        ("Types", "Capability arguments now count in more places: a type that includes or asserts `Conv<Int>`, or "
                  "an `any Conv<Int>`, no longer meets `Conv<Bool>`, at check time or in `when` dispatch. `x + "
                  "true` under `T: Add<Int>` is refused, and `when` arms differing only in `Item =` bindings no "
                  "longer clash.",
                  "7c04cfac d543f41d a1f50c1b 3ec17c0c 44290e89"),
        ("Services", "The checker now follows the services a function value needs through more routes: `with` and "
                     "`select` binders, fields that store it (also inside a `List` or `Option`), lambda parameters, "
                     "loops and `when`-dispatched returns. A missing provider (`AX0501`) or an exceeded `requires` "
                     "(`AX0502`) reached that way is now reported.",
                     "ee6d7646"),
        ("Concurrency", "A field write through a `MutexGuard` is now checked as a write to the value it protects, "
                        "so the spec's `Mutex` example checks; through a `ReadGuard`, writes and exclusive borrows "
                        "are refused. The spec's producer/consumer example now hands the producer its `Sender`, so "
                        "the channel closes.",
                        "6318a002 6c7b7912"),
        ("Formatter", "`drx fmt` now lays out `select`, `provide locally` and `syntax-parameterize` statements "
                      "instead of copying them verbatim, aligning `select` arms as it aligns `match` arms. Law "
                      "qualifiers not joined with `+`, as in `Add associative commutative`, are now the parse error "
                      "`AX0260`; before, only `drx fmt` rewrote them.",
                      "85b91fd8 d4a1d34d"),
    ]},
    {"date": "2026-11-01", "title": "Agent daemon re-reads the workspace; operators consume; values drop at block end", "items": [
        ("Agent daemon", "The agent daemon now re-reads the workspace before every request, so a write whose `base` "
                         "predates an edit made outside it is refused as a conflict. Its disk mirror is all or "
                         "nothing: files are staged first, and a failed rename restores those already replaced.",
                         "c53765b4"),
        ("Ownership", "The ownership checker now makes `+`, `-`, `*`, `/`, `++` and unary `-` consume heap-backed "
                      "operands, as the spec requires, so a later use is `AX0312`. A value still wanted is cloned "
                      "at the operator: `clone greeting ++ name`. Copy-class values such as `Int` are read as "
                      "before.",
                      "acf18cdd"),
        ("Ownership", "Owned values are now released at the end of the block that declares them, not of the "
                      "function, and temporaries at the end of their full expression, on every exit path. "
                      "Destructors that never ran now do: for `transfer` arguments, moved `match` payloads, "
                      "discarded temporaries and chains over 64 deep.",
                      "e2aecbe6 4cad4e03"),
        ("Testing", "`drx test` and `drx verify` now fail when an obligation could not be evaluated, unless "
                    "`--allow-unsupported` is passed; a law violation fails either way. `AX0707` is now titled "
                    "“coverage shortfall” and names its cause, such as a definition with no body, in the JSON "
                    "output.",
                    "21d082be"),
        ("Interpreter", "At run time, `==`, `compare`, `show` and capability operations now use the witness written "
                        "for the full type. With witnesses for `Box<Int>` and `Box<Bool>`, the interpreter and "
                        "native code used to run the first for every `Box`. A `when` arm's associated-type bindings "
                        "are now part of its test.",
                        "6c60f15b"),
        ("Types", "A written type with the wrong number of arguments, such as `Duo<Int>` for `struct Duo<A, B>`, is "
                  "now `AX0429`. An alias fills a left-out parameter from its default, as a struct does: with `type "
                  "Pair<A, B = A> = (A, B)`, `Pair<Int>` is `(Int, Int)`.",
                  "128f1395"),
        ("Diagnostics", "A dependency cycle (`AX0211`) is now reported at the `use` that enters it or the manifest "
                        "row that closes it, with the cycle printed; an import whose root is no module or declared "
                        "dependency (`AX0231`) names the `[dependencies]` row to add. A single fault in a core "
                        "construct, such as a chained comparison, gives one diagnostic.",
                        "c07338ea 6075459c 4d65c705"),
        ("Toolchain", "A redundant parenthesis no longer changes a definition's content hash; most existing hashes "
                      "changed once as a result. A member of a type-dispatched family is now addressed by its "
                      "canonical type (`@Loud`, not `@(Loud)`), so `drx fmt` no longer moves its address.",
                      "62225a84 e21a972a"),
    ]},
    {"date": "2026-10-30", "title": "Stricter type and borrow checks; two new diagnostic codes", "items": [
        ("Types", "A value lent at an exclusive `borrow` position now keeps its type arguments exactly: a "
                  "`Box<Cat>` can no longer be lent as `borrow Box<any Animal>`, which let a `Dog` be written in "
                  "and crashed `drx run`. The refusal is `AX1001` where the borrow is taken.",
                  "76f55ef9 e21a972a"),
        ("Types", "A bound now meets a requirement only when the capability arguments agree: `where T: Conv<Int>` "
                  "no longer satisfies `T: Conv<Bool>` (`AX0421`). Coherence is judged per instance: `Box: "
                  "Conv<Int>` and `Box: Conv<Float>` from two modules no longer clash, while two origins of one "
                  "instance are `AX0422`.",
                  "505ec66f 9061202a"),
        ("Types", "Two kinds of silently accepted code are now errors. Explicit type arguments at a call are "
                  "checked: `id<Int>(x = true)` is `AX1001`, too many arguments the new `AX0429`. A string pattern "
                  "with an interpolation, which could never match, is the new `AX0606`.",
                  "9c5b1945 5b9100ac"),
        ("Ownership", "The ownership checker now follows real control flow (`return`, `break`, `continue`, `elif`, "
                      "`let ... else`), so correct code it refused with `AX0301` or `AX0302` passes. It also keeps "
                      "the borrows a view or closure carries through copies and constructors; copying a view "
                      "holding an exclusive borrow is `AX0321`.",
                      "8a224b75 1ba7ae53"),
        ("Formatter", "Two things `drx fmt` drops no longer change a program's meaning. A redundant parenthesis no "
                      "longer affects the checkers or run-time behaviour (`parse(s)?` could trap where "
                      "`(parse(s))?` passed), and a `transfer` before a fresh temporary is typed, hashed and "
                      "ownership-checked as the temporary itself.",
                      "41dfb38a 01cdaa8c"),
        ("Syntax", "In a type, `transfer` is now accepted only in a function type's parameter list, as the grammar "
                   "says; elsewhere it is `AX0260`. `share remote` and `observe remote` are refused in every "
                   "position, `let` annotations and parameter qualifiers included (`AX0308`).",
                   "8e0ab049"),
        ("Standard library", "`Map`, `Set`, `OrdMap` and `OrdSet` now find, insert and remove keys through the key "
                             "type's own `eq` or `compare`, in both the interpreter and native code. A key type "
                             "with its own equality could hold two equal keys and miss a key just stored.",
                             "18a6cc15"),
        ("Diagnostics", "Three layout and lexical errors now give one diagnostic instead of a cascade: a body at "
                        "the continuation column is only `AX0114`, a stray character only the lexer's error, and "
                        "nesting too deep one `AX0270`. `AX0266` now reads “expected the def body as an indented "
                        "block”.",
                        "7d991874"),
    ]},
    {"date": "2026-10-29", "title": "Ten new diagnostic codes; formatter, ownership, layout and daemon fixes", "items": [
        ("Formatter", "`drx fmt` now keeps the parentheses that change what a call means, as in `(f)(y, x)` or `v "
                      "|> (adder(n = 1))`. Dropping them changed what the program computed. It also keeps the "
                      "parentheses an inline `if`, `match` or lambda needs, where it used to refuse the file.",
                      "0b45af02 a0dc4b05"),
        ("Ownership", "`let inner = frame.inner` over a copy-class struct, tuple or enum now binds a read-only "
                      "borrow, so a write through `inner` is `AX0304`. Borrowing a moved value is `AX0312`, a "
                      "`borrow T` call result passed bare as owned is `AX0321` unless `T` is copy-class, and a "
                      "record update may now read its base's fields.",
                      "5a050e92 b39556ab"),
        ("Types", "The refinement checker now instantiates a predicate by its syntax tree, not its text, closing "
                  "several false proofs. A capability bound is now met only by a conformance from a module the "
                  "caller reaches through `use`, and an alias or default that expands into itself is `AX0427`.",
                  "eff9a527 757af49e 79f109fa"),
        ("Syntax", "A capability operation is now a signature only: a body or `when` arms on one is `AX0292`, as "
                   "capabilities have no default operations. A `def` parameter without a type is now `AX0264`, and "
                   "an unknown or misplaced annotation, such as `@pined` for `@pinned`, is `AX0295`.",
                   "2ac64d5d 63316b5e 4e1f5ac8"),
        ("Syntax", "After a block opened in an inline form (`if c: while k < 3:`), the next line now stays outside "
                   "the `if`. A line at a `when` arm's or a lambda body's continuation column is now `AX0274` or "
                   "`AX0293`, not split off; a `when` arm's body placed at or left of its arm is `AX0294`.",
                   "9352948a 94e813a9 1bb84130 61fddbc9"),
        ("Syntax", "`-> :` now also opens a block body on a `match` or `select` arm, and on a lambda that is the "
                   "whole value of a `let`, assignment or `return`. `g<N + 1>(1)` now parses as a generic call, not "
                   "two comparisons, and a second `where` clause adds its bounds instead of silently replacing the "
                   "first.",
                   "8dbb8836 1bb84130 0ce36fc1 3286bf27"),
        ("Interpreter", "`when A == B ->` arms now parse, and the interpreter and native code test equality and "
                        "const `when` arms instead of treating them as `otherwise`. Property tests now draw `Bool` "
                        "inputs from `Bool`'s own generator; they were getting `Duration` values from `std.time`.",
                        "559ccc1c 89da35b3"),
        ("Agent daemon", "The agent daemon now loads `path` dependencies, so its diagnostics and write verdicts "
                         "match `drx check`; reads reach a dependency's exported definitions, and writes into one "
                         "are refused as `dependency-read-only`. A `put-def` fragment indented with non-ASCII "
                         "whitespace is now refused instead of crashing the daemon.",
                         "be5e53d8 d011c3b6"),
    ]},
    {"date": "2026-10-19", "title": "Descriptive names across the spec and the standard library", "items": [
        ("Standard library", "The standard library's parameter labels are now descriptive: 323 were renamed, such "
                             "as `trim(text =)`, `fold(items =, initial =, combine =)` and `checked_div(dividend =, "
                             "divisor =)`, along with some fields, such as `System.arguments` and "
                             "`Duration.nanoseconds`. Calls that need labels use the new names.",
                             "997e3101"),
        ("Spec", "The spec's code examples, laws, signatures and prose now use descriptive snake_case names instead "
                 "of single letters and cryptic abbreviations. Law variables take role names such as `left`, "
                 "`middle` and `right`; geometric `x`/`y` and `re`/`im` stay.",
                 "997e3101"),
    ]},
    {"date": "2026-10-18", "title": "The language takes the name Draconyx; the command is drx", "items": [
        ("Toolchain", "The language takes the name Draconyx, and the command becomes `drx` (`drx check`, `drx fmt`, "
                      "`drx serve`, `drx explain AXnnnn`). Manifests are `draconyx.toml`, lockfiles "
                      "`draconyx.lock`, and environment variables `DRACONYX_*`. Source files keep `.ax` and "
                      "diagnostics keep their `AXnnnn` codes.",
                      "f8283144"),
    ]},
    {"date": "2026-10-09", "title": "The formatter now checks that it can read back what it writes", "items": [
        ("Formatter", "`drx fmt` re-parses everything it writes and returns it only if it reads back as the same "
                      "tree. If it does not, nothing is written and `drx fmt` exits 1, and `put-def` answers with "
                      "the new error kind `formatter-defect`. The spec now states this rule.",
                      "4ddc271c"),
        ("Formatter", "`drx fmt` keeps more of the parentheses and labels that carry meaning: `for x in (borrow "
                      "xs):` and `(p).x` keep their parentheses, and the labels in `h ! transfer Moved(y = y, x = "
                      "x)` stay, where dropping them swapped the fields. `0 .. .n` is no longer written as the "
                      "unparsable `0...n`.",
                      "4ddc271c"),
    ]},
    {"date": "2026-10-08", "title": "Formatter keeps literals intact; doc comments found by tokens", "items": [
        ("Formatter", "`drx fmt` no longer changes what a string says. An interpolated expression that starts with `{`, "
                      "such as a map literal, is written `{ {\"k\": 1} }` instead of fusing into the escaped brace "
                      "`{{`, and a multi-line string's continuation lines are no longer re-indented.",
                      "0e8edb8d df0b79c7"),
        ("Agent daemon", "A line inside a multi-line string that begins with `//` is no longer taken for a doc "
                         "comment. The compiler, `drx fmt` and the agent daemon find comments from the lexer's "
                         "tokens, so `get-def` serves the whole string and editing the next definition no longer "
                         "cuts into it.",
                         "06823610"),
        ("Diagnostics", "In recovery from a malformed generic list, a bare `<` opens a bracket only after a type "
                        "name or where an argument begins, so `x < 8` no longer swallows the parameters after it. A "
                        "malformed generic parameter default is now one diagnostic, and later definitions are kept.",
                        "6b6943bb"),
    ]},
    {"date": "2026-10-06", "title": "Actor handler hashes, conformance instances in impact reports, parser recovery", "items": [
        ("Toolchain", "An actor handler's content hash now covers its body and the definitions it calls. Before, "
                      "every handler hashed as empty input, so an edit to a handler's body changed no hash.",
                      "15dee8b9"),
        ("Agent daemon", "Impact reports now tell conformances apart by their capability arguments. If `Box` goes "
                         "from `Conv<Int>` to `Conv<Float>`, the report shows one conformance revoked and one "
                         "created; before, it reported nothing. Slices also list each instance under "
                         "`conforms_instances` and `asserts_instances`.",
                         "94bd106c"),
        ("Formatter", "`drx fmt` now prints a cost tier after the whole extent: `Box<4..=32 @ Node>`, and `N + 1 @ "
                      "Node` without parentheses. Before, it wrote the unparsable `Box<(4..=32) @ Node>`, and every "
                      "definition after it was lost on the next parse.",
                      "15d4d6cb"),
        ("Diagnostics", "A malformed generic argument, such as `Box<(4..=N)>`, is now one diagnostic. The parser "
                        "picks up again at the list's closing `>`, so the items and definitions after it are no "
                        "longer lost.",
                        "51560e4b"),
    ]},
    {"date": "2026-10-05", "title": "Ownership checker port to Draconyx complete; positional patterns list every field", "items": [
        ("Self-hosting", "The ownership checker port to Draconyx is complete: it matches the reference ownership "
                         "checker on every move, loan, liveness decision and diagnostic, on all 1,004 test "
                         "packages, interpreted and compiled with `drx build`. It is the fifth compiler stage "
                         "written in Draconyx.",
                         "e3cc5118 96a99e9f 2db8126b cc7fd90c 91839a3d"),
        ("Types", "A positional constructor pattern must list every field, using `_` for any field it ignores. Too "
                  "few sub-patterns, or a bare constructor name whose constructor has a payload, is now `AX1003`; "
                  "before, the missing fields were silently read as `_`. A labelled pattern may still leave fields "
                  "out.",
                  "7a3d916b"),
        ("Types", "A named type now keeps its `;` segments, so `Grid<1;2>` and `Grid<1, 2>` give a definition "
                  "different content hashes; before, the checker flattened them into one. No typing rule reads the "
                  "segments, so the checker still accepts `Grid<1, 2>` where `Grid<1;2>` is expected.",
                  "c6413dcb"),
        ("Interpreter", "A `when T: Conv<Int>` dispatch arm now asks its question with the capability's arguments. "
                        "Before, the first answer for a type and a capability was reused whatever the arguments, so "
                        "call order could pick the wrong arm, in the interpreter and in native code.",
                        "0c31f3b3"),
        ("Toolchain", "Changing the spacing of a refinement predicate or a const argument (`n>0` against `n > 0`, "
                      "`N+1` against `N + 1`) no longer changes a definition's content hash. The checker now spells "
                      "these from the parsed tree, not from the source text.",
                      "6f926b64"),
    ]},
    {"date": "2026-10-04", "title": "Content hashes cover meaning; new AX0278 for const expressions", "items": [
        ("Toolchain", "A definition's content hash now covers a `when` arm by its condition and body, so most "
                      "reformatting of the arm no longer moves it. It also covers what it used to drop: "
                      "`where`-bound capability arguments, explicit type arguments, types written as values, "
                      "brace-literal contents and `comptime` code.",
                      "633e3aea 33369933 69693337"),
        ("Agent daemon", "Writing back the canonical text that `get-def` served no longer shows up in `put-def`'s "
                         "impact report as `signature-changed`. The report now compares canonical spellings and the "
                         "typed signature, so only a real change counts.",
                         "633e3aea"),
        ("Formatter", "`drx fmt` keeps the parentheses in `(secret Int) -> Int`. It used to drop them, so the "
                      "result read as `secret (Int -> Int)`. A `when` arm body with no one-line form is now written "
                      "as a `-> :` block.",
                      "633e3aea"),
        ("Syntax", "In a capability, a dispatch arm names one definition (`when borrow -> name`). An `otherwise`, a "
                   "constraint or any other body there is now refused with `AX0267`; before, such an arm passed the "
                   "check.",
                   "47aa0e05"),
        ("Syntax", "A stray closing bracket after a dispatch arm no longer hangs `drx check` and `drx fmt`. An arm "
                   "body continued on a deeper line no longer ends the definition early, which made the next arm an "
                   "error.",
                   "47aa0e05"),
        ("Diagnostics", "Both sides of a `where` const proposition are now read as const expressions, so `where 2 "
                        "<= N` and `where (N + 1) >= 2` are checked instead of crashing the compiler. An operator a "
                        "const expression does not admit (`%`, bitwise operators, shifts, a call, a literal-zero "
                        "divisor) is the new `AX0278`.",
                        "fe67d31f"),
    ]},
    {"date": "2026-10-03", "title": "Named arguments enforced; the ownership checker port begins", "items": [
        ("Syntax", "Named arguments are now enforced: at a call of two or more arguments to a function, an "
                   "operation, an `extern` or a constructor with named fields, an unlabelled argument is `AX0256` "
                   "unless it is a name equal to the label, bare or module-qualified, as in `feed(animal, amount = "
                   "3)`.",
                   "50c3e09c 9ceaf806"),
        ("Formatter", "`drx fmt` drops a label its argument repeats: `animal = animal` becomes `animal`, and `cx = "
                      "borrow cx` becomes `borrow cx`. The content hash does not move. On the self-hosted packages "
                      "it removed 14,388 labels.",
                      "50c3e09c"),
        ("Types", "In a single-argument call, a name now selects the overload that declares it as a label; `g(b)` "
                  "over `g(b: Int)` and `g(c: Int)` used to be an ambiguity error. A label written at a call "
                  "through a function value is `AX0257`; such calls bind by position.",
                  "9ceaf806"),
        ("Self-hosting", "The ownership checker is now being ported to Draconyx. Its first three milestones, "
                         "covering its inputs, the type model and liveness, agree with the reference ownership "
                         "checker on all 928 test packages; the port is 1,725 lines of code so far.",
                         "9ceaf806 67bfee3e"),
        ("Syntax", "A `when` dispatch arm's body may now be any single statement, such as `-> return show(x)`, or a "
                   "colon-opened block. `drx fmt` now prints a block body as `head -> :` with the block beneath; it "
                   "used to drop the colon, leaving code that no longer parsed.",
                   "67bfee3e"),
    ]},
    {"date": "2026-09-30", "title": "Glob imports, or-patterns, look-only pipelines and filled bracket lists", "items": [
        ("Syntax", "`use m.*` imports a module's surface bare, ranked below locals, declarations and explicit "
                   "imports and above the prelude. Two globs bringing different items of one name are `AX0253` only "
                   "where the name is used; globbing a non-module is `AX0254`. There is no grouped `use m.{a, b}` "
                   "form.",
                   "e0556495"),
        ("Syntax", "Or-patterns `p1 | p2` work wherever a pattern does, defined by expansion, so evaluation order, "
                   "guards, exhaustiveness and redundancy follow. Alternatives must bind the same names (`AX0255`) "
                   "with the same types (`AX0605`). The checkers, the formatter, the interpreter and native code "
                   "support them.",
                   "e0556495"),
        ("Standard library", "Every `Iterator` is now `Iterable`, existentials included, so look-only pipelines "
                             "such as `sensors |> iter_ref |> fold(...)` check and run, and the list stays usable "
                             "afterwards. `position`, `contains` on a `List` and `join` are added.",
                             "e0556495"),
        ("Formatter", "`drx fmt` now fills a bracketed list that does not fit in 80 columns: items run left to "
                      "right and wrap at the alignment column, instead of one item per line. Formatting already "
                      "formatted code changes nothing.",
                      "e0556495"),
        ("Self-hosting", "The Draconyx lexer, parser, resolver and type checker adopted the filled layout and glob "
                         "imports: their code shrank from 51,598 to 37,166 lines, blank lines and comments not "
                         "counted, with every name resolving to the same item before and after.",
                         "e0556495"),
    ]},
    {"date": "2026-09-29", "title": "Type checker fixes: patterns, dispatch, services, variance and content hashes", "items": [
        ("Types", "Literal patterns are compared by value, so `0x10` after `16` is a redundant arm (`AX0602`). "
                  "Exhaustiveness checking has no depth cap: a match on a very wide tuple now reports exactly the "
                  "missing case instead of calling every arm redundant.",
                  "338963f1"),
        ("Types", "A refutable pattern where an irrefutable one is required, in a `let` without `else`, a `for` "
                  "binder, a parameter or a lambda head, is now error `AX0601`. The help suggests `let ... else` at "
                  "a `let` and a `match` elsewhere. It used to be accepted silently.",
                  "338963f1"),
        ("Types", "A `when` arm that can never be selected is now error `AX0604`: one after `otherwise`, or after "
                  "an arm that matches every type it matches and requires nothing it does not already guarantee, "
                  "together with the declared bound. The spec now defines when one arm implies another.",
                  "338963f1"),
        ("Services", "A function value's service requirements now travel with its type. Calling a closure returned "
                     "from a function, or taken from a list or an `Option`, charges its services, as does a call "
                     "through a capability bound, so a missing provider is reported as `AX0501`.",
                     "338963f1"),
        ("Agent daemon", "When two functions share a name and labels but differ in the type of their first "
                         "parameter, each now has its own address, such as `m.ping@Loud`, which the agent daemon "
                         "accepts, so one member's service requirements no longer overwrite the other's.",
                         "338963f1"),
        ("Types", "Variance is computed to a fixpoint with no pass cap, so it no longer depends on declaration "
                  "order, and a parameter nested 26 levels deep, past the old limit of 24, is now seen. A `borrow "
                  "T` field is invariant in `T`; `share` and `observe` fields are covariant.",
                  "338963f1"),
        ("Types", "Definite assignment no longer reports `AX1019` at a read that cannot be reached, such as code "
                  "after a `loop` with no `break`.",
                  "338963f1"),
        ("Toolchain", "The content hash now covers a `let ... else` block, default argument values, const "
                      "constraints and a parameter pattern's constructor. The spec names two hashes, a definition's "
                      "own and its closure over everything it calls, and both type checkers compute both.",
                      "338963f1"),
    ]},
    {"date": "2026-09-27", "title": "The type checker written in Draconyx; partial moves; edits with consequences", "items": [
        ("Self-hosting", "The type checker is now also written in Draconyx. It agrees with the reference type "
                         "checker on all 751 test packages, including all 5,228 definition hashes, and on the "
                         "Draconyx lexer, parser, resolver and its own source.",
                         "dd762e59 267a8415 34c0d926 347ed42a 93faa018"),
        ("Ownership", "Projecting a field out of a temporary is a read; where an owned copy of a non-copy field is "
                      "needed it is `AX0321`, repaired with `clone`. Moving a field out with `transfer x.f` is a "
                      "partial move, refused as the new `AX0313` when the type of `x` declares a destructor.",
                      "655724b1 f82ba5c6"),
        ("Ownership", "`observe` handles are now weak in the interpreter and native code: `upgrade` returns `None` "
                      "once the last `share` handle is gone. That makes the spec's way out of the reference-cycle "
                      "leak work, since an unreachable `share` cycle is not reclaimed in this edition.",
                      "655724b1 f82ba5c6 2e433c7a"),
        ("Diagnostics", "Suggested edits on the JSON channel now carry `also`, further spans applied all or "
                        "nothing, and `consequence`, what the edit makes true. `AX0312` uses both: when the callee "
                        "is in the workspace it offers one edit at the call and the parameter, plus a `clone` "
                        "repair.",
                        "23c23f10 6773b7a2 93faa018"),
        ("Agent daemon", "`drx outline` and the agent daemon's outline now print an `evidence` line: the `trust` "
                         "blocks a definition contains, the foreign libraries it calls directly with their modes, "
                         "or `unimplemented` for a `todo()` body. The line is omitted when empty.",
                         "23c23f10 6773b7a2"),
        ("Formatter", "`drx fmt` now also drops a redundant `transfer` before an operator result, as it already did "
                      "before call results and literals: `f(transfer (a + b))` becomes `f(a + b)`.",
                      "23c23f10 6773b7a2"),
        ("Standard library", "The spec's `dropout` now takes a `Key`, as `dropout(key, x, rate)`, so its mask is "
                             "drawn from an explicit key like every other random draw.",
                             "655724b1 f82ba5c6"),
    ]},
    {"date": "2026-09-23", "title": "Destructors run, let ... else arrives, drx explain covers every code", "items": [
        ("Spec", "After an outside review, the spec names the five layers of a definition: address, contract, "
                 "reach, evidence and body. It also specifies, though none is built yet, `drx audit tcb`, which "
                 "lists everything a build's guarantees rest on, and the agent daemon queries `what-rests-on` and "
                 "`same-computation`.",
                 "ce3f6360 ac57263f c61682b3"),
        ("Toolchain", "`drx explain AXnnnn` is new and answers for every code the toolchain can emit, 121 of them, "
                      "and a test keeps it complete. `drx run` and built binaries exit 0 for `Ok`, 1 for `Err`, 2 "
                      "for a trap and 3 for a failure to start, front-end errors included.",
                      "2e433c7a ac57263f 36721b9e c61682b3"),
        ("Native code", "A native binary now carries a serialised program image and no source, so it starts without "
                        "running the front end. Calls through function values and lambda bodies are compiled, and "
                        "compiled code enforces the interpreter's step limit.",
                        "36721b9e ac57263f c61682b3"),
        ("Ownership", "Destructors now run, in the interpreter and in native code: at the end of the owning frame "
                      "in reverse declaration order, on reassignment, and for a container's elements in index "
                      "order. A temporary whose field is projected out is dropped, destructor included, at the end "
                      "of its full expression.",
                      "ac57263f 2e433c7a c61682b3"),
        ("Syntax", "`let Some(text) = setting else:` binds a refutable pattern; the `else` block must diverge and "
                   "sees none of the pattern's names. The parser, the checkers, the formatter, the interpreter and "
                   "native code support it. A match arm that fails part-way now binds nothing.",
                   "2e433c7a ac57263f c61682b3"),
        ("Safety", "`secret` now has the same barrier as `tainted`: a `secret` value in an unmarked position, such "
                   "as an argument, field, return or collection element, is compile error `AX1023`. The repairs are "
                   "marking the position `secret` or `declassify` with a stated rationale.",
                   "36721b9e c61682b3"),
        ("Types", "A conformance not decided within the fixed depth of 12 steps is error `AX0425`, never an "
                  "acceptance; an `asserts` clause can no longer supply the conformance it presupposes (`AX0423`). "
                  "A nested named-tuple projection like `t.b.c`, which used to trap at run time, now works.",
                  "36721b9e ac57263f c61682b3"),
        ("Standard library", "New: `push_into` for appending to a map of lists, `int_of_text` for integers in radix "
                             "2 to 36, checked subtraction on `Byte`, and ordering on tuples of ordered values. An "
                             "inclusive range ending at the largest `Int` now traps on overflow instead of silently "
                             "skipping its last element.",
                             "36721b9e ac57263f c61682b3"),
    ]},
    {"date": "2026-09-20", "title": "Native executables with drx build; the resolver written in Draconyx", "items": [
        ("Native code", "`drx build` now produces a linked native executable. Across 82 test programs, including "
                        "the Draconyx lexer, parser and resolver, it matches the interpreter byte for byte on "
                        "output and exit code. Constructs it does not compile yet are named at build time, `AX1101` "
                        "to `AX1104`.",
                        "6063bf3c"),
        ("Self-hosting", "The resolver is now also written in Draconyx: 14,492 lines in nineteen modules, with no "
                         "`trust` blocks. It agrees with the reference resolver on all 608 test packages, and "
                         "resolves the Draconyx parser and its own source exactly as the reference does.",
                         "d026f10e"),
        ("Standard library", "New `OrdMap` and `OrdSet` keep their keys in order. `sort` is now guaranteed stable, "
                             "and the new `sort_by` and `sort_by_key` are stable too; checked laws state the "
                             "stability of both and their agreement with `sort`.",
                             "6063bf3c"),
        ("Standard library", "The prelude gains ASCII character predicates, such as `is_digit` and `is_alpha`, for "
                             "both `Char` and `Byte`. `FileSystem.list` now returns each entry's name and kind, and "
                             "`FileSystem` gains `exists` and `canonicalize`, which returns a path relative to its "
                             "authority's root and refuses one outside it.",
                             "6063bf3c"),
        ("Toolchain", "A package may not declare a top-level module named `std` (`AX0252`). A dependency can now "
                      "import only its own modules, `std` and the packages its own manifest declares, never its "
                      "dependencies' dependencies; any other root is `AX0231`.",
                      "6063bf3c"),
        ("Types", "A tensor type without axes, such as `Tensor<F32>`, now unifies with every axis-named tensor of "
                  "its dtype, so the standard library's tensor functions accept shaped tensors but do not yet catch "
                  "shape errors. Two shaped tensors unify only when axis names, order and sizes agree.",
                  "6063bf3c"),
        ("Laws", "The spec now states that laws, like witness examples, are hermetic: they are handed no `System`, "
                 "so a law cannot read a file, open a socket or consult a clock, and its verdict cannot depend on "
                 "the world.",
                 "6063bf3c"),
        ("Ownership", "The spec now says a parameter's ownership mode, the unmarked read-only borrow included, is "
                      "part of the published signature, and that shared mutable state such as an interner is "
                      "threaded as a `borrow` parameter rather than kept in a field.",
                      "6063bf3c"),
    ]},
    {"date": "2026-09-16", "title": "Taint barrier enforced, faster checking, module cycles allowed, path dependencies", "items": [
        ("Safety", "The type checker now enforces the taint barrier: a `tainted T` where an unmarked `T` is "
                   "expected (argument, field, return, annotated `let`, `provide`, collection element) is `AX1022`, "
                   "and the error names both repairs. `Network.read` now returns `tainted Bytes`.",
                   "90fc928b"),
        ("Laws", "A law's free variables must have types the checker can infer, or the law is `AX0712` at check "
                 "time instead of failing mid-test. Variables can be annotated: `law name(a: Int) checked:`.",
                 "90fc928b"),
        ("Toolchain", "Modules in one package may `use` each other in a cycle; a cycle across packages is `AX0211`. "
                      "A path dependency is a separate package with its own manifest and namespace, imported as "
                      "`use dep.module.item`.",
                      "90fc928b"),
        ("Ownership", "The spec now states that a temporary needs no verb in a consuming position: "
                      "`f(make_engine())`; a written `transfer` stays legal and `drx fmt` removes it. Inside "
                      "`<...>`, `borrow T`, `share T` and `observe T` are types that survive instantiation; "
                      "`transfer` there is `AX0260`.",
                      "90fc928b"),
        ("Ownership", "A `match` binding now borrows read-only unless its arm writes through it, so reading the "
                      "matched value's siblings inside the arm no longer raises a false conflict.",
                      "90fc928b"),
        ("Syntax", "A `let` without an initialiser must be exactly `let x: T`: leaving out the type, or "
                   "destructuring, is refused at the declaration, and reads are checked by definite assignment. The "
                   "spec now states there is no `Enum.Variant` form: clashing constructor families go in separate "
                   "modules.",
                   "90fc928b"),
        ("Syntax", "Seven short malformed inputs that sent the parser into an endless loop now end with a "
                   "diagnostic, and the spec requires the parser to always terminate. The nesting limit of 96 is "
                   "normative (`AX0270`), and `(x,)` is now `AX0273`.",
                   "90fc928b"),
        ("Toolchain", "`drx check` on the self-hosted parser package fell from more than nine minutes to under "
                      "three seconds. Whether a type is a view is now computed once per program instead of "
                      "re-derived at every call site; the language is unchanged.",
                      "90fc928b"),
    ]},
    {"date": "2026-09-07", "title": "Char literals, views, integer overflow, named tuples; the parser in Draconyx", "items": [
        ("Ownership", "A `for` operand is spelled like an argument: unmarked borrows each element, `transfer` "
                      "consumes. A `borrow` argument no longer blocks later arguments from reading the same value. "
                      "Newly refused: moving a value a `provide` still serves, and binding or returning a view of a "
                      "temporary (`AX0310`).",
                      "fccf672f 1df1922b"),
        ("Syntax", "`'x'` is a `Char` literal; `''` is `AX0110`, and `'\\''` is the apostrophe. New lexical errors: "
                   "a stray carriage return (`AX0111`), a letter glued to a number such as `1u8` (`AX0112`), a "
                   "bracket still open at end of file (`AX0113`), a block at a continuation column (`AX0114`).",
                   "fccf672f 1df1922b"),
        ("Types", "The spec now pins down `Int` arithmetic, which the interpreter already followed: `+`, `-` and "
                  "`*` panic on overflow, with `wrapping_*` and `checked_*` alternatives; `/` and `%` truncate "
                  "toward zero; `a == (a / b) * b + a % b` is a checked law.",
                  "1df1922b"),
        ("Types", "Named tuples work end to end: `(mean = m, sd = s)` literals, by-name patterns in any order, and "
                  "`.mean` access; mixing named and positional components is `AX0273`. Tuples of `Arbitrary` types "
                  "are `Arbitrary`, so a law can range over pairs.",
                  "1df1922b fccf672f"),
        ("Standard library", "The library gains read-only borrowed views over a new `Sequence` capability: "
                             "`View<S>`, `BytesView` and `Str`. Also new: `sum`, byte and character conversions, "
                             "`push_byte` and `Console.write`. A qualified `std` name the library does not declare "
                             "is now an error at check time.",
                             "fccf672f 1df1922b"),
        ("Interpreter", "`drx run` passes the arguments after `--` to `main` as `System.args` and reaches real "
                        "files through `FileSystem`, which `drx test` and `drx verify` refuse. Console input and "
                        "arguments are now typed `tainted String`, not yet enforced by the checker. A tail call "
                        "across a `provide` runs in constant stack.",
                        "fccf672f 1df1922b"),
        ("Formatter", "The canonical form now has a normative width of 80 columns. An `and`/`or` chain that does "
                      "not fit breaks before every operator, and over-long `if`, `while`, `match` and `for` heads "
                      "now wrap as well.",
                      "fccf672f"),
        ("Self-hosting", "The parser is now also written in Draconyx: 9,765 lines, using the Draconyx lexer as a "
                         "dependency. It builds the same tree as the reference parser, node for node, on all 1,018 "
                         "test inputs and on its own source.",
                         "1df1922b"),
    ]},
    {"date": "2026-09-06", "title": "Spec split into 31 sections; the first compiler; the lexer in Draconyx", "items": [
        ("Spec", "The specification is split into 31 sections and grows from 302 to 432 pages. New: GPU kernels, "
                 "with `std.kernel` and a FlashAttention example; `std.ai`, where model access is a permission "
                 "derived from `Network`; pass-rate laws; witness `example` clauses; and editions, which freeze "
                 "grammar, keywords and diagnostic codes together.",
                 "5b3c9fa6 045f2aa3"),
        ("Safety", "The spec now specifies `tainted`: model completions, console input and network reads are born "
                   "tainted at their library signatures, a tainted value may not fill a prompt's instruction slot, "
                   "and `endorse` with a written rationale is the only way out.",
                   "5b3c9fa6"),
        ("Ownership", "Function types spell ownership as a `def` does: `(T) -> U` borrows read-only, `(transfer T) "
                      "-> U` consumes and `(borrow T) -> U` borrows exclusively. The spec also says operators "
                      "consume heap-backed operands, as their capability operations do, so `clone a + b` keeps `a`.",
                      "5b3c9fa6"),
        ("Toolchain", "The first compiler lands, written in Rust: lexer, parser, resolver, type and ownership "
                      "checkers, interpreter, canonical formatter, and a standard library generated from the spec. "
                      "Diagnostics carry `AX` codes and spans, as text or JSON. Its commands include `check`, "
                      "`fmt`, `outline`, `get-def`, `test`, `verify` and `run`.",
                      "5b3c9fa6 045f2aa3"),
        ("Services", "The type checker works out which services each function reaches through its callees: one that "
                     "no enclosing `provide` supplies is `AX0501`, naming the call chain, and `drx outline` prints "
                     "each definition's uses and needs. A missing `match` case is `AX0601`; a redundant arm, "
                     "`AX0602`.",
                     "5b3c9fa6"),
        ("Agent daemon", "`drx serve` starts the agent daemon: JSON-RPC 2.0, one request per line, with 20 methods, "
                         "among them `outline`, `get-def`, `slice`, `search`, `put-def`, `fork`, `what-breaks-if`, "
                         "`delta-card` and `resume-card`. `drx rpc` makes a single call.",
                         "5b3c9fa6"),
        ("Testing", "`drx test` runs every obligation a package owes: checked laws as property tests from a fixed "
                    "seed, with failures shrunk and replayed first next time, conditional and statistical laws, "
                    "witness examples and `_test` modules. A `todo()` body gets `UNIMPLEMENTED`, not a failure.",
                    "5b3c9fa6"),
        ("Self-hosting", "Self-hosting begins: the lexer is rewritten in Draconyx, 2,148 lines with no `trust` "
                         "blocks, running on the interpreter. It produces the same tokens as the reference lexer in "
                         "Rust, byte for byte, on all 678 test inputs, its own source included.",
                         "045f2aa3"),
    ]},
    {"date": "2026-07-21", "title": "The Iteration Budget section; spec examples brought in line with the grammar", "items": [
        ("Spec", "The spec gains a section, The Iteration Budget, that charges each check to one of three loops: "
                 "edit (type, ownership and safety checks), test (laws) or ship (SMT proofs, optimisation). An "
                 "answer not yet recomputed is reported as pending, never served stale.",
                 "ef8cfc4c"),
        ("Spec", "The spec's illustrative fragments now obey its own grammar: match arms and tooling-directive "
                 "strings were respelled, and `syntax-parameterize` gained the production its comment promised, "
                 "making 102 contextual keywords.",
                 "39ead6e6 7ceedef3 64562635"),
        ("Ownership", "The spec's mirror rule now covers an assignment's right-hand side as well as a `let`'s: a "
                      "bare place there binds a read-only borrow, so handing an owned value on is spelled "
                      "`transfer`.",
                      "64562635"),
    ]},
    {"date": "2026-07-20", "title": "First commit: a 280-page specification; field defaults and keyword classes", "items": [
        ("Spec", "First commit: a 280-page specification, a draft chapter on the agent interface, and two example "
                 "packages: an online shop and the event-sourcing language extension it is written in.",
                 "9af22e96"),
        ("Ownership", "Ownership is spelled with the same verb at the call and in the signature: `transfer`, "
                      "`borrow`, `share` or `observe`. An unmarked parameter is a read-only borrow; returns, fields "
                      "and locals are owned.",
                      "9af22e96"),
        ("Syntax", "Modules are the only namespace: there are no methods, and the dot never calls anything. There "
                   "is no `pub`: functions are visible across their package, `export` lines declare what other "
                   "packages may call, and functions overload by name plus label set.",
                   "9af22e96"),
        ("Types", "The spec now gives struct fields defaults, evaluated afresh at each construction that omits "
                  "them, so `seen: List<Int> = empty()` gives every value its own list. A default may not read a "
                  "sibling field; adding a defaulted field is a minor version bump.",
                  "76885b0d"),
        ("Safety", "The spec now lets a module's `_test` companion construct its `strict` types, in test builds "
                   "only. Deserialising, `Arbitrary` and other generated construction of a `strict` struct must be "
                   "written in its module, through its validating constructor. A permission holding another "
                   "permission is a compile error.",
                   "76885b0d"),
        ("Types", "Purity is inferred, not declared: a refinement predicate may call only functions the compiler "
                  "infers pure, by the same judgement `comptime` bodies use, and `trust pure` vouches for the "
                  "deterministic intrinsics at the bottom of the library.",
                  "76885b0d"),
        ("Syntax", "Every keyword is now classified: 32 reserved words that can never be identifiers, and 101 "
                   "contextual keywords that are keywords only where the grammar quotes them. A new appendix lists "
                   "each keyword with a one-line account of what it does.",
                   "60ec9bff 2a3e9111"),
        ("Laws", "Laws are implicitly quantified over their free variables, with no quantifier syntax, and a law "
                 "may now stand alone at module level as well as inside a capability or `extend` block.",
                 "29a4f464"),
    ]},
]
