Student Academic Performance Prediction System
Machine Learning Technical Report
1. Title Page
Project title: Student Academic Performance Prediction System
Student name: Niyogisubizo Maniragaba Athanase
Class: L5 SOD B
Index number: [ADD YOUR INDEX NUMBER]
School: World Mission High School
Module: Machine Learning
Submission date: 8 January 2027
GitHub repository: https://github.com/athanasemn/l5-sod-machine-learning
2. Introduction
Student academic performance is important because it helps learners, teachers and schools understand how well learning is progressing. However, it can be difficult to identify learners who may need extra academic support by looking at many records manually.

This project uses Machine Learning to analyze student information and predict whether a student is likely to Pass or Fail. The system uses information such as age, study-time category, previous failures, absences and earlier period grades. It is a learning project based on a public dataset from Portuguese secondary schools; its results should not be assumed to represent students in Rwanda.

The objectives are to inspect and prepare a student dataset, analyze it with statistics, create visualizations, train a classification model and evaluate its predictions.
3. Research and Concepts
3.1 What is Machine Learning?
Machine Learning is a part of Artificial Intelligence in which a computer learns patterns from examples in data and uses those patterns to make predictions or decisions. Instead of writing a separate rule for every possible case, a developer gives the computer data and chooses a learning method. The model learns relationships from the examples it receives. For example, a model can use previous student information to estimate whether a student may pass or fail.
3.2 Supervised and Unsupervised Learning
Supervised learning uses labelled data, which means that the examples already include the correct answer the model should learn to predict. Unsupervised learning uses data without answer labels and looks for patterns or groups. Predicting Pass or Fail from student records is supervised learning because each training record has a known result. Grouping students by similar study habits without giving the groups names is an example of unsupervised learning.
3.3 Classification and Regression
Classification predicts a category, such as Pass or Fail. Regression predicts a numerical value, such as a predicted grade of 14.5 out of 20. This project uses classification because its target variable, result, contains two categories: Pass and Fail. The target is created from the final grade, with Pass defined as G3 greater than or equal to 10 and Fail defined as G3 below 10.
3.4 Why Split Data into Training and Testing Sets?
The training set is used to teach the model patterns in the data. The testing set is kept separate so that the model can be evaluated on records it did not use during training. This gives an estimate of how well the model may work on new records. In this project, 120 records were used for training and 30 for testing, which is an 80/20 split of the 150-record processed dataset.
3.5 Two Ways Machine Learning Can Help Education
First, a school can analyze earlier grades, study time and absences to identify patterns that may indicate that a learner needs additional academic support. Second, a learning platform can use a learner's progress and quiz results to recommend suitable practice questions or learning materials. These systems should support teachers' decisions rather than replace teachers or make important decisions about learners automatically.
3.6 Dataset and Target
The project uses a public dataset, not data collected from classmates. The source is the UCI Student Performance dataset, using the mathematics file student-mat.csv. The original mathematics dataset contains 395 records and 33 columns. A reproducible sample of 150 records was selected for this assignment using random_state=42.

Dataset source: https://archive.ics.uci.edu/dataset/320/student+performance
Licence stated by the dataset source: CC BY 4.0.

The target is result. It is useful because the project is designed to predict the Pass/Fail category. The input features include earlier grades (G1 and G2), study-time category, absences, previous failures and age. These features may contain information related to academic performance, but a relationship in this dataset does not prove that one feature causes a result.
3.7 Data Dictionary
The processed dataset has eight columns:
Column	Meaning	Type	Role
age	Student age in years	Number	Input feature
studytime	Weekly study-time category (1–4)	Number/category	Input feature
failures	Number of previous class failures	Number	Input feature
absences	Number of school absences	Number	Input feature
G1	First-period grade	Number	Input feature
G2	Second-period grade	Number	Input feature
G3	Final grade	Number	Used to create the target; not a model input
result	Pass if G3 is at least 10; otherwise Fail	Category/text	Target
Important: G3 is not included in the model's input features because result is calculated directly from G3. Including G3 as an input would reveal the answer to the model (target leakage).
4. Tools and Technologies
Tool or technology	Purpose in this project
Python	Main programming language for the data and model scripts
Pandas	Loading, inspecting, selecting and preparing data
NumPy	Numerical support used by the Python data-analysis libraries
Matplotlib	Creating charts and the confusion-matrix figure
Scikit-learn	Splitting data, scaling features, training Logistic Regression and evaluating predictions
Visual Studio Code	Editing and running the project files
Git and GitHub	Tracking project changes and keeping the repository online
5. Implementation
5.1 Dataset Collection
The mathematics student-performance file was obtained from the UCI Machine Learning Repository. It was extracted into the project's raw-data folder. The original dataset was kept separate from the processed dataset. Raw source data is excluded from Git tracking through .gitignore; the README records the dataset source and licence.
5.2 Data Inspection and Data Quality
The dataset was loaded with Pandas. The inspection script displayed the first rows, dataset shape, column names, data types and summary information. The original dataset contained 395 rows and 33 columns. The data-quality check found zero missing values and zero duplicated rows in the original dataset.

