"""The fridge texts at 3am.

A short, deadpan message from the fridge.
"""

MESSAGE = (
    "3:04am. You opened me, stared, closed me, opened me again. "
    "The leftovers haven't changed. I checked."
)


def _validate(message: str) -> str:
    """Return the message unchanged, guarding against empty or padded text."""
    if not message or message != message.strip():
        raise ValueError("message must be non-empty without surrounding whitespace")
    return message


def render() -> str:
    return _validate(MESSAGE)


def main() -> None:
    """Print the fridge's message exactly once, with a trailing newline."""
    print(render())


if __name__ == "__main__":
    main()
