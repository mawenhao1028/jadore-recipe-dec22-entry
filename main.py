"""Write a beginner-friendly Dior J'adore inspired perfume recipe.

Runs standalone: writes /output/entry.txt and always exits 0.
"""

import os
import sys
import tempfile

RECIPE = """J'adore Inspired Home Perfume (own blend of its public notes, not Dior's original)

Weigh on a 0.01 g scale. FO = fragrance oil, EO = essential oil; notes in brackets.
Base: musk FO 0.50, vanilla FO 0.45, cedar EO 0.20, plum+blackberry FO 0.15.
Heart: rose FO 0.35, jasmine FO 0.30, tuberose FO 0.15, lily-of-the-valley+orchid FO 0.10, magnolia+freesia+violet FO 0.05.
Top: bergamot EO 0.25, mandarin EO 0.15, pear+melon FO 0.20, peach FO 0.10.
Perfumer alcohol 7.05 g: 10.00 g total, 29.5% oils, in a 10 ml bottle.

Make: swirl base oils in the bottle, then heart, then top, 20 s each; stir in alcohol last. Macerate 3 weeks cool and dark.

Safety: patch test 24 h on the inner forearm, stop if red or itchy. Keep from eyes and flames; alcohol is flammable.
"""

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def _write(path):
    """Write the recipe to one path; return it, or None on any failure.

    Conservative on purpose: never overwrite a path that is not a regular
    file inside an existing directory, verify the byte count after writing,
    and undo a partial file so a failed attempt leaves no stub behind.
    """
    try:
        parent = os.path.dirname(path) or os.curdir
        if not os.path.isdir(parent):
            return None
        if os.path.lexists(path) and not os.path.isfile(path):
            return None
        data = RECIPE.encode("ascii")
        with open(path, "wb") as fh:
            fh.write(data)
        with open(path, "rb") as fh:
            if fh.read() != data:
                raise ValueError("short write")
        return path
    except Exception:
        try:
            if os.path.isfile(path) and os.path.getsize(path) != len(RECIPE.encode("ascii")):
                os.unlink(path)
        except Exception:
            pass
        return None


def write_entry():
    """Write /output/entry.txt, falling back to cwd then the temp dir."""
    try:
        if not os.path.isdir(OUT_DIR):
            os.makedirs(OUT_DIR, exist_ok=True)
    except Exception:
        pass
    written = _write(OUT_FILE)
    if written:
        return written
    for folder in (os.getcwd(), tempfile.gettempdir()):
        try:
            written = _write(os.path.join(folder, "entry.txt"))
        except Exception:
            written = None
        if written:
            return written
    return None


def report(path):
    """Optional, non-fatal self-check output.

    Measures the file that was actually written, not the in-memory copy, so a
    mismatch between the two is visible instead of silently reported as fine.
    """
    try:
        with open(path, "r", encoding="ascii") as fh:
            body = fh.read().strip()
        print("wrote: %s" % path)
        print("chars (no trailing newline): %d" % len(body))
        if not 720 <= len(body) <= 880:
            print("note: body length outside the 720-880 range")
    except Exception:
        pass


def main():
    try:
        path = write_entry()
    except Exception:
        path = None
    try:
        if path:
            report(path)
    except Exception:
        pass


if __name__ == "__main__":
    try:
        sys.dont_write_bytecode = True
    except Exception:
        pass
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
