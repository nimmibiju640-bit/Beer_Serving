import pandas as pd
import streamlit as st
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


@st.cache_data
def load_data():
    candidates = [
        Path(__file__).resolve().parent / "beer-servings.csv",
        Path(__file__).resolve().parent / "beer-servings.csv.csv",
        Path(r"C:/Users/Nimmibiju/Downloads/beer-servings.csv.csv"),
    ]
    for path in candidates:
        if path.exists():
            df = pd.read_csv(path)
            break
    else:
        raise FileNotFoundError("Dataset not found. Please place beer-servings.csv in the app folder.")

    for col in ["beer_servings", "spirit_servings", "wine_servings", "total_litres_of_pure_alcohol"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["total_litres_of_pure_alcohol"]).copy()
    return df


@st.cache_resource
def train_model():
    df = load_data()
    feature_columns = ["country", "beer_servings", "spirit_servings", "wine_servings", "continent"]
    X = df[feature_columns]
    y = df["total_litres_of_pure_alcohol"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    numeric_features = ["beer_servings", "spirit_servings", "wine_servings"]
    categorical_features = ["country", "continent"]

    numeric_transformer = Pipeline(steps=[("imputer", SimpleImputer(strategy="median"))])
    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features),
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("regressor", RandomForestRegressor(n_estimators=250, random_state=42, n_jobs=-1)),
        ]
    )

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    score = r2_score(y_test, predictions)
    return model, score


st.set_page_config(page_title="Beer Servings Predictor", page_icon="🍺", layout="centered")
st.title("Beer Servings Alcohol Regression App")
st.write("This app trains a regression model on the beer servings dataset and predicts the total litres of pure alcohol.")
st.image("welcome.svg", use_container_width=True)

model, score = train_model()

with st.sidebar:
    st.header("Model Summary")
    st.metric("R² Score", f"{score:.3f}")
    st.caption("The model uses beer, spirit, wine, country, and continent to estimate pure alcohol.")

st.subheader("Enter a new data point")
with st.form("prediction_form"):
    country = st.text_input("Country", value="India")
    beer_servings = st.number_input("Beer servings", min_value=0, max_value=1000, value=120)
    spirit_servings = st.number_input("Spirit servings", min_value=0, max_value=1000, value=50)
    wine_servings = st.number_input("Wine servings", min_value=0, max_value=1000, value=20)
    continent = st.selectbox(
        "Continent",
        ["Africa", "Asia", "Europe", "North America", "South America", "Oceania"],
    )

    submitted = st.form_submit_button("Predict")

if submitted:
    input_df = pd.DataFrame(
        [
            {
                "country": country,
                "beer_servings": beer_servings,
                "spirit_servings": spirit_servings,
                "wine_servings": wine_servings,
                "continent": continent,
            }
        ]
    )
    prediction = model.predict(input_df)[0]
    st.success(f"Predicted total litres of pure alcohol: {prediction:.2f}")
