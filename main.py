"""Write the funniest excuse for being late to work to entry.txt.

Voice choice: a ransom negotiation with a toddler. The hidden keys give
the excuse a concrete crime scene (the dog's water bowl), and the cookie
ransom plus the deadpan "negotiation took 40 minutes" turns a parent
excuse everyone has heard into a specific little hostage drama.
"""

import os

LINE = (
    "Sorry I'm late — my toddler hid my keys in the dog's water bowl, "
    "then charged me a cookie to reveal the location. Negotiation took "
    "40 minutes."
)


def main():
    # Guard the brief: one line, at most 160 characters, not only white space.
    assert 0 < len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
