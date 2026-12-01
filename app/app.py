import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ------------------------------------------------------------------
# Model loading (unchanged logic)
# ------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "chess_winner_knn.pkl"

st.set_page_config(
    page_title="Chess Winner Prediction",
    page_icon="♞",
    layout="wide",
    initial_sidebar_state="expanded",
)

try:
    model = joblib.load(MODEL_PATH)
except Exception:
    st.error(
        f"Model file not found: `{MODEL_PATH}`\n\n"
        "Keep this app in its original folder — it expects the trained "
        "pipeline at `../models/chess_winner_knn.pkl`."
    )
    st.stop()

# ------------------------------------------------------------------
# Theme — same identity as the presentation (Manim palette on black)
# ------------------------------------------------------------------
st.markdown(
    """
    <style>
      .stApp {
        background:
          radial-gradient(900px 500px at 15% 0%, rgba(88,196,221,.10), transparent 60%),
          radial-gradient(900px 500px at 90% 100%, rgba(240,172,95,.10), transparent 60%),
          #05070C;
        color: #E8ECF7;
      }
      .stApp::before {
        content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 0;
        background-image: repeating-conic-gradient(rgba(255,255,255,.022) 0% 25%, transparent 0% 50%);
        background-size: 96px 96px;
      }
      .block-container { position: relative; z-index: 1; max-width: 1150px; padding-top: 2.2rem; }
      h1, h2, h3 { font-family: Georgia, 'Times New Roman', serif !important; color: #F3F5F8 !important; }

      .hero { text-align: center; padding: 1.4rem 0 .4rem 0; }
      .hero .knight { font-size: 64px; color: #F0AC5F; text-shadow: 0 0 34px rgba(240,172,95,.45); }
      .hero h1 { font-size: 46px; margin: .2rem 0 .1rem 0; letter-spacing: .5px; }
      .hero p { color: #9AA3B8; font-size: 17px; font-style: italic; margin: 0; }
      .gold-rule { height: 2px; width: 220px; margin: 18px auto 6px auto;
        background: linear-gradient(90deg, transparent, #F0AC5F, transparent); }

      .card { background: rgba(255,255,255,.035); border: 1px solid rgba(255,255,255,.09);
        border-radius: 16px; padding: 22px 24px; }
      .card h3 { margin-top: 0; font-size: 22px; }
      .card .hint { color: #9AA3B8; font-size: 13.5px; margin-top: -6px; }

      div[data-testid="stMetric"] { background: rgba(255,255,255,.04);
        border: 1px solid rgba(255,255,255,.09); border-radius: 14px; padding: 12px 16px; }
      div[data-testid="stMetricLabel"] { color: #9AA3B8 !important; }
      div[data-testid="stMetricValue"] { color: #F3F5F8 !important; font-family: Georgia, serif; }

      .stButton > button { background: #F0AC5F !important; color: #0A0A0A !important;
        font-weight: 700 !important; font-size: 17px !important; border: none !important;
        border-radius: 12px !important; padding: .65rem 1rem !important;
        box-shadow: 0 6px 24px rgba(240,172,95,.25); }
      .stButton > button:hover { background: #F5BC77 !important; }

      .result { border-radius: 16px; padding: 26px 28px; text-align: center; margin: 6px 0 4px 0; }
      .result .big { font-family: Georgia, serif; font-size: 38px; font-weight: 700; }
      .result .sub { font-size: 15px; opacity: .85; margin-top: 4px; }
      .result.white { background: linear-gradient(135deg, #F5F7FC, #D9DEEA); color: #10131A; }
      .result.black { background: linear-gradient(135deg, #141A28, #0B0F18); color: #E8ECF7;
        border: 1px solid #58C4DD; box-shadow: 0 0 30px rgba(88,196,221,.18) inset; }
      .result.draw  { background: linear-gradient(135deg, #0D201B, #08130F); color: #DFF7EF;
        border: 1px solid #5CD0B3; box-shadow: 0 0 30px rgba(92,208,179,.15) inset; }

      .prow { margin: 12px 0; }
      .prow .plab { display: flex; justify-content: space-between; font-size: 15px; margin-bottom: 5px; }
      .prow .track { height: 14px; border-radius: 8px; background: rgba(255,255,255,.08); overflow: hidden; }
      .prow .fill { height: 100%; border-radius: 8px; transition: width .8s ease; }
      .winner-tag { color: #F0AC5F; font-weight: 700; font-size: 13px; margin-left: 8px; }

      section[data-testid="stSidebar"] { background: #090D16; border-right: 1px solid rgba(255,255,255,.07); }
      .side-note { color: #9AA3B8; font-size: 13.5px; line-height: 1.55; }
      .footer { text-align: center; color: #5C6579; font-size: 13px; margin-top: 28px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# Sidebar — about the model (honest, from the actual project results)
# ------------------------------------------------------------------
with st.sidebar:
    st.markdown("## ♞ About the model")
    st.markdown(
        """
        <div class="side-note">
        <b style="color:#F0AC5F">Algorithm</b> — KNN (k = 15, distance-weighted)<br>
        <b style="color:#F0AC5F">Chosen for</b> — best F1-macro on the test set: <b>45.92%</b><br>
        <b style="color:#F0AC5F">Trained on</b> — 19,629 Lichess games (Kaggle)<br>
        <b style="color:#F0AC5F">Inputs</b> — only what is known <i>before</i> the first move
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown(
        """
        <div class="side-note">
        ⚠️ <b>Honest note:</b> draws are only 4.7% of the games, so the model
        rarely predicts them. Treat the prediction as a signal, not a certainty.
        </div>
        """,
        unsafe_allow_html=True,
    )

# ------------------------------------------------------------------
# Header
# ------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
      <div class="knight">♞</div>
      <h1>Chess Winner Prediction</h1>
      <p>Who wins — before the first move is even played?</p>
      <div class="gold-rule"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# Inputs
# ------------------------------------------------------------------
left, right = st.columns([1.15, 1], gap="large")

with left:
    st.markdown('<div class="card"><h3>⚔️ The matchup</h3>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        white_rating = st.number_input(
            "♔ White Rating", min_value=500, max_value=3000, value=1800, step=10
        )
    with col2:
        black_rating = st.number_input(
            "♚ Black Rating", min_value=500, max_value=3000, value=1600, step=10
        )
    rated = st.selectbox(
        "Game Type",
        options=[True, False],
        format_func=lambda x: "🏆 Rated" if x else "🎲 Casual",
    )
    increment_code = st.selectbox(
        "Time Control",
        options=["10+0", "5+0", "3+0", "15+10", "10+5", "5+3"],
    )
    st.markdown("</div>", unsafe_allow_html=True)

rating_difference = white_rating - black_rating

with right:
    st.markdown('<div class="card"><h3>📊 Rating balance</h3>', unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("♔ White", f"{white_rating}")
    m2.metric("Difference", f"{rating_difference:+d}")
    m3.metric("♚ Black", f"{black_rating}")
    if rating_difference > 0:
        st.markdown(
            f"<p class='hint'>White starts with a <b style='color:#5CD0B3'>+{rating_difference}</b> "
            "rating edge — historically, that matters… but it decides nothing alone.</p>",
            unsafe_allow_html=True,
        )
    elif rating_difference < 0:
        st.markdown(
            f"<p class='hint'>Black starts with a <b style='color:#58C4DD'>+{-rating_difference}</b> "
            "rating edge — historically, that matters… but it decides nothing alone.</p>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            "<p class='hint'>Perfectly balanced ratings — the model must rely on the other signals.</p>",
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

st.write("")
predict_clicked = st.button("🔮  Predict Winner", type="primary", use_container_width=True)

# ------------------------------------------------------------------
# Prediction (unchanged logic, new presentation)
# ------------------------------------------------------------------
if predict_clicked:
    new_game = pd.DataFrame({
        "white_rating": [white_rating],
        "black_rating": [black_rating],
        "rating_difference": [rating_difference],
        "rated": [rated],
        "increment_code": [increment_code],
    })

    prediction = model.predict(new_game)[0]
    probabilities = model.predict_proba(new_game)[0]
    proba = dict(zip(model.classes_, probabilities))

    labels = {
        "white": ("♔", "White is predicted to win", "The rating signal favours the first move's side."),
        "black": ("♚", "Black is predicted to win", "The rating signal favours the second move's side."),
        "draw": ("🤝", "A draw is predicted", "Rare and bold — draws are only 4.7% of the training games."),
    }
    icon, headline, sub = labels.get(
        prediction, ("♟️", str(prediction), "")
    )

    st.markdown(
        f"""
        <div class="result {prediction}">
          <div class="big">{icon}&nbsp; {headline}</div>
          <div class="sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### Prediction probabilities")
    colors = {"white": "#E8ECF7", "black": "#58C4DD", "draw": "#5CD0B3"}
    names = {"white": "♔ White wins", "black": "♚ Black wins", "draw": "🤝 Draw"}
    for cls in sorted(proba, key=proba.get, reverse=True):
        pct = proba[cls] * 100
        tag = '<span class="winner-tag">★ predicted</span>' if cls == prediction else ""
        st.markdown(
            f"""
            <div class="prow">
              <div class="plab"><span>{names.get(cls, cls)}{tag}</span><span><b>{pct:.1f}%</b></span></div>
              <div class="track"><div class="fill" style="width:{pct:.1f}%;background:{colors.get(cls, '#F0AC5F')}"></div></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ------------------------------------------------------------------
# Data & results — the information behind the model (real project data)
# ------------------------------------------------------------------
st.write("")
st.markdown("## 📚 The data behind the model")
tab_data, tab_models, tab_protocol = st.tabs(
    ["📊 Dataset", "🏆 Model results", "🧪 Protocol & limits"]
)

with tab_data:
    d1, d2, d3, d4 = st.columns(4)
    d1.metric("Games (cleaned)", "19,629")
    d2.metric("Training games", "15,703")
    d3.metric("Test games", "3,926")
    d4.metric("Input features", "5")
    st.markdown(
        "<p class='hint' style='color:#9AA3B8'>Source: <b>Chess Game Dataset (Lichess)</b> — "
        "<code>games.csv</code>, by datasnaek on Kaggle. Target: <code>winner</code>.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("#### How the games end")
    for name, pct, color in [
        ("♔ White wins", 49.9, "#E8ECF7"),
        ("♚ Black wins", 45.4, "#58C4DD"),
        ("🤝 Draw", 4.7, "#5CD0B3"),
    ]:
        st.markdown(
            f"""
            <div class="prow">
              <div class="plab"><span>{name}</span><span><b>{pct:.1f}%</b></span></div>
              <div class="track"><div class="fill" style="width:{pct}%;background:{color}"></div></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown(
        "#### The only 5 inputs — all known **before** the first move\n"
        "`white_rating` · `black_rating` · `rating_difference` (= white − black) · "
        "`rated` · `increment_code`\n\n"
        "Everything that happens *during* the game (`moves`, `turns`, `victory_status`, "
        "`opening_*`…) was **excluded on purpose** — using it would be data leakage."
    )

with tab_models:
    st.markdown("#### Test-set results — three metrics, three different winners ★")
    leaderboard = pd.DataFrame({
        "Model": [
            "Logistic Regression",
            "Logistic Regression (Balanced)",
            "KNN  ← this app",
            "Decision Tree",
        ],
        "Accuracy": ["63.55% ★", "51.86%", "61.26%", "61.13%"],
        "Balanced Accuracy": ["44.24%", "45.28% ★", "45.03%", "44.06%"],
        "F1-macro": ["43.17%", "42.32%", "45.92% ★", "44.11%"],
        "Best hyperparameters (CV F1-macro)": [
            "C = 0.01, lbfgs (41.90%)",
            "C = 0.1, class_weight = balanced (42.67%)",
            "k = 15, distance, euclidean (43.37%)",
            "entropy, depth 15 (42.99%)",
        ],
    })
    st.dataframe(leaderboard, hide_index=True, use_container_width=True)
    st.markdown(
        "No model wins everywhere — the gaps are modest. **KNN is used in this app** "
        "because it leads on F1-macro, the metric that treats all three classes equally."
    )
    st.markdown("#### 🎯 The draw problem")
    dr1, dr2, dr3 = st.columns(3)
    dr1.metric("Draws in the data", "4.7%")
    dr2.metric("Draws found — standard LR", "0 / 184")
    dr3.metric("Draws found — balanced LR", "55 / 184")
    st.markdown(
        "The standard logistic regression **never predicts a draw at all**. Class weighting "
        "fixes part of that (55/184, ≈ 29.9% recall) but fires **867 draw predictions** in "
        "total — many false alarms — and overall accuracy falls from 63.55% to 51.86%."
    )

with tab_protocol:
    st.markdown(
        """
        #### Evaluation protocol
        - **Split** — 80/20 stratified, `random_state = 42` (15,703 train / 3,926 test)
        - **Validation** — StratifiedKFold, 5 folds
        - **Tuning** — GridSearchCV, optimising **F1-macro**
        - **Preprocessing** — one leakage-safe pipeline: `StandardScaler` (ratings) +
          `OneHotEncoder(handle_unknown="ignore")` (rated, increment_code)

        #### Known limits
        - Draws stay hard to catch: only 4.7% of the data, and pre-game features carry little signal about them
        - `rating_difference` is derived from the two ratings — it may overweight rating,
          especially for a distance-based model like KNN (an ablation test is planned)
        - One dataset, one platform (Lichess) — no guarantee on other player pools
        """
    )

st.markdown(
    "<div class='footer'>Local demonstration app — KNN pipeline trained on Lichess games · "
    "Chess Winner Prediction, a Machine Learning project</div>",
    unsafe_allow_html=True,
)
