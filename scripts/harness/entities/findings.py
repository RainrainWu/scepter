"""What a rule reports."""

from enum import Enum

from harness.entities.value import Value


class Severity(Enum):
    ERROR = "error"
    WARNING = "warning"


class Finding(Value):
    """One problem and its place; one about the whole repository is at line 1 of '.'."""

    message: str
    path: str = ""
    line: int = 0
    severity: Severity = Severity.ERROR


def error(path: str, line: int, message: str) -> Finding:
    return Finding(message=message, path=path, line=line, severity=Severity.ERROR)


def warning(message: str, path: str = "") -> Finding:
    return Finding(message=message, path=path, severity=Severity.WARNING)
