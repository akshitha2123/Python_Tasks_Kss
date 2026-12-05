Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

=== RESTART: C:\Users\admin\Python_Tasks_Kss\Scikit_Learn\Car_data\cardata.py ==
  Car_Name  Year  Selling_Price  ... Seller_Type Transmission  Owner
0     ritz  2014           3.35  ...      Dealer       Manual      0
1      sx4  2013           4.75  ...      Dealer       Manual      0
2     ciaz  2017           7.25  ...      Dealer       Manual      0
3  wagon r  2011           2.85  ...      Dealer       Manual      0
4    swift  2014           4.60  ...      Dealer       Manual      0

[5 rows x 9 columns]

Price Category counts:
Price Category
Affordable    131
Mid Range     124
Premium        46
Name: count, dtype: int64

Features used: ['Year', 'Present_Price', 'Kms_Driven', 'Owner', 'Fuel_Type_Diesel', 'Fuel_Type_Petrol', 'Seller_Type_Individual', 'Transmission_Manual']
--------------------------------------------------------------------------------
Shape of X is (301, 8)
Shape of y is (301,)
--------------------------------------------------------------------------------
Length of X_train: 240
Length of X_test: 61
Length of y_train: 240
Length of y_test: 61
SVC()

--------------------Accuracy Score on the Test set--------------------
82%
LogisticRegression(max_iter=1000)

--------------------Accuracy Score on the Test set--------------------
85%
GaussianNB()

--------------------Accuracy Score on the Test set--------------------
56%
DecisionTreeClassifier(random_state=0)

--------------------Accuracy Score on the Test set--------------------
93%
RandomForestClassifier(random_state=0)

--------------------Accuracy Score on the Test set--------------------
92%
KNeighborsClassifier()

--------------------Accuracy Score on the Test set--------------------
89%
GradientBoostingClassifier(random_state=0)

--------------------Accuracy Score on the Test set--------------------
93%
AdaBoostClassifier(random_state=0)

--------------------Accuracy Score on the Test set--------------------
84%
LinearDiscriminantAnalysis()

--------------------Accuracy Score on the Test set--------------------
85%

============= MODEL COMPARISON (Accuracy) =============
4. Decision Tree         : 93.44%
7. Gradient Boosting     : 93.44%
5. Random Forest         : 91.80%
6. KNN                   : 88.52%
2. Logistic Regression   : 85.25%
9. LDA                   : 85.25%
8. AdaBoost              : 83.61%
1. SVM                   : 81.97%
3. Naive Bayes           : 55.74%

Best Model: 4. Decision Tree
