# sqlite3 and subprocess (standard library) - official standards

> Entries taken from the official Python documentation of `sqlite3` and `subprocess`. Cited by plan sub-tasks (`@references/rules/plan.md` § 4) as `standards/stdlib-sqlite-subprocess.md` § `<ID>`; read the cited entry only, never the whole file. The rules win: when an entry says `Rule:`, apply the rule section, the entry only gives its official origin. Version and check date: `standards/INDEX.md`.

### STD-01 - Placeholders, never string formatting

Always bind Python values into SQL with placeholders, never with string formatting, to avoid SQL injection.

- Source: https://docs.python.org/3/library/sqlite3.html#tutorial
- [vérif 2026-12-06]
- Rule: `@references/rules/security.md` § 2 (SQL, always parameterized)

### STD-02 - Commit before closing

When `autocommit` is false, `close()` implicitly rolls back any pending transaction: commit before closing so changes are not lost.

- Source: https://docs.python.org/3/library/sqlite3.html#sqlite3.Connection.close
- [vérif 2026-12-06]
- Rule: `@references/rules/db.md` § Architecture (SQLite / PostgreSQL)

### STD-03 - Always close the connection

A `ResourceWarning` is emitted when a `Connection` is deleted without `close()` having been called (since Python 3.13): close every connection explicitly.

- Source: https://docs.python.org/3/library/sqlite3.html#sqlite3.Connection
- [vérif 2026-12-06]
- Rule: `@references/rules/db.md` § Architecture (SQLite / PostgreSQL)

### STD-04 - Arguments as a sequence

Pass `args` as a sequence rather than a string: the module then handles the quoting and escaping of each argument.

- Source: https://docs.python.org/3/library/subprocess.html#frequently-used-arguments
- [vérif 2026-12-06]
- Rule: `@references/rules/security.md` § 5. Process / code execution

### STD-05 - `shell=True` needs the security section

Read the Security Considerations of `subprocess` before any use of `shell=True`; with a shell, quoting every whitespace and metacharacter becomes the application's job.

- Source: https://docs.python.org/3/library/subprocess.html#frequently-used-arguments
- [vérif 2026-12-06]
- Rule: `@references/rules/security.md` § 5. Process / code execution

### STD-06 - `run()` kills the child on timeout

When the `timeout` of `subprocess.run()` expires, the child process is killed and waited for, then `TimeoutExpired` is raised.

- Source: https://docs.python.org/3/library/subprocess.html#subprocess.run
- [vérif 2026-12-06]
- Rule: `@references/rules/sf-cli.md` § Runner (`models/sf_cli.py`)

### STD-07 - Resolve unqualified names with `shutil.which`

To find an unqualified program name on `PATH`, use `shutil.which()`.

- Source: https://docs.python.org/3/library/subprocess.html#popen-constructor
- [vérif 2026-12-06]
- Rule: `@references/rules/sf-cli.md` § Principle

### STD-08 - Batch files need no shell

"You do not need shell=True to run a batch file or console-based executable." Windows still runs a batch file through `cmd.exe`, which reads metacharacters in its arguments: escape them.

- Source: https://docs.python.org/3/library/subprocess.html#popen-constructor
- [vérif 2026-12-06]
- Rule: `@references/rules/sf-cli.md` § Principle (Windows `.cmd` shim)
