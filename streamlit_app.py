import os

import pandas as pd
import streamlit as st
from joblib import dump, load
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA_URL = "https://raw.githubusercontent.com/fivethirtyeight/data/master/alcohol-consumption/drinks.csv"
MODEL_PATH = "beer_alcohol_regression.joblib"
WELCOME_IMAGE = "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5d/Three_Beers_Taproom.jpg/640px-Three_Beers_Taproom.jpg"

st.set_page_config(page_title="Beer Alcohol Predictor", page_icon="🍺", layout="centered")

st.title("Beer Servings Alcohol Regression")
st.image(WELCOME_IMAGE, caption="Predict total liters of pure alcohol from beer, spirit, and wine servings.", use_column_width=True)
st.write("Use the sliders and country sample selector to estimate `total_litres_of_pure_alcohol` from beer servings data.")

@st.cache_data(ttl=86400)
def load_data():
    df = pd.read_csv(DATA_URL)
    df = df.rename(columns=lambda c: c.strip())
    features = ["beer_servings", "spirit_servings", "wine_servings"]
    target = "total_litres_of_pure_alcohol"
    return df, features, target

@st.cache_resource
def train_model():
    df, features, target = load_data()
    X = df[features]
    y = df[target]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    if os.path.exists(MODEL_PATH):
        pipeline = load(MODEL_PATH)
    else:
        pipeline = make_pipeline(StandardScaler(), LinearRegression())
        pipeline.fit(X_train, y_train)
        dump(pipeline, MODEL_PATH)

    preds = pipeline.predict(X_test)
    return pipeline, X_train, X_test, y_train, y_test, preds

@st.cache_data
def get_default_values(df):
    return {
        "beer_servings": int(df["beer_servings"].median()),
        "spirit_servings": int(df["spirit_servings"].median()),
        "wine_servings": int(df["wine_servings"].median()),
    }


df, features, target = load_data()
model, X_train, X_test, y_train, y_test, preds = train_model()
rmse = ((preds - y_test) ** 2).mean() ** 0.5
r2 = model.score(X_test, y_test)

with st.sidebar:
    st.header("Input beer servings")
    country_options = ["Global median"] + sorted(df["country"].tolist())
    selected_country = st.selectbox("Sample country", country_options)
    defaults = get_default_values(df)

    if selected_country != "Global median":
        sample = df[df["country"] == selected_country].iloc[0]
        defaults = {
            "beer_servings": int(sample["beer_servings"]),
            "spirit_servings": int(sample["spirit_servings"]),
            "wine_servings": int(sample["wine_servings"]),
        }

    beer_servings = st.number_input("Beer servings", min_value=0, max_value=500, value=defaults["beer_servings"], step=1)
    spirit_servings = st.number_input("Spirit servings", min_value=0, max_value=500, value=defaults["spirit_servings"], step=1)
    wine_servings = st.number_input("Wine servings", min_value=0, max_value=500, value=defaults["wine_servings"], step=1)

input_data = pd.DataFrame([
    {"beer_servings": beer_servings, "spirit_servings": spirit_servings, "wine_servings": wine_servings}
])

prediction = model.predict(input_data)[0]

st.subheader("Prediction result")
st.metric(label="Predicted total liters of pure alcohol", value=f"{prediction:.2f}")

st.markdown("---")

st.subheader("Model performance")
col1, col2 = st.columns(2)
col1.metric("R² score", f"{r2:.3f}")
col2.metric("RMSE", f"{rmse:.3f}")

st.subheader("Training data sample")
st.dataframe(df.head(10))

st.subheader("How it works")
st.write(
    "The model is trained using the Fivethirtyeight beer consumption dataset. "
    "It learns how beer servings, spirit servings, and wine servings contribute to the total liters of pure alcohol consumed per person." 
)

st.write("If you change the serving values in the sidebar, the predicted total alcohol value updates instantly.")
