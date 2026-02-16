questions = [
    "Why do you want to become a Data Scientist?",
    "What programming or technical skills do you have?",
    "What challenges do you face while learning Data Science?",
    "Which domain interests you most? (AI, NLP, Analytics, etc.)"
]
import streamlit as st

st.title("🤖 Data Science Career Guidance Chatbot")

if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = []

if st.session_state.step < len(questions):

    user_input = st.text_input(questions[st.session_state.step])

    if st.button("Submit Answer"):
        if user_input:
            st.session_state.answers.append(user_input)
            st.session_state.step += 1
            st.rerun()

else:
    st.success("Thank you for completing questionnaire!")

    combined_text = " ".join(st.session_state.answers)

    result = predict_career(combined_text)

    st.subheader("Career Prediction")

    if result == "Suitable":
        st.success("✅ You have strong potential for Data Science!")
        st.write("Suggested Focus: Machine Learning, Python, Statistics")
    else:
        st.warning("⚠️ You may need to strengthen fundamentals.")
        st.write("Suggested Focus: Programming Basics, Mathematics")
