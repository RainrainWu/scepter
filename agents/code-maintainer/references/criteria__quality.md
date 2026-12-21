# Quality violations

What to look for in a change beyond consistency, security and function: practice, verification,
interface and utility. Use these tables as criteria__violations.md says, and read both together.

Table of contents: Practice, Verification, Interface, Utility.

## Practice

| Description | Where to look | Severity | Exceptions |
|---|---|---|---|
| A departure from the language's best practices | The language's idioms and the repository's linter configuration; query counts, unbounded loops or loads, and missing pagination on hot paths | Must-fix when it causes a correctness or resource bug; should-fix otherwise | A deliberate departure the code explains |
| A structure unfit for the development that follows | Extensions reasonably foreseeable from the domain, even with no ticket or TODO naming them; how siblings allow extension; modules, classes and functions doing more than one thing or mixing levels of abstraction | Should-fix, only when the finding names a concrete extension and what leaving no room costs later, such as a public interface change or a data migration; otherwise do not report it |  |
| A misleading name, or a trick that works by accident | Names against what the code does, in the domain's words and without abbreviations; the same concept named differently across the code; shortcuts that rely on side effects | Must-fix when the name hides a side effect or the wrong unit; should-fix otherwise |  |
| A value or object not defined with the most fitting and strict type available | Free-form strings, numbers and dictionaries standing for a closed set, a unit, an identifier or a record; boolean flags, callables passed around and loose option dictionaries; a constraint checked at each call site instead of in the model, or a variant without its own type and required fields | Must-fix when the loose type lets an invalid value reach storage or another service; should-fix otherwise |  |
| A missing or wrong type annotation | Signatures and public interfaces in the diff, and untyped functions the change edits; a wholly untyped file is a separate ticket | Must-fix when wrong; should-fix when missing, in the functions the change edits included |  |

## Verification

| Description | Where to look | Severity | Exceptions |
|---|---|---|---|
| A piece of logic or a branch without a test | New branches against the tests in the diff | Must-fix for new behavior and fixes; should-fix for trivial paths | Code with no logic: wiring and declarations |
| A similar test resource built again instead of reused | Fixtures, factories and helpers in the test tree | Should-fix: make the shared resource flexible enough to customize, instead of building another |  |
| A redundant test with little return, such as a true-negative path | What each test can catch that no other test does | Should-fix: remove it | A negative path that guards a past bug |

## Interface

| Description | Where to look | Severity | Exceptions |
|---|---|---|---|
| Data not validated at the outermost boundary, as strictly as possible | Entry points: handlers, consumers, readers of files and of external responses; injection into queries, shell, templates and prompts; allowlists rather than denylists | Must-fix when unvalidated data reaches storage or another service; should-fix otherwise | Data from an internal source the repository already validates |
| Interaction with an external system not routed through its single entry module | Existing clients for that system; a timeout on every external call, because a missing one hangs silently | Must-fix when retries, timeouts, authentication or metrics are skipped; should-fix otherwise |  |
| A wrong function call or argument, or a call to something about to be deprecated | The callee's source at the version the repository pins, never memory, and signatures or payload shapes that exist nowhere in it; deprecation notices | Must-fix when wrong; should-fix when about to be deprecated | A deprecated call with no replacement yet |
| An internal or third-party model exposed across an external interface without wrapping | Responses, messages and public signatures that return storage models or a vendor's types directly | Must-fix when it exposes stored fields that should stay internal, or ties a public contract to a storage or vendor schema; should-fix otherwise |  |

## Utility

| Description | Where to look | Severity | Exceptions |
|---|---|---|---|
| A hot spot on a functional path without an appropriate log | Entry points, external calls, state changes and error paths; structured events with named fields rather than values interpolated into the message | Must-fix when a failure there would go unseen; should-fix otherwise | A path already covered by tracing or metrics |
| A useful metric not tracked, or computed wrongly | The metrics siblings emit, and the alerts and dashboards that read them | Must-fix when wrong; should-fix when missing |  |
| A deployment flow wired incorrectly, or counterintuitive and easy to get wrong | Deployment and workflow definitions, and their counterparts in other environments; data migrations: reversible or safely forward-only, ordered with the code that needs them, tested on realistic data, and safe to run twice | Must-fix when it would deploy wrongly; should-fix when it is only easy to get wrong |  |
