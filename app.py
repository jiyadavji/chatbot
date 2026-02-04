import streamlit as st
import google.generativeai as genai

# --- API Setup ---
genai.configure(api_key="AIzaSyCEqQOZbKhxC4lzmn-gyFIIyc307towdNk")
model = genai.GenerativeModel("gemini-2.0-flash")

# --- Page Setup ---
st.set_page_config(page_title="Gemini Chatbot", page_icon="💬", layout="centered")

# --- Force Dark Theme ---
theme = "dark"
theme_colors = {
    "light": {
        "bg": "#ffffff", "text": "#000000", "chat": "#f0f2f5", "input": "#f8f9fa"
    },
    "dark": {
        "bg": "#121212", "text": "#ffffff", "chat": "#1f1f1f", "input": "#2c2c2c"
    }
}
colors = theme_colors[theme]

# --- Custom CSS Theme ---
st.markdown(f"""
    <style>
    body {{
        background-color: {colors['bg']};
        color: {colors['text']};
    }}
    .stChatMessage {{
        background-color: {colors['chat']};
        padding: 1rem;
        margin-bottom: 1rem;
        border-radius: 1rem;
        color: {colors['text']};
    }}
    .stTextInput > div > input {{
        background-color: {colors['input']};
        color: {colors['text']};
        border-radius: 0.5rem;
    }}
    </style>
""", unsafe_allow_html=True)

# --- Title ---
st.title("💬 Gemini Chatbot")
st.caption("Powered by Google's Gemini Pro")

# --- Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Display Chat Messages ---
for msg in st.session_state.messages:
    role = "🧑‍💻 You" if msg["role"] == "user" else "🤖 Gemini"
    with st.chat_message(msg["role"]):
        st.markdown(f"{role}:** {msg['content']}")

# --- Input + Gemini Response ---
user_input = st.chat_input("Type your message...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(f"🧑‍💻 You:** {user_input}")

    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):
            try:
                response = model.generate_content(user_input)
                reply = response.text
            except Exception as e:
                reply = f"⚠ Error: {e}"
            st.markdown(f"🤖 Gemini:** {reply}")
            st.session_state.messages.append({"role": "assistant", "content": reply})