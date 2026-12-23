# 🇮🇳 India Crop Yield Prediction

## 📌 Project Overview

India Crop Yield Prediction is a Machine Learning project developed to predict crop yield based on agricultural and environmental factors.

The project uses historical Indian agricultural data and a Linear Regression model to estimate crop yield. An interactive web application is developed using Streamlit, allowing users to select a crop and enter relevant input values to obtain predictions.

## 🎯 Project Objectives

- Analyze historical Indian crop data.
- Understand crop-wise and year-wise trends.
- Explore relationships between crop yield and environmental factors.
- Build a Machine Learning model for crop yield prediction.
- Deploy an interactive prediction application using Streamlit.

## 📂 Dataset Overview

- Geographic scope: India
- Total records used for EDA: 448
- Number of crop types: 8
- Year range: 1961–2016

**Important Features:**
- Area
- Item (Crop Name)
- Year
- Value (Target Variable)
- Average Rainfall
- Pesticides Used
- Average Temperature

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Git and GitHub

## 🔍 Exploratory Data Analysis (EDA)

EDA was performed using Python to understand the dataset and identify important patterns.

**Five major analyses:**

1. Crop-wise Average Value Analysis
2. Year-wise Average Value Trends
3. Rainfall vs Crop Yield
4. Temperature vs Crop Yield
5. Pesticides vs Crop Yield

### Key Findings

- Total Indian records analyzed: 448.
- Cassava recorded the highest average Value among the analyzed crops.
- Sorghum recorded the lowest average Value.
- Average recorded Value increased approximately 148.16% between 1961 and 2016.
- Rainfall correlation: -0.036.
- Temperature correlation: +0.162.
- Pesticide correlation: -0.049.

These correlation values indicate weak individual linear relationships with the target variable.

## 🤖 Machine Learning Model

- Algorithm: Linear Regression
- Library: Scikit-learn
- Model serialization: Joblib
- Target variable: Value

The trained model is saved as a `.pkl` file and loaded into the Streamlit application for prediction.

## 🌐 Deployment

The project is deployed using **Streamlit Community Cloud**.

Users can:
- Select an Indian crop.
- Enter the required agricultural and environmental inputs.
- Generate a crop yield prediction.
- View the prediction through an interactive interface.

🔗 **Live Application:** [Add Your Streamlit Deployment URL Here]

## 📁 Project Structure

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

## ⚙️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Greeshmaarekanti/India_crop_yield_prediction.git
```

### 2. Navigate to the project folder

```bash
cd India_crop_yield_prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
URL: https://india-crop-yield-prediction.streamlit.app/
```

## 🚀 Future Enhancements

- Experiment with Random Forest and other regression algorithms.
- Improve model performance through feature engineering and hyperparameter tuning.
- Add more agricultural and soil-related features.
- Improve prediction accuracy through model comparison.
- Develop an interactive dashboard for deeper agricultural insights.

## 👩‍💻 Author

**Greeshma Arekanti**

GitHub: [Greeshmaarekanti](https://github.com/Greeshmaarekanti)

Project: India Crop Yield Prediction

---

*This project was developed as part of my Machine Learning and Data Analytics internship journey.*
