"""Print the public outline of Python modules, without function bodies.

Role: give the executor agent the API of code already delivered (classes, signals, signatures,
  constants) so it reads a whole file only when the task modifies it.
Inputs: <file.py> [<file.py> ...]
Outputs: stdout = per file: "## <path>", the first line of the module docstring, then the module
  constants in capitals, the public functions and the public classes with their bases, decorators,
  class attributes (Qt Signal, annotated fields) and methods, each with its line ("[L<n>]") and the
  first line of its docstring. Names starting with a single underscore are left out.
Exit codes: 0 every file parsed, 1 a file has a syntax error (reported, the others are printed),
  4 invalid argument.
Command replaced: whole-file reads of existing modules by the python-executor agent.
Example: python .claude/scripts/outline.py views/base.py controllers/palette_controller.py
"""

import ast
import sys
from pathlib import Path


def is_public(name: str) -> bool:
    """Return True for public names and dunder methods."""
    return not name.startswith("_") or (name.startswith("__") and name.endswith("__"))


def doc_line(node: ast.AST) -> str:
    """Return the first line of the docstring of node, as a trailing comment."""
    if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
        doc = ast.get_docstring(node)
        if doc:
            return f"  # {doc.strip().splitlines()[0]}"
    return ""


def signature(node: ast.FunctionDef | ast.AsyncFunctionDef, indent: str) -> list[str]:
    """Return the decorator lines and the signature line of a function."""
    out = [f"{indent}@{ast.unparse(d)}" for d in node.decorator_list]
    prefix = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
    returns = f" -> {ast.unparse(node.returns)}" if node.returns else ""
    out.append(f"{indent}{prefix} {node.name}({ast.unparse(node.args)}){returns}  [L{node.lineno}]{doc_line(node)}")
    return out


def class_outline(node: ast.ClassDef) -> list[str]:
    """Return the outline of a class: header, class attributes and public methods."""
    out = [f"@{ast.unparse(d)}" for d in node.decorator_list]
    bases = ", ".join(ast.unparse(b) for b in [*node.bases, *node.keywords])
    out.append(f"class {node.name}({bases}):  [L{node.lineno}]{doc_line(node)}")
    for item in node.body:
        if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name) and is_public(item.target.id):
            value = f" = {ast.unparse(item.value)}" if item.value else ""
            out.append(f"    {item.target.id}: {ast.unparse(item.annotation)}{value}  [L{item.lineno}]")
        elif isinstance(item, ast.Assign) and isinstance(item.value, ast.Call):
            if ast.unparse(item.value.func).endswith("Signal"):
                names = ", ".join(ast.unparse(t) for t in item.targets)
                out.append(f"    {names} = {ast.unparse(item.value)}  [L{item.lineno}]")
        elif isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and is_public(item.name):
            out.extend(signature(item, "    "))
    return out


def module_outline(path: Path) -> list[str]:
    """Return the outline of one module."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    out = [f"## {path}"]
    if doc := doc_line(tree):
        out.append(doc.strip())
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            names = [t.id for t in targets if isinstance(t, ast.Name)]
            if names and all(n.isupper() and is_public(n) for n in names):
                out.append(f"{', '.join(names)} = ...  [L{node.lineno}]")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and is_public(node.name):
            out.extend(signature(node, ""))
        elif isinstance(node, ast.ClassDef) and is_public(node.name):
            out.extend(class_outline(node))
    return out


def main(argv: list[str]) -> int:
    """Print the outline of each file given on the command line."""
    sys.stdout.reconfigure(encoding="utf-8")
    paths = [Path(a) for a in argv]
    if not paths or any(not p.is_file() for p in paths):
        print("Usage: outline.py <file.py> [<file.py> ...]", file=sys.stderr)
        return 4
    failed = 0
    for path in paths:
        try:
            print("\n".join(module_outline(path)), end="\n\n")
        except SyntaxError as exc:
            failed += 1
            print(f"## {path}\nsyntax error: line {exc.lineno}: {exc.msg}\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
