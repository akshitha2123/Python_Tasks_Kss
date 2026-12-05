# Importing required libraries
import numpy as np                  # For numerical operations
import pandas as pd                 # For handling datasets

# Loading dataset
dataset = pd.read_csv("cardata.csv")   # Read CSV file
print(dataset.head())                  # Display first 5 rows

# Price Category (target). Selling_Price is in lakhs
dataset['Price Category'] = np.select(
    [dataset['Selling_Price'] >= 8,
     (dataset['Selling_Price'] >= 3) & (dataset['Selling_Price'] < 8),
     dataset['Selling_Price'] < 3],
    ['Premium', 'Mid Range', 'Affordable'],
    default='Affordable'
)
print('\nPrice Category counts:')
print(dataset['Price Category'].value_counts())

# Encoding text columns into 0/1 columns (Car_Name dropped: 98 different names)
dataset = pd.get_dummies(
    dataset,
    columns=['Fuel_Type', 'Seller_Type', 'Transmission'],
    drop_first=True,
    dtype=int
)

# Selecting features (X) and target (y)
# Selling_Price is NOT a feature, because the category is made from it
features = [c for c in dataset.columns
            if c not in ['Car_Name', 'Selling_Price', 'Price Category']]
print('\nFeatures used:', features)

X = dataset[features].values
y = dataset['Price Category'].values

# Display shape of data
print('-'*80)
print(f'Shape of X is {X.shape}\nShape of y is {y.shape}')

# Splitting dataset into training and testing sets
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0, stratify=y
)

print('-'*80)
print(f"Length of X_train: {len(X_train)}\nLength of X_test: {len(X_test)}")
print(f"Length of y_train: {len(y_train)}\nLength of y_test: {len(y_test)}")


# -----------------------------
# Feature Scaling
# -----------------------------
# Different features have different ranges:
#   Kms_Driven ~ 500 to 500,000      Owner ~ 0 to 3
# Large values dominate small values, so the model becomes biased.
# Standardization: Z = (X - Mean) / Standard Deviation
# After scaling: Mean = 0, Standard deviation = 1
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()

# fit() learns mean and std of each column, transform() scales using them
X_train = sc.fit_transform(X_train)

# Transform test data (important: do NOT fit again)
X_test = sc.transform(X_test)


from sklearn.metrics import accuracy_score
results = {}


# ============================================================
# 1. Support Vector Machine (SVM)
# ============================================================
# SVM finds the best boundary that maximizes the margin between classes.
from sklearn.svm import SVC
classifier = SVC()
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['1. SVM'] = accuracy_score(y_test, y_pred)


# ============================================================
# 2. Logistic Regression
# ============================================================
# Predicts probability of each class and picks the most likely one.
from sklearn.linear_model import LogisticRegression
classifier = LogisticRegression(max_iter=1000)
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['2. Logistic Regression'] = accuracy_score(y_test, y_pred)


# ============================================================
# 3. Naive Bayes
# ============================================================
# Assumes features are independent and uses probability to pick the class.
from sklearn.naive_bayes import GaussianNB
classifier = GaussianNB()
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['3. Naive Bayes'] = accuracy_score(y_test, y_pred)


# ============================================================
# 4. Decision Tree Classifier
# ============================================================
# Splits data into branches based on feature values, like a flowchart.
from sklearn.tree import DecisionTreeClassifier
classifier = DecisionTreeClassifier(random_state=0)
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['4. Decision Tree'] = accuracy_score(y_test, y_pred)


# ============================================================
# 5. Random Forest Classifier
# ============================================================
# Builds many decision trees and combines their votes.
from sklearn.ensemble import RandomForestClassifier
classifier = RandomForestClassifier(random_state=0)
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['5. Random Forest'] = accuracy_score(y_test, y_pred)


# ============================================================
# 6. K-Nearest Neighbors (KNN)
# ============================================================
# Looks at the K most similar cars and takes the majority class.
from sklearn.neighbors import KNeighborsClassifier
classifier = KNeighborsClassifier(n_neighbors=5)
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['6. KNN'] = accuracy_score(y_test, y_pred)


# ============================================================
# 7. Gradient Boosting Classifier
# ============================================================
# Builds trees one after another, each fixing the mistakes of the previous.
from sklearn.ensemble import GradientBoostingClassifier
classifier = GradientBoostingClassifier(random_state=0)
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['7. Gradient Boosting'] = accuracy_score(y_test, y_pred)


# ============================================================
# 8. AdaBoost Classifier
# ============================================================
# Builds many small trees one after another, giving more weight to the cars
# that earlier trees got wrong, so later trees focus on the hard cases.
from sklearn.ensemble import AdaBoostClassifier
classifier = AdaBoostClassifier(random_state=0)
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['8. AdaBoost'] = accuracy_score(y_test, y_pred)


# ============================================================
# 9. Linear Discriminant Analysis (LDA)
# ============================================================
# Finds the straight-line combination of features that separates the classes
# best (maximum gap between classes, minimum spread inside each class).
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
classifier = LinearDiscriminantAnalysis()
print(classifier)

classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)
print("{:.0%}".format(accuracy_score(y_test, y_pred)))
results['9. LDA'] = accuracy_score(y_test, y_pred)


# ============================================================
# Final comparison
# ============================================================
print('\n' + '='*13 + ' MODEL COMPARISON (Accuracy) ' + '='*13)
for name, score in sorted(results.items(), key=lambda x: x[1], reverse=True):
    print(f"{name:<25}: {score:.2%}")
print("\nBest Model:", max(results, key=results.get))
