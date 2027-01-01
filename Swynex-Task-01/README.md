# Swynex Bioinformatics Internship | Task 01

**Select a licensed dataset** · Simulated gene expression project

[Data provenance](PROVENANCE.md) · [Validation results](output/validation.csv) · [Test log](output/tests.txt)

The supplied synthetic counts passed the documented checks. The 160 records include 85 control and 75 comparison rows. These totals describe the file and do not establish a biological effect.

## Reproduce the checks

With Python 3.9 or newer, open a terminal in the repository root and run
    python validate.py


On Windows, you can also use `py validate.py`. Only the Python standard library is required.

1. The script reads the original CSV under input and verifies its SHA-256 against the reference below.
2. It copies the original bytes to output/working.csv. No values are edited or imputed.
3. It checks the working copy, an empty string and a synthetic variation with the first count set to −1. The two negative tests run in memory.
4. It fills the supplied template in output/validation.csv and writes output/tests.txt. A failed expectation returns a nonzero exit status.

    9d2e5ee3c655d258f3e030ef04359aa374d06d8130924bfdba613a755d16c9b8



Keep input files unchanged, including line endings. Rerunning replaces generated outputs.
