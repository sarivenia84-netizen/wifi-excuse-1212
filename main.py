"""make.fun competition entry: u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.

ENTRY_LINE is the one-line excuse that write_entry() writes to the output directory.
The default output dir when MAKEFUN_OUTPUT_DIR is unset is /output.
"""

ENTRY_LINE = "I've carried 47 devices, two smart TVs, and your roommate's crypto rig on four hours of sleep. HR approved this outage as a reasonable accommodation."


def write_entry(output_dir: str) -> str:
    """Write ENTRY_LINE to $output_dir/entry.txt with a read-back self-check.

    Raises ValueError if the re-read content does not exactly match ENTRY_LINE + newline.
    Returns the path written to.
    """
    import os

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(ENTRY_LINE + "\n")

    # Read back and verify
    with open(entry_path, "r") as f:
        content = f.read()

    if content != ENTRY_LINE + "\n":
        raise ValueError(
            f"Self-check failed: written content does not match ENTRY_LINE + newline. "
            f"Expected {len(ENTRY_LINE) + 1} bytes, got {len(content)} bytes"
        )

    return entry_path


def parse_args():
    import argparse
    parser = argparse.ArgumentParser(description="make.fun entry writer")
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Override the output directory (env var MAKEFUN_OUTPUT_DIR is still checked as fallback)",
    )
    return parser.parse_args()


def main():
    import os
    args = parse_args()
    # --output-dir overrides env var, but env var is still used as default
    output_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    written = write_entry(output_dir)
    print(f"Entry written to: {written}")
    print(f"Entry line: {ENTRY_LINE!r}")


if __name__ == "__main__":
    main()