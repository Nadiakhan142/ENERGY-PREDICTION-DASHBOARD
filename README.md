
# AgriPak Farms – Low Yield Prediction

## 1. Project Overview

This project aims to identify agricultural fields
that are at risk of low crop yield before harvest.

The project uses Machine Learning classification
to predict low-yield risk.

## 2. Dataset Information

Dataset: crop_data.csv

Total records: 50,000

Total columns: 10

Target column: low_yield_risk

Target values:
- 0 = Normal yield risk
- 1 = Low yield risk

## 3. Project Structure

```text
internship/
│
├── data/
├── src/
│   ├── prepare_data.py
│   ├── train_model.py
│   └── leakage_check.py
│
├── notebooks/
├── reports/
├── models/
│
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

## 4. Data Cleaning Decisions

The dataset was inspected before cleaning.

Findings:
- 50,000 records were present.
- No missing values were found.
- No duplicate rows were found.
- Numerical columns were converted to numeric types.
- Extra spaces were removed from categorical values.
- The target column was validated as binary.

Missing-value handling:
- Rows with missing target labels are removed.
- Missing numerical feature values are imputed
  using the training median.
- Missing categorical feature values are imputed
  using the training mode.

Feature imputation is performed inside the
Machine Learning pipeline to prevent data leakage.

## 5. Train-Test Split

The dataset was divided using:

- Training data: 80%
- Testing data: 20%
- Random state: 42
- Stratification: Enabled

Files:
- train.csv
- test.csv

## 6. Baseline Model

Algorithm: Logistic Regression

Preprocessing:
- Median imputation for numerical features
- Most frequent imputation for categorical features
- StandardScaler for numerical features
- OneHotEncoder for categorical features

## 7. Evaluation Results

Accuracy: [Add actual result]

Precision: [Add actual result]

Recall: [Add actual result]

F1-score: [Add actual result]

## 8. Leakage Analysis

Correlation threshold: Absolute correlation > 0.90

The leakage analysis is performed using the
training dataset.

Each flagged feature must be manually investigated
to determine whether it is a genuine predictor
or a leakage feature.

Findings: [Add actual findings from leakage_report.csv]

## 9. How to Run the Project

Install dependencies:

pip install -r requirements.txt

Prepare and split data:

python src/prepare_data.py

Train baseline model:

python src/train_model.py

Perform leakage check:

python src/leakage_check.py

## 10. Future Improvements

- Improve model performance.
- Perform feature engineering.
- Compare different classification algorithms.
- Evaluate generalization on new agricultural data.


## Week 2 – Model Comparison

### Objective
Compare five machine learning algorithms for
low-yield risk prediction using Stratified
5-Fold Cross-Validation.

### Models Evaluated
1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Gradient Boosting
5. Support Vector Machine (SVM)

### Evaluation Metrics
- Accuracy
- Precision
- Recall
- F1-score

### Cross-Validation
Stratified 5-Fold Cross-Validation was applied
to the Week 1 training dataset.

The same Week 1 train-test split was retained.
The test set was not used during model selection.

### Results
See:
results/model_comparison.csv

### Selected Project Model
Selected Model: [Your model name]

### Justification
Recall was considered particularly important
because missing a field at risk of low yield
could result in financial losses for AgriPak Farms.

The selected model was evaluated using
cross-validation and independent test-set
performance.

### Conclusion
The model comparison helped identify a
suitable machine learning model for
low-yield risk prediction.

:::writing{variant="document" id="63821"}
# Energy Consumption Prediction Using Machine Learning

## Project Overview

This project focuses on predicting energy consumption in a steel industry using Machine Learning techniques.

The system analyzes industrial energy-related features and predicts energy consumption (`Usage_kWh`) using a trained Random Forest Regression model.

A Flask-based web dashboard is also developed to visualize energy consumption patterns and allow users to generate energy predictions through an interactive form.

## Objectives

- Analyze industrial energy consumption data.
- Perform data cleaning and preprocessing.
- Apply feature encoding and standardization.
- Implement Principal Component Analysis (PCA) for dimensionality reduction analysis.
- Train and compare multiple Machine Learning regression models.
- Select the best-performing model.
- Develop a Flask dashboard for energy prediction.
- Visualize model performance and feature importance.

## Dataset Information

**Dataset:** Steel Industry Energy Consumption Dataset

- Total Records: 35,040
- Original Input Features: 12
- Target Variable: `Usage_kWh`
- Problem Type: Regression

### Input Features

- Lagging_Current_Reactive.Power_kVarh
- Leading_Current_Reactive_Power_kVarh
- Lagging_Current_Power_Factor
- Leading_Current_Power_Factor
- NSM
- WeekStatus
- Day_of_week
- Load_Type
- hour
- month
- is_weekend
- Power Factor Ratio

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- PCA
- Random Forest Regressor
- Flask
- HTML
- CSS
- Joblib
- Jupyter Notebook
- Git and GitHub

## Machine Learning Workflow

1. Data Loading and Exploration
2. Data Cleaning and Preprocessing
3. Handling Numerical and Categorical Features
4. Feature Encoding using ColumnTransformer
5. Feature Scaling using StandardScaler
6. PCA Analysis
7. Model Training and Comparison
8. Random Forest Model Selection
9. Model Saving using Joblib
10. Flask Dashboard Development

## Model Information

The selected model is:

**Random Forest Regressor**

Target Variable: `Usage_kWh`

The original 12 input features are transformed into 21 processed features through preprocessing and categorical encoding.

The fitted preprocessing and scaling objects are saved separately and reused during prediction.

PCA is also explored for dimensionality reduction analysis.

## Flask Dashboard Features

The web dashboard provides:

### 1. Data Visualization

- Actual vs Predicted Energy Consumption
- Energy Consumption Distribution
- Random Forest Feature Importance

### 2. Energy Prediction

Users can enter energy-related input values through an interactive form.

The Flask application processes the input using the saved preprocessing objects and trained model to generate predicted energy consumption in kWh.

## Project Structure

```text
internship/
│
├── data/
│   └── energy/
│
├── models/
│   ├── energy_model.pkl
│   ├── preprocessor.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── pca.ipynb
│
├── reports/
│
├── src/
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   ├── actual_vs_predicted.png
│   ├── energy_distribution.png
│   └── feature_importance.png
│
├── app.py
├── requirements.txt
├── README.md
└── LICENSE
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder

```bash
cd internship
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Flask Application

```bash
python app.py
```

### 5. Open Dashboard

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

## Expected Output

The application provides an interactive dashboard where users can:

- Explore energy consumption visualizations.
- Understand model predictions.
- View important input features.
- Enter energy-related values.
- Receive predicted energy consumption in kWh.

## Future Improvements

- Improve prediction accuracy through hyperparameter tuning.
- Add additional regression models.
- Enhance dashboard design and responsiveness.
- Implement interactive charts.
- Deploy the Flask application online.

## Author

**Nadia Khan**

