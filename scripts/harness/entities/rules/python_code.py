"""Rules for the Python under scripts/: no underscore-prefixed functions, and docstrings of one line."""

import ast
from collections.abc import Iterator

from harness.entities.findings import Finding, error
from harness.entities.model import RepositorySnapshot


def check_python_code(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for file in snapshot.tracked_text_files:
        if not (file.path.startswith("scripts/") and file.path.endswith(".py")):
            continue
        try:
            tree = ast.parse(file.text)
        except SyntaxError as failure:
            yield error(file.path, failure.lineno or 1, "not valid Python")
            continue
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if node.name.startswith("_") and not node.name.endswith("__"):
                    yield error(file.path, node.lineno, f"{node.name} starts with an underscore; name it without one")
            elif not isinstance(node, (ast.Module, ast.ClassDef)):
                continue
            if "\n" in (ast.get_docstring(node) or ""):
                yield error(file.path, node.body[0].lineno, "docstring spans several lines; write one")
