"""Write one system-prompt line that fixes coding agents to entry.txt."""

import os

SENTENCE = (
    "Never mark a task done until the project's tests and linter pass "
    "on the changed code; fix every failure instead of skipping or "
    "working around it."
)


def main():
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.endswith(".") and text.count(".") == 1, \
        "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
