
import streamlit as st
from backend import predict_emotion

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Human Emotion Detection",
    page_icon="😊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #17243b);
    color: white;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(120deg, #6541c1, #2876c7);
    padding: 35px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 28px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 8px;
}

.hero p {
    color: #eeeeff;
    font-size: 17px;
}

.result-card {
    background: #202e45;
    border: 1px solid #405475;
    padding: 28px;
    border-radius: 18px;
    text-align: center;
    margin-top: 20px;
}

.result-card h2 {
    font-size: 34px;
    margin: 10px;
}

.info-card {
    background: #202e45;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #405475;
    height: 100%;
}

.stButton > button {
    background: linear-gradient(90deg, #7653d6, #2876c7);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    border: 1px solid white;
    color: white;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------------- EMOTION DETAILS ----------------
emotion_details = {
    "joy": ("😊", "Joy", "Positive and happy expression"),
    "sadness": ("😢", "Sadness", "Sad or unhappy expression"),
    "anger": ("😠", "Anger", "Angry or frustrated expression"),
    "fear": ("😨", "Fear", "Worried or fearful expression"),
    "love": ("❤️", "Love", "Affectionate or caring expression"),
    "surprise": ("😲", "Surprise", "Unexpected or surprising expression")
}

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("🧠 Emotion AI")
    st.markdown("---")
    st.subheader("About this project")
    st.write(
        "This application uses Natural Language Processing "
        "and Machine Learning to classify emotions expressed in text."
    )

    st.markdown("---")
    st.subheader("Technology")
    st.write("🐍 Python")
    st.write("📝 NLP")
    st.write("📊 TF-IDF")
    st.write("🤖 Logistic Regression")
    st.write("🌐 Streamlit")

    st.markdown("---")
    st.caption("BSc Data Science Project")

# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <h1>😊 Human Emotion Detection</h1>
    <p>Understand the emotion expressed in text using NLP and Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# ---------------- INTRODUCTION ----------------
st.markdown("## ✨ Analyze Your Text")
st.write("Enter a sentence below and let the machine learning model predict its emotion.")

# ---------------- SAMPLE TEXT ----------------
examples = {
    "Joy": "I am so happy because I achieved my dream.",
    "Sadness": "I feel lonely and sad today.",
    "Anger": "I am frustrated because nothing is working.",
    "Fear": "I am worried about my upcoming exam.",
    "Love": "I love spending time with my family.",
    "Surprise": "Wow, I never expected this amazing gift!"
}

selected_example = st.selectbox(
    "Try a sample sentence",
    ["Choose an example"] + list(examples.keys())
)

if st.button("Load Sample Text"):
    if selected_example != "Choose an example":
        st.session_state["emotion_input"] = examples[selected_example]

# ---------------- INPUT AREA ----------------
user_text = st.text_area(
    "Enter your text:",
    height=150,
    placeholder="Example: I am very happy today...",
    key="emotion_input"
)

predict_button = st.button("🔍 Predict Emotion")

# ---------------- PREDICTION ----------------
if predict_button:

    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            with st.spinner("Analyzing your text..."):
                result = predict_emotion(user_text)

            emotion = result["emotion"].lower()
            confidence = result["confidence"]

            emoji, emotion_name, description = emotion_details.get(
                emotion,
                ("🤔", emotion.title(), "Predicted text category")
            )

            st.markdown("---")
            st.markdown("## 🎯 Prediction Result")

            st.markdown(f"""
            <div class="result-card">
                <div style="font-size:65px">{emoji}</div>
                <h2>{emotion_name.upper()}</h2>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("### 📊 Model Score")
            st.metric("Estimated model probability", f"{confidence:.2f}%")
            st.progress(max(0.0, min(float(confidence) / 100, 1.0)))

            with st.expander("View text processing details"):
                st.write("**Original text:**")
                st.write(result["original_text"])

                st.write("**Cleaned text:**")
                st.write(result["cleaned_text"])

            st.success("Prediction completed successfully!")

        except Exception as e:
            st.error(f"Prediction error: {e}")

# ---------------- EMOTION CATEGORIES ----------------
st.markdown("---")
st.markdown("## 🎭 Six Emotion Categories")

cols = st.columns(3)

categories = [
    ("😊", "Joy"),
    ("😢", "Sadness"),
    ("😠", "Anger"),
    ("😨", "Fear"),
    ("❤️", "Love"),
    ("😲", "Surprise")
]

for i, (emoji, name) in enumerate(categories):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="info-card">
            <h2>{emoji} {name}</h2>
        </div>
        """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<center>Developed using Python, NLP and Machine Learning</center>",
    unsafe_allow_html=True
)

st.caption(
    "Disclaimer: This model predicts text categories. "
    "It cannot determine a person's actual emotional or mental state."
)
