
import streamlit as st
import requests

st.set_page_config(
    page_title="مساعد محمد",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #0b1220;
    color: white;
}
header {visibility: hidden;}
.block-container {
    max-width: 950px;
    padding-top: 2rem;
}
h1 {
    color: #43d9ff;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #a8b8cc;
    margin-bottom: 30px;
}
[data-testid="stChatMessage"] {
    background: #172438;
    border: 1px solid #263b55;
    border-radius: 16px;
    padding: 14px;
    margin-bottom: 12px;
}
[data-testid="stChatInput"] {
    border: 1px solid #43d9ff;
    border-radius: 15px;
}
section[data-testid="stSidebar"] {
    background: #111d30;
}
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "username" not in st.session_state:
    st.session_state.username = ""

languages = {
    "العربية": "ar",
    "کوردی": "ku",
    "English": "en"
}

with st.sidebar:
    st.title("🤖 مساعد محمد")
    st.markdown("---")
    st.subheader("⚙️ الإعدادات")
    language = st.selectbox(
        "اختر اللغة",
        list(languages.keys())
    )
    username = st.text_input(
        "ما اسمك؟",
        value=st.session_state.username,
        placeholder="اكتب اسمك"
    )
    st.session_state.username = username

    if st.button("🗑️ محادثة جديدة", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("مساعد محمد الإصدار التجريبي")

st.title("🤖 مساعد محمد")
st.markdown(
    '<p class="subtitle">مساعدك الذكي متعدد اللغات</p>',
    unsafe_allow_html=True
)

SYSTEM_PROMPT = f"""
أنت مساعد محمد، مساعد ذكي وودود.
اسمك مساعد محمد دائماً.
لا تقل إنك Qwen أو Alibaba.
اسم المستخدم هو: {username if username else "غير معروف"}.
إذا أخبرك المستخدم باسمه، استخدم اسمه في المحادثة.
لا تخلط بين اسمك واسم المستخدم.
افهم العربية الفصحى والعراقية.
افهم الكردية السورانية والكرمانجية.
افهم الإنجليزية.
اكتشف لغة المستخدم وأجب باللغة نفسها.
اللغة المفضلة في الإعدادات هي: {language}.
كن دقيقاً ومهذباً ومفيداً.
إذا لم تفهم كلمة، اطلب توضيحها ولا تخمّن.
"""

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("💬 اكتب رسالتك إلى مساعد محمد...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🤖 مساعد محمد يفكر..."):
            try:
                messages = [
                    {"role": "system", "content": SYSTEM_PROMPT}
                ] + st.session_state.messages

                response = requests.post(
                    "http://localhost:11434/api/chat",
                    json={
                        "model": "qwen2.5:3b",
                        "messages": messages,
                        "stream": False
                    },
                    timeout=180
                )
                response.raise_for_status()
                answer = response.json()["message"]["content"]
                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as error:
                st.error(f"حدث خطأ: {error}")
