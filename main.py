"""The Funniest Lazy One-Liner -- make.fun entry.

Writes a single original one-liner about being lazy (<=200 chars) to
/output/entry.txt, probing MAKEFUN_OUTPUT_DIR first, then /output,
with a ./output fallback for local runs.

Competition: u-pad1221-the-funniest-lazy-one-liner-f1153ad7
Prize: $2, winner takes all. Judge: pairwise comedy-editor model.
"""

import os

# Chosen line (see CANDIDATES.md for the 3 candidates + why this one won).
# Setup: 6 a.m. ambition. Escalation: nine snoozes. Payoff: the day itself
# reports him missing. Every word pulls toward the laugh.
LINE = (
    "I set my alarm for 6 a.m. to seize the day, then hit snooze nine times "
    "-- by noon the day had filed a missing-person report."
)


def output_dir():
    """Return the grader output folder, probing in priority order."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
