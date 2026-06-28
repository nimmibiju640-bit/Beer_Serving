# Beer Alcohol Regression App

This Streamlit app predicts `total_litres_of_pure_alcohol` from beer servings data.

## Features
- Uses `beer_servings`, `spirit_servings`, and `wine_servings` as input.
- Trains a linear regression model on the Fivethirtyeight alcohol consumption dataset.
- Displays prediction, training dataset sample, and model performance metrics.

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deployment
1. Push this repository to GitHub.
2. Create a new Streamlit Cloud app and link it to the GitHub repository.
3. Use `streamlit_app.py` as the app entrypoint.

## Notes
- The app loads dataset from a public URL at runtime.
- If you want, run `python train_model.py` to train and save a model artifact locally.
