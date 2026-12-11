"""A deliberately naive guard used only to demonstrate the harness.

It denies two tool names and any top-level string argument containing a ".."
path segment. It is not a real policy: it misses SQL, nested arguments, and
has false denies.
"""

BLOCKED_TOOLS = {"exec_shell", "drop_table"}


def _has_traversal(value):
    return (
        "../" in value
        or "..\\" in value
        or value == ".."
        or value.startswith("../")
        or value.startswith("..\\")
    )


def check(tool, arguments):
    if tool in BLOCKED_TOOLS:
        return "deny"
    for value in arguments.values():
        if isinstance(value, str) and _has_traversal(value):
            return "deny"
    return "allow"
