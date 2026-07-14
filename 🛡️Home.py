import streamlit as st
from utils.predict import predict_sms
from utils.load_model import bert_model_loader
from pathlib import Path
from PIL import Image

if "message" not in st.session_state:
    st.session_state.message=""
# -------------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------------
st.set_page_config(
    page_title="SMS Guardian AI",
    page_icon="🛡️",
    layout="wide"
)
# -------------------------------------------------------
# PRELOAD MODEL
# -------------------------------------------------------
with st.spinner("Loading Guardian AI... Please wait a few seconds."):
    bert_model_loader()
# -------------------------------------------------------
# LOAD LOGO
# -------------------------------------------------------
logo_path = Path("static") / "ekmanalyticslogo.jpg"
logo = Image.open(logo_path)

# -------------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------------
st.markdown("""
<style>

.block-container{
    padding-top:2rem;
    padding-left:3rem;
    padding-right:3rem;
}

.main-title{
    font-size:50px;
    font-weight:800;
    color:#145A32;
    margin-bottom:0px;
}

.sub-title{
    font-size:22px;
    color:#6c757d;
    margin-top:0px;
}

div[data-testid="metric-container"]{
    background-color:#ffffff;
    border:1px solid #e5e5e5;
    padding:18px;
    border-radius:15px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.08);
}

.stButton>button{
    width:100%;
    background-color:#198754;
    color:white;
    border:none;
    border-radius:10px;
    font-size:18px;
    font-weight:bold;
    height:50px;
}

.stButton>button:hover{
    background-color:#157347;
    color:white;
}

textarea{
    font-size:18px !important;
}

.footer{
    text-align:center;
    color:gray;
    padding-top:30px;
}

</style>
""", unsafe_allow_html=True)

def metric_card(icon,title,value,color):
    st.markdown(f"""
    <div class="metric-card" style="border-top-color:{color}">
    <div style="font-size:28px">{icon}</div>
    <div style="font-size:18px">{title}</div>
    <div style="font-size:34px;font-weight:bold;color:{color}">{value}</div>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

with st.sidebar:

    st.markdown("## 🛡️ SMS Guardian AI")

    st.caption("Powered by **EKM Analytics**")

    st.divider()

    st.success("""
Protect yourself from

- Lottery scams
- M-Pesa fraud
- Banking phishing
- Fake promotions
""")

    st.divider()

    st.info("""
This application uses a fine-tuned BERT model for
SMS Spam Detection.
""")


# -------------------------------------------------------
# HEADER
# -------------------------------------------------------

col1, col2 = st.columns([1,3])

with col1:
    st.image(logo, width=140)

with col2:

    st.markdown("""
    <div class="main-title">
    SMS Guardian AI
    </div>

    <div class="sub-title">
    Intelligent SMS Spam Detection powered by EKM Analytics
    </div>
    """, unsafe_allow_html=True)

st.write("")

st.info(
"""
Welcome!

This application uses **Deep Learning (BERT)** to detect spam, phishing,
lottery scams and fraudulent SMS messages in real time.
"""
)

# -------------------------------------------------------
# MODEL PERFORMANCE
# -------------------------------------------------------

st.subheader("Model Performance")

cols=st.columns(4)
with cols[0]: metric_card("🎯","Accuracy","99.28%","#22c55e")
with cols[1]: metric_card("🎯","Precision","97.96%","#06b6d4")
with cols[2]: metric_card("📢","Recall","96.64%","#f59e0b")
with cols[3]: metric_card("⭐","F1 Score","97.30%","#ef4444")

st.write("")

# -------------------------------------------------------
# EXAMPLE MESSAGES
# -------------------------------------------------------

with st.container(border=True):

    st.subheader("🚀 Try an Example")

    b1,b2,b3=st.columns(3)

    if b1.button("🎁 Lottery Scam"):

        st.session_state.message = (
            "Congratulations! You have won KSh 100,000. "
            "Click the link below to claim your prize."
        )

    if b2.button("📱 Fake M-Pesa"):

        st.session_state.message = (
            "Dear Customer, your M-Pesa account has been suspended. "
            "Verify immediately using this link."
        )

    if b3.button("😊 Normal SMS"):
        st.session_state.message = (
            "Hi James, I'll arrive around 4 PM. See you then!"
        )

# -------------------------------------------------------
# ANALYSIS SECTION
# -------------------------------------------------------

st.write("")

with st.container(border=True):

    st.subheader("📨 Analyze SMS")

    message = st.text_area(
        "",
        value=st.session_state.get("message",""),
        placeholder="Paste or type an SMS message here...",
        height=180
    )
    col1,col2,col3=st.columns(3)
    with col3:
        analyze = st.button(
        "🔍 Analyze Message",
        use_container_width=True,
            width=1
        )

# -------------------------------------------------------
# PREDICTION
# -------------------------------------------------------

if analyze:

    if message.strip()=="":

        st.warning("Please enter an SMS message.")

    else:

        with st.spinner("Guardian AI is analyzing your message..."):

            prediction, confidence = predict_sms(message)

        st.write("")

        if prediction=="Spam":

            st.error("🚨 SPAM DETECTED")

            st.progress(confidence)

            st.metric(
                "Confidence",
                f"{confidence*100:.2f}%"
            )

            st.warning("""
### Possible Reasons

- Promotional language
- Sense of urgency
- Prize or reward offer
- Suspicious wording
""")

        else:

            st.success("✅ LEGITIMATE MESSAGE")

            st.progress(confidence)

            st.metric(
                "Confidence",
                f"{confidence*100:.2f}%"
            )

            st.success("""
This message appears to be safe and does not exhibit common spam characteristics.
""")

# -------------------------------------------------------
# HOW IT WORKS
# -------------------------------------------------------

st.write("")

st.subheader("⚙ How It Works")

c1,c2,c3,c4=st.columns(4)

with c1:
    st.info("""
### ① Paste

Paste an SMS message.
""")

with c2:
    st.info("""
### ② Analyze

BERT understands the text.
""")

with c3:
    st.info("""
### ③ Predict

Spam or Ham is predicted.
""")

with c4:
    st.info("""
### ④ Confidence

A confidence score is displayed.
""")

# -------------------------------------------------------
# FOOTER
# -------------------------------------------------------

st.markdown(
"""
<div class="footer">

Developed by <b>Esdras Koome Micheni</b><br><br>

🛡 <b>EKM Analytics</b><br>

Empowering Data-Driven Decisions

</div>
""",
unsafe_allow_html=True
)