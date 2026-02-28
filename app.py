import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from model import predict_email

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(page_title="AI Spam Detection Agent")

st.title("📧 AI-Powered Email Spam Detection")
st.write("Please paste the contents of an email below to determine if it is classified as spam.")

# ---------------------------
# Initialize Session State
# ---------------------------
if "total_checked" not in st.session_state:
    st.session_state.total_checked = 0

if "total_spam" not in st.session_state:
    st.session_state.total_spam = 0

# ---------------------------
# User Input
# ---------------------------
user_input = st.text_area("Email content:")

# ---------------------------
# Analyze Button
# ---------------------------
if st.button("Analyze Message"):

    if user_input.strip() != "":

        # Prediction
        result, prob, acc, cm = predict_email(user_input)

        # Update session counters
        st.session_state.total_checked += 1

        # determine label, update spam count, and pick style
        is_spam = result == 1 or str(result).lower() == "spam"
        if is_spam:
            st.session_state.total_spam += 1
            bg_color = "#f8d7da"   # light red
            emoji = "⚠️"
            label_text = "SPAM Detected"
        else:
            bg_color = "#d4edda"   # light green
            emoji = "✅"
            label_text = "NOT SPAM"

        # styled result container
        st.markdown(
            f"<div style='background-color:{bg_color};padding:15px;border-radius:5px;'>"
            f"{emoji} <strong>{label_text}</strong>"  
            f"</div>",
            unsafe_allow_html=True,
        )

        # show updated spam count immediately
        st.write(f"**Total spam detected so far:** {st.session_state.total_spam}")

        # Risk Score
        risk_score = prob * 100
        st.write(f"### Risk Score: {risk_score:.2f}%")

        if risk_score > 70:
            st.error("High Risk Email")
        elif risk_score > 40:
            st.warning("Medium Risk Email")
        else:
            st.success("Low Risk Email")

        # Suspicious Words Detection
        suspicious_words = ["urgent", "verify", "bank", "password", "click", "login"]
        count = sum(word in user_input.lower() for word in suspicious_words)
        st.write(f"Suspicious terms identified: {count}")

        # Email Length
        st.write(f"Email Length: {len(user_input)} characters")

    else:
        st.warning("Input cannot be blank. Please enter the email text.")

# ---------------------------
# Session Dashboard
# ---------------------------
st.subheader("📊 Session Statistics")

col1, col2 = st.columns(2)

col1.metric("Total Emails Checked", st.session_state.total_checked)
col2.metric("Total Spam Detected", st.session_state.total_spam)

# ---------------------------
# Pie Chart Visualization
# ---------------------------
if st.session_state.total_checked > 0:

    labels = ['Spam', 'Safe']
    values = [
        st.session_state.total_spam,
        st.session_state.total_checked - st.session_state.total_spam
    ]

    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct='%1.1f%%')
    st.pyplot(fig)

# ---------------------------
# Download Report
# ---------------------------
report_data = {
    "Total Checked": [st.session_state.total_checked],
    "Total Spam": [st.session_state.total_spam]
}

report_df = pd.DataFrame(report_data)

st.download_button(
    "Download Report",
    report_df.to_csv(index=False),
    "spam_report.csv",
    "text/csv"
)