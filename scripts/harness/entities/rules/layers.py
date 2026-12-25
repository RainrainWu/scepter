"""The dependency rule for scripts/harness/: imports are absolute and point inward."""

import ast
import sys
from collections.abc import Iterator

from harness.entities.findings import Finding, error
from harness.entities.model import RepositorySnapshot

PACKAGE = "scripts/harness/"
LAYERS = ("entities", "use_cases", "adapters", "entrypoints")
THIRD_PARTY_LAYER = "adapters"
EVERY_LAYER_PACKAGES = frozenset({"pydantic"})


def check_layers(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for file in snapshot.tracked_text_files:
        relative = file.path.removeprefix(PACKAGE)
        layer = relative.split("/", 1)[0]
        if relative == file.path or not file.path.endswith(".py") or layer not in LAYERS:
            continue
        try:
            tree = ast.parse(file.text)
        except SyntaxError:
            continue  # check_python_code reports it
        for line, module, relative_import in imports(tree):
            if relative_import:
                yield error(file.path, line, "imports relatively; write harness.<layer>.<module>")
                continue
            top, _, rest = module.partition(".")
            target = rest.split(".", 1)[0]
            if top == "harness" and target in LAYERS and LAYERS.index(target) > LAYERS.index(layer):
                yield error(
                    file.path, line, f"{layer} imports harness.{target}, an outer layer; dependencies point inward"
                )
            elif (
                top != "harness"
                and top not in sys.stdlib_module_names
                and top not in EVERY_LAYER_PACKAGES
                and layer != THIRD_PARTY_LAYER
            ):
                yield error(file.path, line, f"imports {top}, a third-party package; only {THIRD_PARTY_LAYER}/ may")


def imports(tree: ast.AST) -> Iterator[tuple[int, str, bool]]:
    """Each import's line, module, and whether it is relative."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name, False
        elif isinstance(node, ast.ImportFrom):
            yield node.lineno, node.module or "", node.level > 0
