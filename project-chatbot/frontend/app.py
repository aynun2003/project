import streamlit as st
import requests

CHAT_API = "http://backend:8000/chat/"
IMAGE_API = "http://backend:8000/image/"

st.set_page_config(page_title="AI Assistant", layout="wide")
st.title("AI Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

tool = st.sidebar.radio("Tool", ["Chat", "Image"])

if tool == "Chat":
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    user_input = st.chat_input("Type your message")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        res = requests.post(CHAT_API, json={
            "message": user_input,
            "file_text": None,
            "has_image": False
        }).json()
        st.session_state.messages.append({"role": "assistant", "content": res["reply"]})
        st.rerun()

if tool == "Image":
    prompt = st.text_area("Describe the image")
    if st.button("Generate"):
        img = requests.post(IMAGE_API, params={"prompt": prompt}).content
        st.image(img)