No missing values or duplicate rows needed to be removed or filled. Checking these issues is still necessary because missing or repeated records can distort summaries and affect the patterns a model learns. The project also checked the data types to confirm which columns were numerical and which were text or categories.
5.3 Data Preprocessing
The preparation script selected age, studytime, failures, absences, G1, G2 and G3, then selected a reproducible sample of 150 records with random_state=42. It created the result column using the rule G3 >= 10 for Pass and G3 < 10 for Fail. The processed file contains 150 rows and eight columns: seven selected original columns plus the new target.

The processed data contains 98 Pass records and 52 Fail records. The model uses age, studytime, failures, absences, G1 and G2 as input features. It uses result as the target. G3 is kept for analysis and for defining the result, but is excluded from the model inputs to prevent target leakage.

Preprocessing is necessary to make sure the data has a suitable structure, the target is defined consistently and the model does not receive information that directly gives away the answer.
5.4 Basic Statistics
The original dataset has 395 records. For the final grade G3, the inspected summary showed a mean of approximately 10.415, a median of 11 and a maximum of 20. The mean and median are close, indicating that the centre of the grade distribution is around 10–11 in this dataset. These figures describe this source dataset and should not be treated as statistics for all students.

Table 1. Selected dataset statistics recorded during inspection.
Measure	Value
Original records	395
Original columns	33
Processed records	150
Processed columns	8
Missing values found in original dataset	0
Duplicate rows found in original dataset	0
Mean final grade (G3)	10.415
Median final grade (G3)	11
Maximum final grade (G3)	20
5.5 Data Visualization
At least three charts were created with Matplotlib. Each chart should be included in the final formatted report with its image and caption.

Figure 1. Pass and Fail distribution (reports/pass_fail_chart.png).
This bar chart shows 98 Pass records and 52 Fail records in the processed sample. There are more Pass records than Fail records, so the two classes are not exactly balanced.

Figure 2. Final-grade distribution (reports/grade_distribution.png).
This histogram shows how the final grades (G3) are distributed in the processed sample. It helps the reader see which grade ranges occur and whether the grades are spread across the available scale. Insert the generated chart and check its shape before adding any more specific conclusion.

Figure 3. Study-time category versus final grade (reports/studytime_vs_grades.png).
This scatter plot compares the study-time categories (1–4) with final grades. Each point represents a student. The study-time values are categories, not exact hours, and the plot alone cannot prove that study time causes a higher grade.
5.6 Model Development
The project uses Logistic Regression, a classification algorithm that learns weights for the input features and uses them to estimate the probability of each class. It was selected as a simple first classification model for the Pass/Fail target.

The target column (result) was separated from the input features. The data was split into 80% training data and 20% testing data, using random_state=42 and stratification to preserve the class proportions. This produced 120 training records and 30 testing records. A pipeline applied StandardScaler to scale the input features and then trained LogisticRegression on the training set.

The model was evaluated on the test set. The model input deliberately excludes G3, because result is calculated from G3.
5.7 Model Evaluation
The model achieved 83.33% accuracy on the 30-record test set, which means 25 of the 30 test predictions were correct. The confusion matrix below uses the class order Fail, Pass.

Figure 4. Confusion matrix (reports/confusion_matrix.png).
Insert the generated confusion-matrix image here.
Actual class	Predicted Fail	Predicted Pass
Fail	7	3
Pass	2	18
Seven actual Fail records were correctly predicted as Fail, while three actual Fail records were predicted as Pass. Eighteen actual Pass records were correctly predicted as Pass, while two actual Pass records were predicted as Fail.
Metric	Fail	Pass
Precision	78%	86%
Recall	70%	90%
The model identified the Pass class better in this test split: it correctly identified 18 of 20 actual Pass records (90% recall), compared with 7 of 10 actual Fail records (70% recall). For the Fail class, precision of 78% means that of the records predicted as Fail, 78% were actually Fail; recall of 70% means that it found 70% of the actual Fail records.

These results are based on one split and only 30 test records. They do not guarantee the same performance on other students or datasets.
6. Results and Testing
The processed dataset contained 150 records: 98 Pass and 52 Fail. The Logistic Regression model trained on 120 records and was tested on 30 records. It achieved 83.33% accuracy, with 78% precision and 70% recall for Fail, and 86% precision and 90% recall for Pass.

