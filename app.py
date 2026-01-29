import streamlit as st
import google.generativeai as genai

# הגדרת דף
st.set_page_config(page_title="הקמפוס הווירטואלי שלי", layout="wide")

# תפריט צד לבחירת קורס - מותאם לתחומי העניין שלך
st.sidebar.title("הקמפוס שלי")
course_choice = st.sidebar.selectbox(
    "בחר קורס ללמידה:",
    ["מבוא למדעי המדינה", "סוגיית הקרקעות בנגב", "היסטוריה של המטבח הישראלי", "אסטרטגיה צבאית"]
)

# מילון של System Prompts - כאן תדביק את מה שהארכיטקט ייצר עבורך
prompts = {
    "מבוא למדעי המדינה": "You are an expert in Political Science. Base your answers on academic theories...",
    "סוגיית הקרקעות בנגב": "You are a specialist in Negev land disputes and Bedouin rights...",
    "היסטוריה של המטבח הישראלי": "You are an expert in Israeli gastro-nationalism and culinary history...",
    "אסטרטגיה צבאית": "You are a senior military strategist focusing on national security..."
}

# חיבור ל-API (נשתמש בשיטה מאובטחת בהמשך)
if "api_key" not in st.session_state:
    st.info("אנא הזן את מפתח ה-API שלך בתפריט הצד כדי להתחיל.")
    api_key = st.sidebar.text_input("Gemini API Key:", type="password")
    if api_key:
        st.session_state.api_key = api_key
        st.rerun()
else:
    genai.configure(api_key=st.session_state.api_key)
    model = genai.GenerativeModel(
        model_name="gemini-1.5-pro",
        system_instruction=prompts[course_choice]
    )

    st.title(f"סוכן למידה: {course_choice}")

    # ניהול היסטוריית צ'אט
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("שאל אותי על חומר הלימוד..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        response = model.generate_content(prompt)
        
        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
