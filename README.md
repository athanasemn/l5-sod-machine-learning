# Student Academic Performance Prediction System

## Project Description
This project uses Machine Learning to analyze student academic data and predict whether a student is likely to pass or fail. It uses academic information such as study time, previous grades, school absences, and previous failures.

## Project Objectives
- Analyze student academic performance.
- Prepare and clean a student dataset.
- Visualize academic performance using charts.
- Train a classification model to predict Pass or Fail.
- Evaluate the model using accuracy, precision, recall, and a confusion matrix.

## Dataset
**Dataset name:** Student Performance Dataset

**Source:** UCI Machine Learning Repository  
https://archive.ics.uci.edu/dataset/320/student+performance

**Licence:** CC BY 4.0

The project uses the mathematics dataset (`student-mat.csv`), which originally contains 395 student records and 33 columns.

A reproducible random sample of 150 records was selected using `random_state=42`. The processed dataset contains 8 columns.

The target variable is `result`:
- Pass: final grade (G3) is 10 or above.
- Fail: final grade (G3) is below 10.

No student names or personal identification numbers are used.

## Technologies
- Python
- Pandas
- Matplotlib
- Scikit-learn

## Project Structure
```text
l5-sod-machine-learning/
├── data/
│   ├── raw/
│   └── processed/
├── reports/
├── screenshots/
├── inspect_dataset.py
├── check_data.py
├── prepare_data.py
├── visualize_data.py
├── train_model.py
├── data_dictionary.md
├── requirements.txt
├── README.md
└── .gitignore
```

## Implementation
1. Collected the Student Performance dataset from UCI.
2. Inspected the dataset using Pandas.
3. Checked missing values and duplicate records.
4. Selected 150 student records.
5. Prepared the target variable using the final grade.
6. Created three visualizations:
   - Pass and Fail distribution.
   - Final grade distribution.
   - Study time versus final grades.
7. Trained a Logistic Regression classification model.
8. Evaluated the model using accuracy, precision, recall, F1-score, and a confusion matrix.

## Model Results
- Algorithm: Logistic Regression
- Training records: 120
- Testing records: 30
- Accuracy: 83.33%

These results are from one train/test split and should not be treated as a guarantee of future performance.

## How to Run

### 1. Install Python dependencies
```bash
python -m pip install -r requirements.txt
```

### 2. Inspect the dataset
```bash
python inspect_dataset.py
```

### 3. Check data quality
```bash
python check_data.py
```

### 4. Prepare the dataset
```bash
python prepare_data.py
```

### 5. Generate visualizations
```bash
python visualize_data.py
```

### 6. Train and evaluate the model
```bash
python train_model.py
```

## Author
Name: Niyogisubizo Maniragaba Athanase 
Class: L5 SOD  B
GitHub username: athanasemn

