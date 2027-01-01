#!/usr/bin/env python3
"""Regenerate the compact Unicode 18 canonical NFC data from exact local UCD files."""
from hashlib import sha256
from pathlib import Path
import sys

PINS = {
    "UnicodeData.txt": (2243593, "0736451de439ae7baf1425136617da495e09ee5afbe6e394374db7009ea08950"),
    "DerivedNormalizationProps.txt": (1396877, "98ac7f67d985fe781e317f6182e885e94cabb0c314769e6dd73e48b226931ccd"),
}
EXPECTED = (65090, "4e06fa5909f3bfc4c7a9cd5b847780193fe2706bfa45cad66ff3b597eb5c7732")

def read_exact(directory, name):
    size, digest = PINS[name]
    with (directory / name).open("rb") as f:
        raw = f.read(size + 1)
    if (len(raw), sha256(raw).hexdigest()) != (size, digest):
        raise ValueError("UCD source identity mismatch: " + name)
    return raw.decode("utf-8", errors="strict")

def generate(directory):
    exclusions = set()
    for line in read_exact(directory, "DerivedNormalizationProps.txt").splitlines():
        fields = [v.strip() for v in line.split("#",1)[0].split(";")]
        if len(fields) < 2 or fields[1] != "Full_Composition_Exclusion":
            continue
        limits = [int(v,16) for v in fields[0].split("..")]
        exclusions.update(range(limits[0], limits[-1] + 1))
    ccc, decomposed, pair_count = [], [], 0
    for line in read_exact(directory, "UnicodeData.txt").splitlines():
        if not line:
            continue
        fields = line.split(";")
        if len(fields) != 15:
            raise ValueError("UnicodeData field count")
        point, cc = int(fields[0],16), int(fields[3])
        if cc:
            ccc.append((point, f"C\t{point:06X}\t{cc:03d}"))
        d = fields[5]
        if not d or d.startswith("<"):
            continue
        values = [int(v,16) for v in d.split()]
        if len(values) not in (1,2) or 0xAC00 <= point <= 0xD7A3:
            raise ValueError("Unexpected canonical decomposition")
        eligible = len(values) == 2 and point not in exclusions
        pair_count += int(eligible)
        second = f"{values[1]:06X}" if len(values) == 2 else "------"
        decomposed.append((point, f"D\t{point:06X}\t{values[0]:06X}\t{second}\t{int(eligible)}"))
    if (len(ccc), len(decomposed), pair_count, len(exclusions)) != (1002, 2081, 961, 1120):
        raise ValueError("UCD profile count mismatch")
    rows = ["WANG-NFC-TABLE-1\t18.0.0\t1002\t2081\t0961"]
    rows.extend(row for _, row in sorted(ccc))
    rows.extend(row for _, row in sorted(decomposed))
    raw = ("\n".join(rows) + "\n").encode("ascii")
    if (len(raw), sha256(raw).hexdigest()) != EXPECTED:
        raise ValueError("Generated resource identity mismatch")
    return raw

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: GenerateUnicode18Canonical.py LOCAL_UCD_DIRECTORY > Unicode18Canonical.tsv")
    sys.stdout.buffer.write(generate(Path(sys.argv[1])))
