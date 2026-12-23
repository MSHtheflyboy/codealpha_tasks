
import streamlit as st
import difflib

st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# FAQ Database
faq_data = {
    "what is your name": "I am FAQ Bot, your virtual assistant!",
    "what is artificial intelligence": "Artificial Intelligence (AI) is the ability of machines to perform tasks that normally require human intelligence.",
    "what is python": "Python is a popular, beginner-friendly programming language.",
    "what is machine learning": "Machine Learning is a branch of AI that allows computers to learn from data.",
    "what is streamlit": "Streamlit is a Python framework used to build interactive web applications.",
    "how can i contact support": "You can contact our support team through the Help section.",
    "what are your working hours": "Our working hours are Monday to Friday, 9 AM to 5 PM.",
    "how do i register": "You can register by filling out the registration form.",
    "how do i reset my password": "Click on Forgot Password on the login page to reset your password.",
    "thank you": "You're welcome! Happy to help!",
    "hello": "Hello! Welcome to FAQ Bot. How can I help you?",
    "hi": "Hi there! Ask me anything about our FAQs."
}

def get_answer(question):
    question = question.lower().strip()

    if question in faq_data:
        return faq_data[question]

    matches = difflib.get_close_matches(
        question,
        faq_data.keys(),
        n=1,
        cutoff=0.45
    )

    if matches:
        return faq_data[matches[0]]

    return "Sorry, I couldn't understand your question. Please try asking in a different way."

# App Interface
st.title("🤖 FAQ Chatbot")
st.caption("Your Smart Frequently Asked Questions Assistant")

st.markdown("---")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_question = st.chat_input("Type your question here...")

if user_question:
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    answer = get_answer(user_question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

# Sidebar
with st.sidebar:
    st.header("About FAQ Bot")
    st.write("This chatbot answers frequently asked questions using a predefined FAQ database.")

    st.subheader("Example Questions")

    for question in faq_data.keys():
        st.write("• " + question.capitalize())

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
