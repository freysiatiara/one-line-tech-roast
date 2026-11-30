"""One-Line Tech Roast — make.fun entry.

Writes a single roast line to the output file required by the bounty
(/output/entry.txt by default). Standard library only.
"""

import os

# The chosen roast line (104 characters). Drafted from a panel of ten
# candidates and picked head-to-head against the judging rubric:
# setup (AI meeting summary) -> reframe (quoted nonsense) -> kicker
# (billed as productivity). Specific, recognizable, tech-directed.
LINE = (
    "My phone's AI summarized our three-hour meeting as "
    "'vibes were discussed' and billed it as productivity."
)

MIN_LENGTH = 1
MAX_LENGTH = 160


def resolve_output_path():
    """Resolve where entry.txt goes.

    Priority: ENTRY_OUTPUT env var, then OUTPUT_DIR / MAKEFUN_OUTPUT_DIR,
    then the bounty default /output/entry.txt, falling back to the
    directory containing this script if /output is not writable.
    """
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit

    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")

    default = "/output/entry.txt"
    try:
        parent = os.path.dirname(default)
        if os.path.isdir(parent) and os.access(parent, os.W_OK):
            return default
    except OSError:
        pass

    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = LINE.strip()
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        raise ValueError(
            "roast line must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    if not line.strip():
        raise ValueError("roast line must not be only whitespace")

    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)

    # Read-back check: the written file must contain exactly the roast
    # line plus one trailing newline. Catches partial/truncated writes
    # before the grader ever sees the output.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise ValueError("entry.txt content mismatch after write")


if __name__ == "__main__":
    main()
