# Official standards - Python/PySide6 (INDEX)

> Catalog of official standards for the generated app, each entry taken from the official documentation of its technology. Cited by plan sub-tasks next to the rules (`@references/rules/plan.md` § 4) and read **by entry, never whole**: read this file first, then only the entry a plan cites.
> The rules win. The rules are the generator's decisions; an entry gives the official origin of a practice. When an entry says `Rule:`, apply that rule section. A recommendation that contradicts a rule is not in this catalog.
> Checked on 2026-12-06 against: PEP 8 and PEP 257 (peps.python.org) · Python docs 3.15.2 (typing, sqlite3, subprocess; stack Python 3.12+) · mypy docs 2.4.1 · Qt 6.12 docs (threads pages; the PySide6 page for this topic was not available). Version and freshness live here only; re-check after 3 months (`[vérif]` convention).

## Entry format

Each entry is a `### <ID> - <title>` heading, the standard in 1 to 3 sentences, then:

- `Source:` the official page (with its section anchor when there is one);
- `[vérif AAAA-MM-JJ]` the date the entry was checked on that page;
- `Rule:` (optional) the rule section that already covers it and wins.

IDs are stable and never reused. A plan cites an entry as `standards/<file>.md` § `<ID>`.

## Topic → file map

| You need… | File | IDs | Source |
|---|---|---|---|
| Code layout, imports, naming, docstrings | `pep8-pep257.md` | `PEP-01` to `PEP-11` | peps.python.org (PEP 8, PEP 257) |
| `Any` and `object`, annotations, generics, `Protocol`, `TYPE_CHECKING`, mypy strict | `typing.md` | `TYP-01` to `TYP-08` | docs.python.org (typing), mypy.readthedocs.io |
| Widgets and threads, worker threads, thread affinity, connection types | `pyside6-threads-signals.md` | `QT-01` to `QT-10` | doc.qt.io (Qt 6 threads and QObjects, reentrancy) |
| SQL placeholders, closing connections, subprocess arguments, timeouts, `shutil.which`, batch files | `stdlib-sqlite-subprocess.md` | `STD-01` to `STD-08` | docs.python.org (sqlite3, subprocess) |