Table 2. Summary of model testing results.
Test item	Result
Training records	120
Testing records	30
Correct predictions	25 of 30
Accuracy	83.33%
Fail precision	78%
Fail recall	70%
Pass precision	86%
Pass recall	90%
The confusion matrix shows that the model made five incorrect predictions: three actual Fail records were predicted as Pass, and two actual Pass records were predicted as Fail. This is why accuracy should be considered together with precision, recall and the confusion matrix.
7. Challenges and Solutions
Keep only the challenges that genuinely happened during your work. The following entries reflect issues discussed while building this project; edit them if your experience was different.
Challenge	How it was addressed
Extracting the dataset failed because the ZIP path was incorrect or the expected file was not at that location.	I checked the folder contents and corrected the file path before extracting the dataset.
I needed to understand whether the dataset contained missing values or duplicate rows.	I used Pandas checks such as isnull().sum() and duplicated().sum() and reviewed the output.
I needed to prepare a dataset with a Pass/Fail target and suitable model inputs.	I selected the required columns, created result from G3 and excluded G3 from the model inputs.
I was unsure why adding a file to Git did not immediately show it on GitHub.	I learned that git add stages a change, git commit saves it locally and git push sends the commit to GitHub.
8. Limitations and Improvements
8.1 Limitations
1. The processed dataset contains only 150 records, and the test set contains only 30 records.
2. The dataset comes from Portuguese schools, so its patterns may not represent students in Rwanda or another education system.
3. The model uses a limited set of features. It does not include every possible influence on academic performance.
4. The model was evaluated using one train/test split, so its score may change with a different split or dataset.
5. The model predicts only Pass or Fail; it does not predict an exact final grade.
A school should not rely on this model alone to make decisions about a learner, such as promotion, discipline or access to support. Its predictions should be checked by teachers and considered alongside the learner's real circumstances.
8.2 Future Improvements
The project could be improved by evaluating it with a larger and more representative dataset, comparing Logistic Regression with other classification algorithms, and using cross-validation for a more stable performance estimate. More relevant and responsibly collected features could also be explored. A future version could provide a simple web interface for entering information and viewing a prediction, while making clear that the prediction is only a support tool.
9. Conclusion
This project developed a Student Academic Performance Prediction System using Python and Logistic Regression. I inspected and prepared a public student dataset, created charts to explore the data, trained a classification model and evaluated its predictions. The model achieved 83.33% accuracy on the 30-record test set, although its Fail recall was 70%, showing that it did not identify every actual Fail record. Through this work I practised data inspection, preprocessing, visualization, model training, evaluation and Git/GitHub. These skills also help me prepare for the national examination because I had to understand and explain each step rather than only run the code.
10. References and AI Use Log
10.1 References
1. UCI Machine Learning Repository. Student Performance Dataset. https://archive.ics.uci.edu/dataset/320/student+performance
2. Python Software Foundation. Python Documentation. https://docs.python.org/3/
3. pandas development team. pandas Documentation. https://pandas.pydata.org/docs/
4. Scikit-learn developers. Scikit-learn User Guide. https://scikit-learn.org/stable/
5. Matplotlib development team. Matplotlib Documentation. https://matplotlib.org/stable/
Only retain references you actually consulted. The dataset source and licence are also recorded in the project's README.
10.2 AI Use Log
The table below is a draft based on the assistance used during the project. Check the dates and edit each entry so it accurately records what you asked, what AI contributed and what you personally did. Do not claim that AI-generated code was written independently.
Date (verify)	AI tool	Question or task	What I learned	How I made or checked my own contribution
23 Dec 2026	ChatGPT	Help understanding project setup, Python scripts and Git commands	Learned the purpose of the project files and the Git staging, commit and push steps	I ran the commands in my project folder and checked the outputs
24 Dec 2026	ChatGPT	Help inspecting and preparing the student dataset	Learned how to check rows, columns, missing values, duplicates and create a target column	I ran the scripts and reviewed the dataset and printed results
25 Dec 2026	ChatGPT	Help understanding model training, evaluation and report structure	Learned the meaning of accuracy, precision, recall and the confusion matrix	I ran the model and used its actual output in the report
Evidence and Final Formatting Checklist
The teacher requires evidence screenshots, captions for every figure and table, and an explanation for every screenshot. Add the real screenshots from your project before submitting.
- [ ] Screenshot of dataset loading/inspection (first rows, shape and data types).
- [ ] Screenshot of data-quality checks showing missing values and duplicates.
- [ ] Screenshot of the processed dataset showing 150 rows and 8 columns.
- [ ] Screenshot of at least one chart; include all three charts in the report.
- [ ] Screenshot of model training and prediction output.
- [ ] Screenshot of evaluation output showing accuracy, precision, recall and confusion matrix.
- [ ] Screenshot of the GitHub repository and visible commit history.
- [ ] Add a caption and a short explanation for every screenshot, figure and table.
- [ ] Add your correct index number on the title page.
- [ ] Confirm the repository URL and all dates.
- [ ] Confirm that the notebook runs from top to bottom and has short explanations before code blocks.
- [ ] Confirm that the notebook, dataset, data dictionary, report and screenshots are in the GitHub repository.
- [ ] Check that the report is formatted to the required 3–5 pages. The final page count depends on the document layout and inserted evidence.
- [ ] Read the report and make sure you can explain every method, code step and result during the presentation.
Important assignment deliverables outside this report: The teacher also requires a Jupyter or Colab notebook containing the work from preprocessing through evaluation, the dataset CSV, data dictionary, at least four screenshots, and a GitHub repository with visible commit history. This report does not replace those files.