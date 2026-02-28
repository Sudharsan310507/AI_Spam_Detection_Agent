import streamlit as st
from model import predict_email

st.set_page_config(page_title="AI Spam Detection Agent")

st.title("📧 AI-Based Intelligent Email Spam Detection Agent")

st.write("Enter an email message below to check whether it is Spam or Not Spam.")

user_input = st.text_area("Enter Email Text:")

if st.button("Analyze Email"):
    if user_input.strip() != "":
        result = predict_email(user_input)

        if result == "spam":
            st.error("🚨 This Email is SPAM")
        else:
            st.success("✅ This Email is NOT SPAM")
    else:
        st.warning("Please enter some text.")