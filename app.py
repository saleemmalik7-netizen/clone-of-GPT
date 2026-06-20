
import streamlit as st
import google.generativeai as genai

# Gemini API Key
genai.configure(api_key="GEMINI_API_KEY")

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="DXC Infrastructure AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<div style="
background-color:#00539B;
padding:15px;
border-radius:10px;
margin-bottom:20px;
">
<h1 style="color:white;margin:0;">
DXC Technologies
</h1>
<p style="color:white;margin:0;">
Infrastructure AI Assistant
</p>
</div>
""", unsafe_allow_html=True)

st.caption("Powered by Gemini AI")



# Title
st.title("🤖 Infrastructure AI Assistant")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Previous Messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
prompt = st.chat_input("Ask anything...")

# User Query
if prompt:

    # Display User Message
    st.chat_message("user").markdown(prompt)

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # AI Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                response = model.generate_content(prompt)

                answer = response.text

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Error: {e}")

