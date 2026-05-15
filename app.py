import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os 
# =====================
# إعداد الـ API Key
# =====================
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# =====================
# دالة الردود
# =====================
def chatbot_response(messages):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # مجاني وقوي جداً
        messages=messages
    )
    return response.choices[0].message.content

# =====================
# واجهة المستخدم
# =====================
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot")
st.write("اسألني أي سؤال!")

# =====================
# حفظ سجل المحادثة
# =====================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "أنت مساعد ذكي ومفيد، أجب باللغة العربية."}
    ]

# عرض المحادثة السابقة
for msg in st.session_state.messages[1:]:  # نتخطى رسالة الـ system
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# =====================
# استقبال رسالة المستخدم
# =====================
user_input = st.chat_input("اكتب سؤالك هنا...")

if user_input:
    # إضافة رسالة المستخدم للسجل
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # الحصول على رد الـ AI
    with st.spinner("جاري التفكير..."):
        reply = chatbot_response(st.session_state.messages)

    # إضافة رد الـ AI للسجل
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
