# Swynex Bioinformatics Internship • Task 02
## Normalize expression data

[Normalized counts](output/normalized.csv) · [Validation table](output/validation.csv) · [Execution log](output/tests.txt)

All 160 synthetic records were retained. No raw counts were zero. A separate test confirmed that a zero count remains zero and receives a true flag. A missing count is rejected.

### Method

Counts per million (CPM) expresses each count on a common library size of one million. This is the chosen scaling method for the exercise.

**CPM = raw_count × 1,000,000 ÷ library_size**

For SAMPLE-0001, 3,707 counts in a library of 396,066 yield 9,359.551186 CPM. The denominator is the supplied library size for that row. No totals are inferred from the excerpt.

### Reproduce

From the Task 02 directory run `python normalize.py` or `py normalize.py` on Windows. Python 3.9+ is sufficient. No packages or network access are required.

1. The original Swynex CSV files are in input. The download suffix was removed. The Task 01 working CSV and supplied practice data matched byte for byte during preparation.
2. If the sibling Swynex-Task-01/output/working.csv exists, the script checks its contents against input/practice-data.csv and uses the matching Task 01 rows. For standalone use it takes the same baseline from the supplied CSV.
3. The script preserves all five input fields and row order. It writes a separate normalized.csv in output, adding cpm rounded to six decimal places and zero_count based on the raw value.
4. The script regenerates validation.csv from the template and writes tests.txt. T02 through T05 are isolated synthetic tests. They never enter the output dataset. A failed expectation returns a nonzero exit code.

### Assumptions and limits

See the [data dictionary](input/data-dictionary.csv). sample_id and gene_id are text identifiers. condition is a fictional group label. raw_count and library_size are integer counts. Library size must be positive and the count must be between zero and library size inclusive. Blank values are rejected without imputation.

CPM scales for library size only. It does not adjust for gene length or composition bias. These fictional observations cannot establish biological effects.
