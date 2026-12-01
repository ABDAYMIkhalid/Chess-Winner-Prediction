# Chess Winner Prediction

A Streamlit app that predicts whether White, Black, or a draw is the likely result of a chess game. The prediction uses player ratings, whether the game is rated, and the time control.

## Run the app

Requires Python and pip.

```bash
git clone https://github.com/ABDAYMIkhalid/Chess-Winner-Prediction.git
cd Chess-Winner-Prediction

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app/app.py
```

Streamlit prints a local URL to open in your browser. The app loads the trained model from `models/chess_winner_knn.pkl`.

## Using the app

Enter White's and Black's ratings, select whether the game is rated, and choose a time control. Select **Predict Winner** to see the predicted outcome and the model's probabilities for each result.

## Model and data

The saved model is a scikit-learn K-nearest neighbors pipeline. It preprocesses numeric, boolean, and categorical features and predicts one of three classes: `white`, `black`, or `draw`. The app calculates the rating difference from the two ratings before making a prediction.

The raw game data is in `data/raw/games.csv`. The notebooks document data exploration, preprocessing, train/test splitting, model training, and deployment. To retrain or change the model, work through the notebooks in order and update the saved model artifact.

Predictions are estimates based on the model and its training data; they are not guarantees of a game's result.

## Project structure

```text
app/          Streamlit application
data/raw/     Raw chess games dataset
models/       Trained model artifact
notebooks/    Exploration, preparation, training, and deployment workflow
reports/      Figures and results
src/          Source-code package
```
