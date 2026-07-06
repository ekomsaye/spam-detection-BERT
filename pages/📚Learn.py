import streamlit as st

st.set_page_config(
    page_title="Learn About SMS Scams",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Learn About SMS Scams")

st.write("""
SMS scams are becoming increasingly sophisticated.
Guardian AI helps identify suspicious messages, but users should also
know how to recognize common scam techniques.
""")

st.write("---")

st.header("🎁 Lottery Scams")

st.error("""
'Congratulations! You have won KSh 100,000.'

Warning signs:

• Unexpected prize

• Requests for payment

• Suspicious links
""")

st.write("---")

st.header("🏦 Bank Scams")

st.warning("""
Example:

'Your account has been suspended.
Click below to verify.'

Never click links asking for banking credentials.
""")

st.write("---")

st.header("📱 Fake M-Pesa Messages")

st.warning("""
Scammers often pretend to be Safaricom.

They may ask you to:

• Reverse money

• Share your PIN

• Confirm your account
""")

st.write("---")

st.header("📦 Delivery Scams")

st.info("""
Example:

'Your parcel is waiting.
Pay KSh 50 delivery fee.'

Always verify using the official courier website.
""")

st.write("---")

st.header("🛡 Safety Tips")

st.success("""
✔ Never share your PIN.

✔ Ignore unknown links.

✔ Verify suspicious messages.

✔ Don't trust urgent requests.

✔ Contact the official organization directly.
""")

st.write("---")

st.header("🤖 How Guardian AI Helps")

st.write("""
Guardian AI uses a fine-tuned BERT language model to identify spam
patterns learned from thousands of SMS messages.

Instead of relying only on keywords, BERT understands the context
of an entire sentence, allowing it to detect sophisticated scam messages.
""")