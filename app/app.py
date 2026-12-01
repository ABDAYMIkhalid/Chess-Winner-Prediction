
import streamlit as st
import pandas as pd
import joblib

# Load trained model
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "chess_winner_knn.pkl"

model = joblib.load(MODEL_PATH)
# Page configuration
st.set_page_config(
    page_title="Chess Winner Prediction",
    page_icon="♟️",
    layout="centered"
)

# Application title
st.title("♟️ Chess Winner Prediction")
st.write(
    "Predict the outcome of a chess game using Machine Learning."
)

st.divider()

# Match information
st.subheader("Enter Match Information")

col1, col2 = st.columns(2)

with col1:
    white_rating = st.number_input(
        "White Rating",
        min_value=500,
        max_value=3000,
        value=1800
    )

with col2:
    black_rating = st.number_input(
        "Black Rating",
        min_value=500,
        max_value=3000,
        value=1600
    )

rated = st.selectbox(
    "Game Type",
    options=[True, False],
    format_func=lambda x: "Rated" if x else "Casual"
)

increment_code = st.selectbox(
    "Time Control",
    options=["10+0", "5+0", "3+0", "15+10", "10+5", "5+3"]
)

st.divider()

# Prediction
if st.button("Predict Winner", type="primary", use_container_width=True):

    rating_difference = white_rating - black_rating

    new_game = pd.DataFrame({
        "white_rating": [white_rating],
        "black_rating": [black_rating],
        "rating_difference": [rating_difference],
        "rated": [rated],
        "increment_code": [increment_code]
    })

    prediction = model.predict(new_game)[0]
    probabilities = model.predict_proba(new_game)[0]

    st.subheader("Prediction Result")

    if prediction == "white":
        st.success("♔ White is predicted to win!")
    elif prediction == "black":
        st.success("♚ Black is predicted to win!")
    else:
        st.info("🤝 A draw is predicted!")

    st.subheader("Prediction Probabilities")

    results = pd.DataFrame({
        "Result": model.classes_,
        "Probability": probabilities
    })

    results["Probability (%)"] = (
        results["Probability"] * 100
    )

    st.bar_chart(
        results.set_index("Result")["Probability (%)"]
    )

    st.dataframe(
        results[["Result", "Probability (%)"]],
        hide_index=True,
        use_container_width=True
    )
