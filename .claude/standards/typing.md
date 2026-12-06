# Typing and mypy strict - official standards

> Entries taken from the official `typing` documentation (docs.python.org) and the mypy documentation. Cited by plan sub-tasks (`@references/rules/plan.md` § 4) as `standards/typing.md` § `<ID>`; read the cited entry only, never the whole file. The rules win: when an entry says `Rule:`, apply the rule section, the entry only gives its official origin. Version and check date: `standards/INDEX.md`.

### TYP-01 - `Any` turns checking off

`Any` is assignable to and from every type, and no type checking is performed when an `Any` value is assigned to a more precise type: treat it as a local opt-out of checking.

- Source: https://docs.python.org/3/library/typing.html#the-any-type
- [vérif 2026-12-06]
- Rule: `@references/rules/verification.md` § B (item 4)

### TYP-02 - Annotate every function

A function without parameter or return annotations implicitly uses `Any`: annotate every parameter and return type.

- Source: https://docs.python.org/3/library/typing.html#the-any-type
- [vérif 2026-12-06]

### TYP-03 - `object` before `Any`

Use `object` to say that a value can be of any type in a type-safe way; switch to `Any` only if the type checker complains.

- Source: https://mypy.readthedocs.io/en/stable/dynamic_typing.html#any-vs-object
- [vérif 2026-12-06]

### TYP-04 - Parametrize generics

A generic type written without its parameters (such as a bare `dict` or `list`) has them treated as `Any`: write `dict[str, int]`, `list[Client]`.

- Source: https://mypy.readthedocs.io/en/stable/dynamic_typing.html#operations-on-any-values
- [vérif 2026-12-06]

### TYP-05 - `Protocol` for structural typing

Subclass `typing.Protocol` to describe an interface by its methods (structural subtyping) instead of a common base class.

- Source: https://docs.python.org/3/library/typing.html#nominal-vs-structural-subtyping
- [vérif 2026-12-06]

### TYP-06 - Import-only types under `TYPE_CHECKING`

`TYPE_CHECKING` is assumed true by static type checkers only; imports needed for annotations alone go inside an `if TYPE_CHECKING:` block.

- Source: https://docs.python.org/3/library/typing.html#typing.TYPE_CHECKING
- [vérif 2026-12-06]

### TYP-07 - What mypy `--strict` enables

`--strict` turns on, among others, `--disallow-any-generics`, `--disallow-untyped-defs`, `--disallow-incomplete-defs`, `--check-untyped-defs`, `--disallow-untyped-calls`, `--warn-redundant-casts`, `--warn-unused-ignores`, `--warn-return-any`, `--no-implicit-reexport` and `--strict-equality`. It does not enable `--warn-unreachable`, and the list may change between mypy releases.

- Source: https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-strict
- [vérif 2026-12-06]
- Rule: `@references/rules/config.md` § pyproject.toml

### TYP-08 - Keep optional checking on

`--no-strict-optional` effectively disables the checking of optional types and `None` values: never use it; write `X | None` and handle `None` explicitly.

- Source: https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-no-strict-optional
- [vérif 2026-12-06]
