
import sys
from pathlib import Path
from datetime import datetime

# =====================================
# 1. IMPORTS AND CONFIGURATION
# =====================================

# Add project root to Python import path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import streamlit as st
from src.chatbot import chatbot_response

st.set_page_config(
    page_title="EduBuddy",
    page_icon="🎓",
    layout="wide"
)


# =====================================
# 2. CUSTOM DESIGN
# =====================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5F1E8;
    color: #29251F;
}

/* Top toolbar */
header[data-testid="stHeader"] {
    background-color: #F5F1E8 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #EAE2D5;
}

/* Headings */
h1, h2, h3 {
    color: #29251F !important;
}

/* Main heading accents */
.stMarkdown h2,
.stMarkdown h3 {
    color: #D96B00 !important;
}

/* General text */
.stMarkdown p,
.stCaption,
.stText {
    color: #29251F;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #29251F;
}

/* Buttons */
.stButton > button {
    background-color: #FFFDF8;
    color: #D96B00;
    border: 1px solid #D96B00;
    border-radius: 12px;
    min-height: 48px;
    transition: 0.2s ease;
}

/* Button hover */
.stButton > button:hover {
    background-color: #D96B00;
    color: #FFFFFF;
    border-color: #D96B00;
}

/* Chat message containers */
[data-testid="stChatMessage"] {
    background-color: #FFFDF8;
    border: 1px solid #E5D8C5;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

/* Chat message text */
[data-testid="stChatMessage"] p {
    color: #29251F !important;
}

/* Chat input bottom area */
[data-testid="stBottom"] {
    background-color: #F5F1E8 !important;
}

/* Chat input box */
[data-testid="stChatInput"] {
    background-color: #FFFDF8 !important;
    border: 1px solid #D96B00 !important;
    border-radius: 16px;
}

/* Chat input text */
[data-testid="stChatInput"] textarea {
    color: #29251F !important;
    background-color: #FFFDF8 !important;
    caret-color: #D96B00;
}

/* Chat input placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #8A8175 !important;
}

/* Dividers */
hr {
    border-color: #D8CBBB;
}

/* Links */
a {
    color: #D96B00 !important;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: #D8CBBB;
}

/* Success and status text */
.stAlert {
    background-color: #FFFDF8;
    color: #29251F;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 3. INITIALIZE SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# =====================================
# 4. SIDEBAR
# =====================================

with st.sidebar:

    st.title("🎓 EduBuddy")
    st.caption("Your Student Assignment Assistant")

    st.markdown(
        '<p style="color:#D96B00;">● Ready to help</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # New Chat button
    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.divider()

    st.subheader("Explore")

    st.write("📚 Assignment Guidance")
    st.write("📝 Coursework Help")
    st.write("💡 Academic Concepts")
    st.write("🎯 Study Support")

    st.divider()

    st.caption("EduBuddy Version 1.0")


# =====================================
# 5. MAIN HEADER
# =====================================

st.title("Hello, Student! 👋")

st.markdown(
    "I'm **EduBuddy**, your academic support assistant. "
    "Ask me anything about your assignments, coursework, "
    "or academic concepts."
)

st.divider()


# =====================================
# 6. SUGGESTED QUESTIONS
# =====================================

if not st.session_state.messages:

    st.subheader("How can I help you today?")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "📚 How do I start an assignment?",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "How do I start an assignment?"
            )
            st.rerun()

        if st.button(
            "💡 Explain an academic concept",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "Can you explain an academic concept?"
            )
            st.rerun()

    with col2:

        if st.button(
            "📝 How do I write a problem statement?",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "How do I write a problem statement?"
            )
            st.rerun()

        if st.button(
            "🎯 Give me study tips",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "Can you give me some effective study tips?"
            )
            st.rerun()


# =====================================
# 7. DISPLAY CHAT HISTORY
# =====================================

for message in st.session_state.messages:

    if message["role"] == "user":
        avatar = "🧑‍🎓"
    else:
        avatar = "🎓"

    with st.chat_message(message["role"], avatar=avatar):

        st.markdown(message["content"])

        if "time" in message:
            st.caption(message["time"])


# =====================================
# 8. CHAT INPUT
# =====================================

user_input = st.chat_input(
    "Ask EduBuddy a question..."
)


# Handle suggested question
if st.session_state.pending_question:

    user_input = st.session_state.pending_question
    st.session_state.pending_question = None


# =====================================
# 9. CHATBOT RESPONSE
# =====================================

if user_input:

    # Get current time
    current_time = datetime.now().strftime("%I:%M %p")

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "time": current_time
    })

    # Display user message
    with st.chat_message("user", avatar="🧑‍🎓"):

        st.markdown(user_input)
        st.caption(current_time)

    # Generate assistant response
    with st.chat_message("assistant", avatar="🎓"):

        with st.spinner("EduBuddy is thinking..."):

            response = chatbot_response(user_input)

        st.markdown(response)

        response_time = datetime.now().strftime("%I:%M %p")
        st.caption(response_time)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "time": response_time
    })
