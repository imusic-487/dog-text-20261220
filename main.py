import os

TEXT = (
    "quick legal question: u said 'be good' then left me alone with "
    "your shoe that smells like you and zero supervision. "
    "is that entrapment"
)


def candidate_paths():
    """Output locations in priority order, de-duplicated.

    The harness-provided directory wins, then the conventional
    /output mount, then a repo-relative output/ directory so the
    script also works when run by hand from a checkout.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append(os.path.join("/output", "entry.txt"))
    paths.append(os.path.join(here, "output", "entry.txt"))
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def check_text(text):
    """Fail loudly rather than write an entry that breaks the rules."""
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 0 < len(text) <= 160, "entry must be 1..160 characters"
    assert text == text.strip(), "entry must not pad with whitespace"


def write_entry():
    check_text(TEXT)
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(TEXT + "\n")
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    write_entry()
