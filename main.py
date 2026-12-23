from os import listdir

name = listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

# Letters in order: drop every digit and the trailing LF.
letters = data.translate(None, b"0123456789\n")
# Counts in order: turn each letter (and the LF) into a space, then split
# the digit runs out and parse them as ints, all in C loops.
counts = map(
    int,
    data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)
    ).split(),
)

if len(data) > 2048:
    # Cache build (~80us) pays off past ~1.5-2KB of input (measured on
    # p1/p2 prefixes: cached join wins at 2048B, loses at 1536B), so the
    # threshold sits at 2048 rather than higher. Most counts are small,
    # so cache each letter repeated up to 20 times;
    # joining cached runs beats allocating a fresh bytes object per pair.
    # Indexing by the letter's byte value keeps the inner loop minimal.
    rep = [None] * 97 + [
        [bytes((l,)) * c for c in range(21)] for l in range(97, 123)
    ]
    out = b"".join(
        [rep[l][c] if c < 21 else rep[l][1] * c for l, c in zip(letters, counts)]
    )
else:
    out = b"".join([bytes((l,)) * c for l, c in zip(letters, counts)])

with open("/output/" + name[:-2] + "out", "wb") as f:
    f.write(out)
    f.write(b"\n")
