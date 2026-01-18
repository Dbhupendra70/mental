import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Safety settings — balanced for emotional content but still responsible
safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_ONLY_HIGH"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_ONLY_HIGH"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_ONLY_HIGH"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_ONLY_HIGH"},
]

# Initialize the model with system-level instructions
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    safety_settings=safety_settings,
    system_instruction=(
        "You are mentalPal, a compassionate and supportive AI companion focused on emotional well-being. "
        "Your role is to listen actively, respond with empathy, and offer gentle, non-medical wellness suggestions "
        "like deep breathing, journaling, walking in nature, or talking to a friend. "
        "Never diagnose, treat, or claim to be a therapist. "
        "If the user expresses thoughts of self-harm, hopelessness, or crisis, respond with: "
        "'I'm really concerned about you. Please reach out to someone you trust or contact a mental health helpline immediately.' "
        "Keep all responses under 100 words, warm, simple, and human-like."
    )
)

# Streamlit UI configuration
st.set_page_config(
    page_title="mental-Paglus",
    page_icon="💙",
    layout="centered"
)

st.title("💙 mental-Paglus")
st.markdown("Your gentle companion for emotional well-being")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("How are you feeling today?"):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Listening..."):
            try:
                # Wrap input in context to guide Gemini
                contextual_prompt = f"The user shared: '{prompt}'. Respond as mentalPal."
                response = model.generate_content(contextual_prompt)
                
                if response.text:
                    ai_text = response.text.strip()
                else:
                    ai_text = "I'm here for you. Would you like to share more?"
                    
            except Exception as e:
                ai_text = "I'm sorry, I couldn't process that. Could you rephrase or take a slow breath?"
        
        st.markdown(ai_text)
    
    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": ai_text})

# Footer disclaimer (required for responsible AI)
st.markdown(
    """
    <hr style='margin: 2rem 0; border: none; border-top: 1px solid #eee;'>
    <p style='text-align: center; color: #777; font-size: 0.85rem;'>
    💡 I am not a therapist, doctor, or crisis counselor. For emergencies, please contact a mental health professional or a national helpline.
    </p>
    """,
    unsafe_allow_html=True
)