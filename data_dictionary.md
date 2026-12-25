# Data Dictionary

| Column | Description | Data type |
|---|---|---|
| age | Student's age | Integer |
| studytime | Weekly study-time category (1–4) | Integer |
| failures | Number of previous class failures | Integer |
| absences | Number of school absences | Integer |
| G1 | First-period grade (0–20) | Integer |
| G2 | Second-period grade (0–20) | Integer |
| G3 | Final grade (0–20) | Integer |
| result | Final academic result: Pass or Fail | Text |

## Target Variable

The target variable is `result`.

- Pass: G3 is 10 or above.
- Fail: G3 is below 10.

## Dataset Information

- Original records: 395
- Selected records: 150
- Original columns: 33
- Selected columns: 8
- Missing values: 0
- Duplicate records: 0

The dataset is based on the UCI Student Performance dataset.
