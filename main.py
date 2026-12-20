import os

TEXT = (
    "quick legal question: u said 'be good' then left me alone with "
    "your shoe that smells like you and zero supervision. "
    "is that entrapment"
)


def write_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(os.path.join(output_dir, "entry.txt"))
    candidates.append(os.path.join("/output", "entry.txt"))
    candidates.append(os.path.join(here, "output", "entry.txt"))

    last_error = None
    for path in candidates:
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
