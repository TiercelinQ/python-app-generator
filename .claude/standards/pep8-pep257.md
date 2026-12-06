# PEP 8 and PEP 257 - official standards

> Entries taken from PEP 8 (style guide) and PEP 257 (docstring conventions). Cited by plan sub-tasks (`@references/rules/plan.md` § 4) as `standards/pep8-pep257.md` § `<ID>`; read the cited entry only, never the whole file. The rules win: PEP 8 itself says a project-specific guide takes precedence for that project. When an entry says `Rule:`, apply the rule section. Version and check date: `standards/INDEX.md`.

### PEP-01 - Four spaces per indentation level

Use 4 spaces per indentation level; Python disallows mixing tabs and spaces.

- Source: https://peps.python.org/pep-0008/#indentation
- [vérif 2026-12-06]

### PEP-02 - One import per line, at the top of the file

Put imports on separate lines, at the top of the file, after the module docstring.

- Source: https://peps.python.org/pep-0008/#imports
- [vérif 2026-12-06]

### PEP-03 - Grouped imports

Group imports in this order, with a blank line between groups: standard library, third-party, local application.

- Source: https://peps.python.org/pep-0008/#imports
- [vérif 2026-12-06]
- Rule: `@references/rules/config.md` § pyproject.toml (ruff `I` rules)

### PEP-04 - Absolute imports, no wildcard

Absolute imports are recommended; avoid wildcard imports (`from <module> import *`).

- Source: https://peps.python.org/pep-0008/#imports
- [vérif 2026-12-06]

### PEP-05 - Module names

Modules have short, all-lowercase names.

- Source: https://peps.python.org/pep-0008/#package-and-module-names
- [vérif 2026-12-06]
- Rule: `@references/rules/mvc.md` § Mandatory structure

### PEP-06 - Class names

Class names use the CapWords convention.

- Source: https://peps.python.org/pep-0008/#class-names
- [vérif 2026-12-06]

### PEP-07 - Function and variable names

Function and variable names are lowercase, with words separated by underscores.

- Source: https://peps.python.org/pep-0008/#function-and-variable-names
- [vérif 2026-12-06]

### PEP-08 - Constants

Constants are written in capital letters with underscores separating words.

- Source: https://peps.python.org/pep-0008/#constants
- [vérif 2026-12-06]
- Rule: `@references/rules/config.md` § config.py

### PEP-09 - Leading underscore for non-public names

Use one leading underscore only for non-public methods and instance variables; internal names of a module are prefixed with a single underscore too.

- Source: https://peps.python.org/pep-0008/#method-names-and-instance-variables
- [vérif 2026-12-06]

### PEP-10 - Docstrings for every public element

Write docstrings for all public modules, functions, classes and methods.

- Source: https://peps.python.org/pep-0008/#documentation-strings
- [vérif 2026-12-06]

### PEP-11 - Docstring shape

Always use triple double quotes around docstrings. A multi-line docstring starts with a summary line, followed by a blank line, then the details; a one-line docstring is not a signature restating the parameters.

- Source: https://peps.python.org/pep-0257/#multi-line-docstrings
- [vérif 2026-12-06]
