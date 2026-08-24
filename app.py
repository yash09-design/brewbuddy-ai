import os
import streamlit as st
from google import genai

st.set_page_config(page_title="BrewBuddy AI", page_icon="☕")
st.title("☕ BrewBuddy AI")
st.caption("Your friendly AI coffee assistant")

MENU = {
    "Espresso": 90,
    "Cappuccino": 140,
    "Cafe Latte": 150,
    "Americano": 120,
    "Cold Coffee": 160,
    "Iced Vanilla Latte": 180,
}

def get_client():
    key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY"))
    return genai.Client(api_key=key) if key else None

def ask_brewbuddy(question):
    client = get_client()
    if client is None:
        return "Gemini is not connected yet. Add GEMINI_API_KEY to your Streamlit app Secrets."

    menu = "\n".join(f"- {name}: ₹{price}" for name, price in MENU.items())
    prompt = f"""You are BrewBuddy, a helpful customer-facing coffee shop assistant.
Use only this menu for prices and availability:
{menu}
Answer clearly and briefly. Recommend only items from this menu.
Do not invent menu items or prices.

Customer question:
{question}"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text

with st.expander("☕ View menu"):
    for name, price in MENU.items():
        st.write(f"**{name}** — ₹{price}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask about our coffee…")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("BrewBuddy is thinking…"):
            try:
                answer = ask_brewbuddy(question)
            except Exception as exc:
                answer = "I couldn't reach Gemini. Check your Streamlit Secrets and try again."
                st.caption(str(exc))
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
