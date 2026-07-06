import streamlit as st

st.set_page_config(
    page_title="Model Performance",
    page_icon="📊",
    layout="wide"
)

st.title("📊 BERT Model Performance")

st.write("""
This page summarizes the performance of the fine-tuned BERT model used
to classify SMS messages into Spam and Ham.
""")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Accuracy", "99.28%")
c2.metric("Precision", "97.96%")
c3.metric("Recall", "96.64%")
c4.metric("F1 Score", "97.30%")

st.write("---")

st.subheader("Training Summary")

st.table({
    "Metric":[
        "Training Loss",
        "Validation Loss",
        "Epochs"
    ],
    "Value":[
        "0.000098",
        "0.052097",
        "3"
    ]
})

st.write("---")

st.subheader("Model Information")

st.info("""
Model : BERT Base Uncased

Framework : Hugging Face Transformers

Backend : PyTorch

Task : Binary Text Classification

Classes :
• Ham
• Spam
""")

st.write("---")

st.subheader("Model Strengths")

st.success("""
✔ Excellent accuracy

✔ Balanced precision and recall

✔ Low validation loss

✔ Suitable for real-time SMS filtering
""")

st.write("---")

st.subheader("Limitations")

st.warning("""
• Predictions depend on the training data.

• New scam styles may require retraining.

• Confidence does not guarantee correctness.
""")