"""Swynex Task 02. Run with Python 3.9+."""
import csv
from pathlib import Path
from decimal import Decimal

root = Path(__file__).resolve().parent
src, out = root / "input", root / "output"
out.mkdir(exist_ok=True)
prior = root.parent / "Swynex-Task-01/output/working.csv"
practice = src / "practice-data.csv"
fields = ["sample_id", "gene_id", "condition", "raw_count", "library_size"]


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))


def save(name, rows):
    with (out / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)


def normalize(rows):
    if not rows:
        raise ValueError("No records")
    result = []
    for line, row in enumerate(rows, 2):
        if len(row) != 5 or any(not x.strip() for x in row):
            raise ValueError(f"Missing or malformed field on line {line}")
        count, size = map(int, row[3:])
        if size <= 0:
            raise ValueError(f"Nonpositive library size on line {line}")
        if not 0 <= count <= size:
            raise ValueError(f"Invalid count on line {line}")
        cpm = Decimal(count) * 1000000 / size
        result.append(row + [f"{cpm:.6f}", str(count == 0).lower()])
    return result


header, *rows = read(practice)
if header != fields:
    raise ValueError("Unexpected column names")
if prior.exists():
    if read(prior) != [header] + rows:
        raise ValueError("Task 01 differs from supplied data")
    rows = read(prior)[1:]

result = normalize(rows)
save("normalized.csv", [fields + ["cpm", "zero_count"]] + result)
zeros = sum(r[-1] == "true" for r in result)
log = ["SWYNEX | Task 02 | Synthetic gene expression",
       f"Records {len(result)} | Raw zeros {zeros} | CPM zeros {sum(Decimal(r[-2]) == 0 for r in result)}",
       f"First row: {rows[0][3]} / {rows[0][4]} x 1000000 = {result[0][-2]} CPM"]
template = read(src / "validation-template.csv")
checks = [template[0]]


def test(labels, expected, data, detail):
    try:
        values = normalize(data)
        observed = f"Records {len(values)}, first CPM {values[0][-2]}, zero flag {values[0][-1]}"
    except ValueError as exc:
        observed = str(exc)
    status = "PASS" if expected == observed else "FAIL"
    checks.append(labels[:2] + [expected, observed, status, "tests.txt " + labels[0]])
    log.append(f"{labels[0]} {status} | {detail} | {observed}")


test(template[1], "Records 160, first CPM 9359.551186, zero flag false", rows, "Supplied data")
test(template[2], "No records", [], "Header only")
fixture = ["TEST", "GENE", "control"]
test(template[3], "Nonpositive library size on line 2", [fixture + ["1","0"]], "Synthetic size 0")
test(["T04","Zero count"], "Records 1, first CPM 0.000000, zero flag true", [fixture + ["0","500"]], "Synthetic 0/500")
test(["T05","Missing count"], "Missing or malformed field on line 2", [fixture + ["","500"]], "Synthetic blank count")
save("validation.csv", checks)
(out / "tests.txt").write_text("\n".join(log)+"\n", encoding="utf-8")
print(*log, sep="\n")
if any(c[4] != "PASS" for c in checks[1:]):
    raise SystemExit(1)
