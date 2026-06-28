import pandas as pd
from joblib import dump
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA_URL = "https://raw.githubusercontent.com/fivethirtyeight/data/master/alcohol-consumption/drinks.csv"
MODEL_PATH = "beer_alcohol_regression.joblib"


def main():
    df = pd.read_csv(DATA_URL)
    features = ["beer_servings", "spirit_servings", "wine_servings"]
    target = "total_litres_of_pure_alcohol"
    X = df[features]
    y = df[target]

    model = make_pipeline(StandardScaler(), LinearRegression())
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model.fit(X_train, y_train)
    dump(model, MODEL_PATH)
    print(f"Trained linear regression model and saved to {MODEL_PATH}")


if __name__ == "__main__":
    main()
