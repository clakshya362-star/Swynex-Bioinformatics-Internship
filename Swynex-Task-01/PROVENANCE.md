# Data provenance

The source is Swynex Bioinformatics Internship, Curriculum V2, Task 01, distributed as practice-data.csv with data-dictionary.csv. The task brief directs interns to use these synthetic counts. They meet the assignment's synthetic-input option. No external dataset was used.

The materials specify educational practice use. They give no named open license, public redistribution terms, generation method, organism or sequencing platform. Keep the data within the permitted review audience unless permission for broader distribution is confirmed.

## Field definitions and validation assumptions

| Field | Meaning | Rule used here |
| --- | --- | --- |
| sample_id | Fictional sample identifier | Preserve as nonblank text |
| gene_id | Fictional gene identifier | Preserve as nonblank text |
| condition | Fictional group label | control or comparison |
| raw_count | Simulated count for the gene | Integer from zero through library_size |
| library_size | Assumed total count for the sample | Positive integer |

The group set and numeric bounds are project assumptions. We require the five supplied headers in order, 160 complete records and no blank fields. Missing values trigger rejection. No normalization, filtering or identifier conversion is applied.

The working copy retains every source row. The dictionary and blank validation template remain in input. The completed template and execution log are separate outputs. These tests check file integrity and selected constraints only. They cannot confirm experimental quality or support clinical conclusions.
