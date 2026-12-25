import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)
from sklearn.metrics import ConfusionMatrixDisplay

# 1. Load processed dataset
df = pd.read_csv("data/processed/student_performance.csv")

# 2. Select input features
# G3 is excluded because it directly determines Pass or Fail.
X = df[[
    "age",
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2"
]]

# 3. Select target variable
y = df["result"]

# 4. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 5. Create and train the model
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(random_state=42)
)

model.fit(X_train, y_train)

# 6. Make predictions
y_pred = model.predict(X_test)

# 7. Evaluate model performance
print("MODEL ACCURACY:")
print(accuracy_score(y_test, y_pred))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred, labels=["Fail", "Pass"]))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred))

print("\nMODEL TRAINING COMPLETED!")

# 8. Visualize and save confusion matrix
display = ConfusionMatrixDisplay.from_predictions(
    y_test,
    y_pred,
    labels=["Fail", "Pass"],
    cmap="Blues"
)

plt = display.figure_
plt.suptitle("Student Performance Prediction - Confusion Matrix")
plt.tight_layout()

plt.savefig("reports/confusion_matrix.png")
plt.show()