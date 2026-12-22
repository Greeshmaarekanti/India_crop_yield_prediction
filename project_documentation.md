# PROJECT DOCUMENTATION
# India Crop Yield Prediction Using Machine Learning

## 1. Introduction

Agriculture plays an important role in India's economy. Crop production is influenced by several factors, including rainfall, temperature, pesticide usage, crop type, and historical agricultural patterns.

The objective of this project is to analyze historical Indian agricultural data and develop a Machine Learning model that predicts crop yield based on selected input features.

An interactive application is developed using Streamlit to make the prediction process accessible to users.

## 2. Problem Statement

Farmers and agricultural stakeholders need information about crop production patterns to support agricultural planning.

Analyzing historical agricultural data can help identify patterns and relationships between environmental factors and crop production.

This project uses historical data and Machine Learning techniques to estimate the target value for selected Indian crops.

## 3. Project Objectives

1. Collect and analyze historical crop-related data.
2. Clean and prepare the dataset for analysis.
3. Perform Exploratory Data Analysis.
4. Identify crop-wise and year-wise patterns.
5. Study relationships between environmental variables and the target variable.
6. Train a Linear Regression model.
7. Save the trained model using Joblib.
8. Develop and deploy an interactive Streamlit application.

## 4. Dataset Description

The project uses historical agricultural data filtered for India.

### Dataset Summary

| Attribute | Description |
|---|---|
| Geographic scope | India |
| EDA records | 448 |
| Crop types | 8 |
| Year range | 1961–2016 |
| Target variable | Value |

### Important Features

| Feature | Description |
|---|---|
| Area | Country or geographical area |
| Item | Crop name |
| Year | Agricultural record year |
| Value | Target variable used for prediction |
| average_rainfall_mm_per_year | Average rainfall |
| pesticides_tonnes | Pesticide usage |
| avg_temp | Average temperature |

## 5. Data Preprocessing

Data preprocessing was performed before model development.

Main activities included:

- Loading the dataset using Pandas.
- Filtering records to include India.
- Checking missing values.
- Converting relevant numerical columns into numeric data types.
- Handling inconsistent and corrupted values.
- Preparing the required features and target variable for model training.

Missing values were evaluated during data cleaning. Their treatment was based on the requirements of the model and analysis.

## 6. Exploratory Data Analysis (EDA)

EDA was conducted using Pandas, Matplotlib, and Seaborn.

Five major analytical questions were explored.

### 6.1 Crop-wise Average Value

**Objective:** Identify which crop has the highest and lowest average recorded Value.

**Finding:**
- Highest: Cassava – 213,874.71
- Lowest: Sorghum – 7,204.11

### 6.2 Year-wise Average Value

**Objective:** Understand changes in average recorded Value over time.

**Finding:**
- First year: 1961
- Last year: 2016
- 1961 average: 33,021
- 2016 average: 81,946.25
- Approximate percentage increase: 148.16%

The trend shows an overall increase with fluctuations across the years.

### 6.3 Rainfall vs Crop Yield

**Objective:** Examine the relationship between average rainfall and the target variable.

**Correlation:** -0.036

**Finding:** The correlation indicates a very weak negative linear relationship.

### 6.4 Temperature vs Crop Yield

**Objective:** Understand whether average temperature has a linear relationship with the target variable.

**Correlation:** +0.162

**Finding:** The correlation indicates a weak positive linear relationship.

### 6.5 Pesticides vs Crop Yield

**Objective:** Analyze the relationship between pesticide usage and the target variable.

**Correlation:** -0.049

**Finding:** The correlation indicates a very weak negative linear relationship.

**EDA Conclusion:**

The analysis identified differences between crop types and changes over time. The individual linear correlations between rainfall, temperature, pesticide usage, and the target variable are weak.

Correlation does not establish causation.

## 7. Machine Learning Model Development

### Algorithm: Linear Regression

Linear Regression is a supervised Machine Learning algorithm used to predict continuous numerical values.

The model learns the relationship between the input features and the target variable.

**Model Development Steps:**

1. Select relevant input features.
2. Separate independent and dependent variables.
3. Prepare training and testing data.
4. Train the Linear Regression model.
5. Save the trained model using Joblib.

### Model Saving

The trained model is serialized and saved as:

`crop_yield_model.pkl`

Joblib is used to store the trained model so it can be loaded later without training the model again.

## 8. Streamlit Application Development

An interactive web application was developed using Streamlit.

### Application Workflow

1. User opens the application.
2. User selects an Indian crop.
3. User enters the required input values.
4. The application loads the saved Machine Learning model.
5. The model processes the input values.
6. The predicted result is displayed to the user.

The application provides a simple interface for generating crop predictions.

## 9. Deployment

The application was deployed using Streamlit Community Cloud.

### Deployment Components

- GitHub: Source code repository.
- Streamlit Community Cloud: Web application hosting.
- Joblib: Saved Machine Learning model.
- Streamlit: Interactive application interface.

The deployed application can be accessed through its public URL.

**Live Application URL:** Add your Streamlit deployment URL.

**GitHub Repository:** https://github.com/Greeshmaarekanti/India_crop_yield_prediction

## 10. Project Structure

```text
India_crop_yield_prediction/
│
├── app.py
├── EDA.py
├── crop_yield_model.pkl
├── crop_yield_dataset.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## 11. Challenges Faced

- Handling missing and inconsistent dataset values.
- Converting columns into suitable numerical formats.
- Understanding the relationship between input features and the target variable.
- Developing and testing the prediction model.
- Saving and loading the trained model using Joblib.
- Integrating the model with Streamlit.
- Deploying the application and managing project files through GitHub.

## 12. Limitations

- The model is based on historical data.
- The dataset contains limited crop and environmental information.
- Weak individual correlations do not necessarily indicate that a feature has no predictive value.
- Linear Regression may not capture complex non-linear agricultural relationships.
- Predictions should be interpreted as estimates, not guaranteed agricultural outcomes.

## 13. Future Enhancements

- Compare multiple Machine Learning algorithms.
- Perform hyperparameter tuning.
- Add soil type, irrigation, and fertilizer information.
- Improve model evaluation and prediction performance.
- Develop more detailed visual analytics.
- Explore advanced models for better prediction.

## 14. Conclusion

The India Crop Yield Prediction project demonstrates the application of Data Analytics and Machine Learning in agriculture.

The project includes data preprocessing, Exploratory Data Analysis, Linear Regression model development, model serialization using Joblib, and deployment through Streamlit.

It provides an interactive platform to explore crop-related inputs and generate predictions for Indian crops.

This project helped develop practical knowledge of Python, Data Analysis, Machine Learning, model deployment, and GitHub project management.

## 15. Technologies and Skills Demonstrated

- Python Programming
- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- Data Visualization
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Linear Regression
- Joblib
- Streamlit
- Git and GitHub
- Machine Learning Deployment

---

**Project Developed By:** Greeshma Arekanti

**Project Title:** India Crop Yield Prediction Using Machine Learning