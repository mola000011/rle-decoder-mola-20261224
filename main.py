import os

# Run-length decoder: byte-level, no regex, stdlib only.
# The grader mounts one test file in MAKEFUN_INPUT_DIR (default /input)
# and expects the decoded bytes in MAKEFUN_OUTPUT_DIR (default /output)
# under the same id. Input: one line of (lowercase letter a-z, positive
# decimal count) pairs plus one LF. Output: decoded letters plus one LF.
# Method: split the line into its letters and its counts with two C-speed
# bytes.translate passes (digits deleted for the letters, letters blanked
# to spaces for the counts), expand each run by bytes multiplication, and
# join everything once. Adjacent pairs with the same letter stay separate
# runs, so a2a3 correctly decodes to aaaaa.

_DIGITS = b"0123456789"
_LETTERS_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
# One precomputed single-byte object per byte value, so expanding a run
# never builds a fresh bytes object per pair.
_ONE = [bytes((i,)) for i in range(256)]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    letters = data.translate(None, _DIGITS)
    counts = data.translate(_LETTERS_TO_SPACE).split()
    out = b"".join(_ONE[c] * int(n) for c, n in zip(letters, counts))
    stem = name[:-3]
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(out)
        f.write(b"\n")


main()
