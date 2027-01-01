"""Reproduce Swynex Task 01 locally with the standard library."""
import csv
import hashlib
import io
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / "input"
out = root / "output"
out.mkdir(exist_ok=True)
reference = "9d2e5ee3c655d258f3e030ef04359aa374d06d8130924bfdba613a755d16c9b8"


def check(text):
    rows = list(csv.reader(io.StringIO(text)))
    if len(rows) < 2:
        return "Rejected empty input"
    if rows[0] != ["sample_id", "gene_id", "condition", "raw_count", "library_size"]:
        return "Rejected headers"
    if len(rows) != 161:
        return "Rejected record count"
    for line, row in enumerate(rows[1:], 2):
        if len(row) != 5 or any(not field.strip() for field in row):
            return f"Rejected incomplete line {line}"
        if row[2] not in ("control", "comparison"):
            return f"Rejected condition at line {line}"
        try:
            count, size = map(int, row[3:])
        except ValueError:
            return f"Rejected noninteger at line {line}"
        if size <= 0 or not 0 <= count <= size:
            return f"Rejected count bounds at line {line}"
    controls = sum(row[2] == "control" for row in rows[1:])
    return f"Accepted {len(rows)-1} rows ({controls} control, {len(rows)-1-controls} comparison)"


data = (source / "practice-data.csv").read_bytes()
digest = hashlib.sha256(data).hexdigest()
if digest != reference:
    raise SystemExit("Source differs from reference. Check the input and line endings.")
work = out / "working.csv"
work.write_bytes(data)
original = work.read_text(encoding="utf-8-sig")
rows = list(csv.reader(io.StringIO(original)))
rows[1][3] = "-1"
bad = io.StringIO()
csv.writer(bad).writerows(rows)
cases = [
    (original, "Accepted 160 rows (85 control, 75 comparison)", "working.csv"),
    ("", "Rejected empty input", "0 bytes"),
    (bad.getvalue(), "Rejected count bounds at line 2", "line 2 raw_count=-1"),
]
with (source / "validation-template.csv").open(newline="", encoding="utf-8-sig") as f:
    header, *tests = csv.reader(f)
if len(tests) != len(cases):
    raise SystemExit("Unexpected template length")
log = ["Synthetic practice data", "Source SHA-256 " + digest]
with (out / "validation.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    for test, (payload, expected, detail) in zip(tests, cases):
        observed = check(payload)
        status = "PASS" if observed == expected else "FAIL"
        writer.writerow([*test[:2], expected, observed, status, "tests.txt " + test[0]])
        log.append(f"{test[0]} {status} | {detail} | {observed}")
(out / "tests.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
print(*log, sep="\n")
if any(" FAIL " in line for line in log):
    raise SystemExit(1)
