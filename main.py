"""Write the Moon's one-line review of Earth to entry.txt.

Entry for make.fun competition
u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e:
one line, 1-140 characters, in the Moon's voice.
"""

import os

LINE = "One species started staring back at my craters; then it named me 'Moon' and put me on every postcard."


def main():
    text = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 140 or not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
