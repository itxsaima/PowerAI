import streamlit as st
from groq import Groq

# Page settings
st.set_page_config(page_title="My Powerful AI", page_icon="🤖", layout="wide")

# Title and Style
st.title("🤖 My Powerful AI Assistant")
st.markdown("---")

# Aapki API Key yahan fix kar di gayi hai
api_key = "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"
client = Groq(api_key=api_key)

# Chat history handle karne ke liye
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a powerful AI assistant. You are an expert in coding, website development, and solving complex problems. Answer in a professional and helpful way."}
    ]

# Purani chats screen par dikhane ke liye
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# User input field
if prompt := st.chat_input("Mujhse kuch bhi poochein (Coding, Website, etc)..."):
    # User ka message save aur show karna
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI ka response generate karna
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        try:
            # Llama 3.3 Powerful Model
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
                stream=True,
            )
            
            for chunk in completion:
                if chunk.choices[0].delta.content is not None:
                    full_response += chunk.choices[0].delta.content
                    response_placeholder.markdown(full_response + "▌")
            
            response_placeholder.markdown(full_response)
        except Exception as e:
            st.error(f"Error: {str(e)}")
            full_response = "Sorry, I am having trouble connecting right now."

    # AI ka response history mein save karna
    st.session_state.messages.append({"role": "assistant", "content": full_response})