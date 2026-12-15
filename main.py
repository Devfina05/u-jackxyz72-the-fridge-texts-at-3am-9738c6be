"""The fridge texts at 3am.

A short, deadpan message from the fridge.
"""

MESSAGE = (
    "3:04am. You opened me, stared, closed me, opened me again. "
    "The leftovers haven't changed. I checked."
)


def render() -> str:
    return MESSAGE


def main() -> None:
    print(render())


if __name__ == "__main__":
    main()
