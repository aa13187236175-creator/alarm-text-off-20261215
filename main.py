"""A 5 A.M. text from the alarm clock, ending with a period."""

import os

TEXT = (
    "It's 5 A.M. and your snooze button has filed a restraining order; "
    "get up and we'll both pretend you're a morning person."
)


def send(message: str) -> str:
    assert message.endswith("."), "the text must end with a period"
    assert len(message) <= 140, len(message)
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(message + "\n")
    return path


if __name__ == "__main__":
    send(TEXT)
