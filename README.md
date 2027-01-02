# 🧬 Swynex Bioinformatics Internship

## Overview
This repository contains projects completed during my
Bioinformatics Internship at Swynex, focusing on computational
biology, biological data processing, data validation and
reproducible research.

## 👨‍💻 About Me

- Name: Lakshya Chauhan
- University: Galgotias University
- Degree: B.Tech Bioinformatics
- Specialization: Artificial Intelligence
- Internship: Swynex Bioinformatics Internship

## 📂 Internship Tasks

| Task | Project | Status |
|------|---------|--------|
| 01 | [Dataset Selection and Data Provenance](./Swynex-Task-01) | ✅ Completed |
| 02 | [Gene Expression Normalization](./Swynex-Task-02) | ✅ Completed |
## 🧪 Task 01 – Dataset Selection and Data Provenance

### Objectives
- Document dataset provenance
- Validate synthetic gene expression data
- Verify data integrity
- Establish reproducible workflows

### Dataset Summary
- Total records: 160
- Total fields: 5
- Control records: 85
- Comparison records: 75
- Missing values: 0

### Validation Results

| Test Case | Result |
|-----------|--------|
| Normal input | ✅ Passed |
| Empty input | ✅ Passed |
| Constraint violation | ✅ Passed |

## 🧬 Task 02 – Gene Expression Normalization

### Objectives

- Normalize gene expression counts using library size
- Implement Counts Per Million (CPM) normalization
- Inspect zero and missing counts
- Validate normalized expression data
- Maintain reproducible computational workflows

### Normalization Formula

CPM = (Raw Count / Library Size) × 1,000,000

### Dataset Summary

| Parameter | Result |
|-----------|--------|
| Total Records | 160 |
| Normalized Records | 160 |
| Zero Raw Counts | 0 |
| Missing Values | 0 |
| Validation Tests | 5 |
| Tests Passed | 5 |

### Validation Results

| Test Case | Result |
|-----------|--------|
| Normal Input | ✅ Passed |
| Empty Input | ✅ Passed |
| Zero Library Size | ✅ Passed |
| Zero Raw Count | ✅ Passed |
| Missing Raw Count | ✅ Passed |

### Project Deliverables

- [Python Script](./Swynex-Task-02/normalize.py)
- [Normalized Dataset](./Swynex-Task-02/output/normalized.csv)
- [Validation Results](./Swynex-Task-02/output/validation.csv)
- [Execution Logs](./Swynex-Task-02/output/tests.txt)
- 
## 🛠️ Technologies

- Python
- CSV
- SHA-256
- Git and GitHub
- Markdown

## 📌 Disclaimer

All datasets used in Task 01 are synthetic and intended
for educational purposes only. They do not represent
real clinical or experimental observations.

## Author

**Lakshya Chauhan**

B.Tech Bioinformatics | AI Specialization
Galgotias University
