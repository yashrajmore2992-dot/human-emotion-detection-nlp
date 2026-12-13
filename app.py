
import streamlit as st
from backend import predict_emotion

st.set_page_config(
    page_title="Human Emotion Detection",
    page_icon="😊",
    layout="centered"
)

st.title("😊 Human Emotion Detection")

st.subheader("Emotion Detection Using NLP")

st.write(
    "Enter a sentence below to predict the emotion "
    "expressed in the text."
)

st.divider()

user_text = st.text_area(
    "Enter your text:",
    placeholder="Example: I am feeling very happy today!",
    height=150
)

if st.button("Predict Emotion", type="primary"):

    if user_text.strip():

        try:

            result = predict_emotion(user_text)

            emotion = result["emotion"]

            confidence = result["confidence"]

            emoji = {
                "joy": "😊",
                "sadness": "😢",
                "anger": "😠",
                "fear": "😨",
                "love": "❤️",
                "surprise": "😲"
            }

            st.success("Prediction completed!")

            st.subheader("Predicted Emotion")

            st.markdown(
                f"# {emoji.get(emotion, '🙂')} {emotion.upper()}"
            )

            st.write(
                f"Model-estimated probability: {confidence}%"
            )

            st.progress(
                min(confidence / 100, 1.0)
            )

            with st.expander("View Text Details"):

                st.write(
                    "Original Text:",
                    result["original_text"]
                )

                st.write(
                    "Cleaned Text:",
                    result["cleaned_text"]
                )

            st.info(
                "This model predicts text categories. "
                "It cannot reliably determine a person's "
                "actual emotional state."
            )

        except Exception as e:

            st.error(f"Error: {e}")

    else:

        st.warning("Please enter some text first.")

st.divider()

st.caption(
    "BSc Data Science Project | Human Emotion Detection Using NLP"
)
