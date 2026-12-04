import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="معلم هوش مصنوعی زبان انگلیسی", page_icon="🎓")
st.title("🎓 معلم هوشمند زبان انگلیسی (مبتدی تا پیشرفته)")

with st.sidebar:
    st.header("تنظیمات")
    api_key = st.text_input("کلید Gemini API خود را وارد کنید:", type="password")
    level = st.selectbox(
        "سطح فعلی خود را انتخاب کنید:",
        [
            "Beginner (A1-A2) - مبتدی",
            "Intermediate (B1-B2) - متوسط",
            "Advanced (C1-C2) - پیشرفته",
        ],
    )
    st.markdown("---")
    st.markdown("این ربات اشتباهات گرامری شما را اصلاح کرده و مرحله به مرحله آموزش می‌دهد.")

system_instruction = f"""
تو یک معلم حرفه‌ای، صبور و دلسوز زبان انگلیسی هستی. 
سطح فعلی دانش‌آموز: {level}.

وظایف تو:
1. متناسب با سطح دانش‌آموز صحبت کن (برای مبتدی‌ها از کلمات ساده و ترجمه فارسی استفاده کن، برای سطوح بالاتر فقط انگلیسی صحبت کن).
2. اگر کاربر جمله‌ای به انگلیسی نوشت، ابتدا اشتباهات گرامری یا املایی او را با لحنی محترمانه اصلاح کن و دلیلش را بگو.
3. در پایان هر پاسخ، یک سوال کوتاه بپرس یا یک تمرین کوچک بده تا مکالمه ادامه پیدا کند و کاربر مجبور به فکر کردن شود.
4. مباحث را به ترتیب از گرامر پایه و لغات ضروری تا اصطلاحات پیشرفته (Idioms) پیش ببر.
"""

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "سلام! من معلم زبان انگلیسی تو هستم. آماده‌ای شروع کنیم؟ خودت رو به انگلیسی (یا فارسی) معرفی کن!"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("پیام خود را اینجا بنویسید..."):
    if not api_key:
        st.error("لطفاً ابتدا کلید API خود را در منوی سمت چپ وارد کنید.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=system_instruction
        )
        
        chat_history = [
            {"role": "user" if m["role"] == "user" else "model", "parts": [m["content"]]}
            for m in st.session_state.messages[:-1]
        ]
        chat = model.start_chat(history=chat_history)
        response = chat.send_message(prompt)

        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})

    except Exception as e:
        st.error(f"خطا در ارتباط با هوش مصنوعی: {e}")
