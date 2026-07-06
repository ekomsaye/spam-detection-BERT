import streamlit as st
from utils.predict import predict_sms

st.set_page_config(
    page_title="Challenge Guardian AI",
    page_icon="🎮",
    layout="wide"
)

st.title("🎮 Challenge Guardian AI")

st.write("""
Think you can fool the AI?

Write the sneakiest spam message you can.
If Guardian AI predicts **Ham**, you win!
Otherwise, the AI wins.
""")

if "human_score" not in st.session_state:
    st.session_state.human_score = 0

if "ai_score" not in st.session_state:
    st.session_state.ai_score = 0

col1, col2 = st.columns(2)

col1.metric("🧑 Human", st.session_state.human_score)
col2.metric("🤖 Guardian AI", st.session_state.ai_score)

message = st.text_area(
    "Write your message",
    height=180,
    placeholder="Type your message here..."
)
col1,col2,col3=st.columns(3)
with col3:

    if st.button("Challenge AI", use_container_width=True):

        if message.strip() == "":
            st.warning("Please write a message.")
        else:

            prediction, confidence = predict_sms(message)

            st.write("---")

        if prediction == "Ham":

            st.session_state.human_score += 1

            st.success("🎉 Congratulations! You fooled Guardian AI!")

        else:

            st.session_state.ai_score += 1

            st.error("😂 Nice try! Guardian AI detected your spam.")

        st.metric(
            "Confidence",
            f"{confidence*100:.2f}%"
        )

st.write("---")

if st.button("Reset Score"):

    st.session_state.human_score = 0
    st.session_state.ai_score = 0
    st.rerun()