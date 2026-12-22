
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Indian Crop Yield Prediction",
    page_icon="🌾",
    layout="centered"
)

st.title("🌾 Indian Crop Yield Prediction")
st.write("Machine Learning Based Crop Yield Prediction for India")

# Project folder
BASE_DIR = Path(__file__).parent

# Find dataset file
dataset_files = list(BASE_DIR.glob("crop_yield_dataset*"))

if not dataset_files:
    st.error("Dataset file not found in project folder.")
    st.stop()

DATA_PATH = dataset_files[0]

# Load dataset
try:
    df = pd.read_csv(DATA_PATH)
except Exception as e:
    st.error(f"Could not read dataset: {e}")
    st.stop()

# Load trained model
MODEL_PATH = BASE_DIR / "crop_yield_model.pkl"

if not MODEL_PATH.exists():
    st.error("Trained model file not found.")
    st.stop()

model = joblib.load(MODEL_PATH)

# Filter only India
india_df = df[
    df["Area"].astype(str).str.strip().str.lower() == "india"
].copy()

if india_df.empty:
    st.error("India records not found in dataset.")
    st.stop()

# Indian crop options
crops = sorted(india_df["Item"].dropna().unique())

# Available years
years = sorted(india_df["Year"].dropna().astype(int).unique())

st.divider()

st.subheader("Enter Agricultural Details")

st.info("Country: India 🇮🇳")

# Crop selection
item = st.selectbox(
    "Select Indian Crop",
    crops
)

# Year selection
year = st.selectbox(
    "Select Year",
    years
)

# Rainfall
rainfall = st.number_input(
    "Average Rainfall (mm/year)",
    min_value=0.0,
    value=1000.0
)

# Pesticides
pesticides = st.number_input(
    "Pesticides (tonnes)",
    min_value=0.0,
    value=100.0
)

# Temperature
temperature = st.number_input(
    "Average Temperature (°C)",
    value=25.0
)

st.divider()

  
# Prediction
if st.button("Predict Crop Yield",
  type="primary", key="predict_crop_button"):

    # Prepare input data
    input_data = pd.DataFrame({
        "area": ["India"],
        "item": [item],
        "year": [year],
        "average_rainfall_mm_per_year": [rainfall],
        "pesticides_tonnes": [pesticides],
        "avg_temp": [temperature]
    })

    # Apply One-Hot Encoding
    input_encoded = pd.get_dummies(
        input_data,
        columns=["area", "item"]
    )

    # Match the exact columns used during model training
    input_encoded = input_encoded.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    # Predict
    try:
        prediction = model.predict(input_encoded)

        st.success("Prediction completed successfully!")

        st.subheader("🌾 Indian Crop Yield Prediction")

        st.metric(
            label="Predicted Crop Yield",
            value=f"{prediction[0]:,.2f}"
        )

    except Exception as e:
        st.error(f"Prediction error: {e}")

