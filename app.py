import streamlit as st
import pickle

st.set_page_config(
    page_title="AI Email Spam & Priority Classifier",
    page_icon="📧",
    layout="centered"
)

st.title("📧 AI Email Spam & Priority Classifier")
st.write("Automatically classify emails as **Spam**, **Important**, or **Normal**.")

email_text = st.text_area(
    "Enter Email Content",
    height=150,
    placeholder="Type or paste the email content here..."
)

if st.button("Classify"):
    if email_text.strip() == "":
        st.warning("⚠️ Please enter some email content before classifying.")
    else:
        with open("classifier.pkl", "rb") as f:
            vectorizer, model = pickle.load(f)

        email_vec = vectorizer.transform([email_text])
        prediction = model.predict(email_vec)[0]

        # OUTPUT MESSAGES
        if prediction == "Spam":
            st.error("🚨 **Warning: This email is classified as SPAM!**")
            st.markdown("""
            **Why this matters:**
            - This email may contain promotional or misleading content.
            - Avoid clicking unknown links or sharing personal information.
            """)

        elif prediction == "Important":
            st.info("📌 **Priority Email Detected**")
            st.markdown("""
            **Action Required:**
            - This email may be related to meetings, deadlines, or official communication.
            - Please review it as soon as possible.
            """)

        else:
            st.success("✅ **This email is classified as NORMAL**")
            st.markdown("""
            **Status:**
            - This email appears safe and informational.
            - No immediate action is required.
            """)