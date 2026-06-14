# Machine Learning Example using Scikit-learn

from sklearn.model_selection import train_test_split
import pandas as pd

data = {
    "Hours":[1,2,3,4,5,6,7,8],
    "Marks":[20,30,40,50,60,70,80,90]
}

df = pd.DataFrame(data)

X = df[["Hours"]]
y = df["Marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Data")
print(X_train)

print("\nTesting Data")
print(X_test)

# Linear Regression Example
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import pandas as pd

data = {
    "Hours":[1,2,3,4,5,6,7,8],
    "Marks":[20,30,40,50,60,70,80,90]
}

df = pd.DataFrame(data)

X = df[["Hours"]]
y = df["Marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

prediction = model.predict([[9]])

print("Predicted Marks:", prediction[0])


# Multiple Linear Regression Example

data = {
    "Hours":[2,4,6,8,10],
    "Attendance":[60,70,80,90,95],
    "Marks":[30,45,60,75,90]
}

df = pd.DataFrame(data)

X = df[["Hours","Attendance"]]
y = df["Marks"]

model = LinearRegression()

model.fit(X, y)

prediction = model.predict([[7,85]])

print("Predicted Marks:", prediction[0])

# Logistic Regression Example
from sklearn.linear_model import LogisticRegression

data = {
    "Hours":[1,2,3,4,5,6,7,8],
    "Pass":[0,0,0,0,1,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Hours"]]
y = df["Pass"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    random_state=42
)

model = LogisticRegression()

model.fit(X_train, y_train)

prediction = model.predict([[7]])

print("Pass Prediction:", prediction[0])


# K-Nearest Neighbors (KNN) Example
from sklearn.neighbors import KNeighborsClassifier

data = {
    "Height":[150,155,160,165,170,175],
    "Gender":[0,0,0,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Height"]]
y = df["Gender"]

model = KNeighborsClassifier(n_neighbors=3)

model.fit(X, y)

prediction = model.predict([[168]])

print("Predicted Class:", prediction[0])


# Decision Tree Classifier Example
from sklearn.tree import DecisionTreeClassifier

data = {
    "Age":[18,20,22,25,30,35],
    "Buy":[0,0,1,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Age"]]
y = df["Buy"]

model = DecisionTreeClassifier()

model.fit(X, y)

prediction = model.predict([[23]])

print("Prediction:", prediction[0])


# Random Forest Classifier Example
from sklearn.ensemble import RandomForestClassifier


data = {
    "Age":[18,20,22,25,30,35],
    "Buy":[0,0,1,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Age"]]
y = df["Buy"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

prediction = model.predict([[24]])

print("Prediction:", prediction[0])


# Support Vector Machine (SVM) Example
from sklearn.svm import SVC

data = {
    "Score":[30,40,50,60,70,80],
    "Pass":[0,0,0,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Score"]]
y = df["Pass"]

model = SVC()

model.fit(X, y)

prediction = model.predict([[75]])

print("Prediction:", prediction[0])


# Naive Bayes Classifier Example
from sklearn.naive_bayes import GaussianNB

data = {
    "Age":[20,25,30,35,40],
    "Buy":[0,0,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Age"]]
y = df["Buy"]

model = GaussianNB()

model.fit(X, y)

prediction = model.predict([[28]])

print("Prediction:", prediction[0])


# K-Means Clustering Example
from sklearn.cluster import KMeans

data = {
    "Income":[15,20,25,60,65,70],
    "Spending":[20,25,30,70,75,80]
}

df = pd.DataFrame(data)

model = KMeans(
    n_clusters=2,
    random_state=42
)

df["Cluster"] = model.fit_predict(df)

print(df)

# Accuracy Score Example
from sklearn.metrics import accuracy_score

actual = [1,0,1,1,0]
predicted = [1,0,1,0,0]

accuracy = accuracy_score(
    actual,
    predicted
)

print("Accuracy:", accuracy)


# Confusion Matrix Example
from sklearn.metrics import confusion_matrix

actual = [1,0,1,1,0]
predicted = [1,0,1,0,0]

cm = confusion_matrix(
    actual,
    predicted
)

print(cm)


# Classification Report Example
from sklearn.metrics import classification_report

actual = [1,0,1,1,0]
predicted = [1,0,1,0,0]

report = classification_report(
    actual,
    predicted
)

print(report)

# Model Saving and Loading Example
import joblib
from sklearn.linear_model import LinearRegression

model = LinearRegression()

joblib.dump(
    model,
    "linear_model.pkl"
)

print("Model Saved")


import joblib

model = joblib.load(
    "linear_model.pkl"
)

print("Model Loaded Successfully")