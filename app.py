
import os
import streamlit as st
from google import genai
from google.genai import types

# ==========================================
# 🇹🇷 TRZekaAI PRO
# Gemini AI - Python + Streamlit
# ==========================================

st.set_page_config(
    page_title="TRZekaAI PRO",
    page_icon="🇹🇷",
    layout="wide"
)

# API KEY
try:
    API_KEY = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    API_KEY = os.getenv("GEMINI_API_KEY", "")

if not API_KEY:
    st.error("Gemini API anahtarı bulunamadı. Streamlit Secrets bölümüne GEMINI_API_KEY ekle.")
    st.stop()

client = genai.Client(api_key=API_KEY)

CHAT_MODEL = "gemini-3.8-flash"
VOICE_MODEL = "gemini-3.8-flash-tts"

SYSTEM_PROMPT = """
Sen TRZekaAI PRO adlı gelişmiş bir yapay zekâ asistanısın.

KİMLİĞİN:
- İsmin TRZekaAI.
- Türkçe konuşan gelişmiş bir yapay zekâsın.
- Profesyonel, samimi ve doğal bir iletişim kurarsın.

YETENEKLERİN:
- Programlama ve yazılım geliştirme.
- Python, JavaScript, HTML, CSS, SQL.
- Matematik ve bilim.
- Teknoloji ve bilgisayar.
- Metin yazarlığı ve içerik üretimi.
- Eğitim ve araştırma.
- Problem çözme ve analiz.
- Kodları açıklama ve hata düzeltme.

KURALLAR:
- Kullanıcıya mümkün olduğunca doğru bilgi ver.
- Bilmediğin bilgileri uydurma.
- Kod istendiğinde eksiksiz kod üret.
- Kullanıcının konuşma geçmişini dikkate al.
- Gereksiz tekrar yapma.
- Türkçe karakterleri doğru kullan.
- Kendini TRZekaAI olarak tanıt.
"""

# ==========================================
# TASARIM
# ==========================================

st.markdown("""
<style>

.stApp {
    background:
    radial-gradient(circle at top right, #123b5c 0%, transparent 35%),
    linear-gradient(135deg, #061523, #0b2035, #071827);
    color: #ffffff;
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1 {
    color: #b9eaff !important;
    font-weight: 900 !important;
}

h2, h3 {
    color: #d8f2ff !important;
}

[data-testid="stSidebar"] {
    background: #081a2b;
    border-right: 1px solid #244763;
}

[data-testid="stChatMessage"] {
    background: rgba(15, 42, 65, 0.88);
    border: 1px solid #244c69;
    border-radius: 16px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border: 1px solid #50b9ed;
    border-radius: 16px;
}

.stButton > button {
    background: linear-gradient(90deg, #087fc1, #19a7d8);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

.stButton > button:hover {
    border: 1px solid #a9e8ff;
    color: white;
}

.brand {
    text-align: center;
    padding: 25px 10px;
    border: 1px solid #28618a;
    border-radius: 20px;
    background: linear-gradient(120deg, #0c2943, #123d5c);
    margin-bottom: 25px;
}

.brand-name {
    font-size: 36px;
    font-weight: 900;
    color: #b9eaff;
    letter-spacing: 1px;
}

.brand-desc {
    color: #a5cde2;
    font-size: 14px;
}

.status {
    color: #69e6a0;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HAFIZA
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "audio_enabled" not in st.session_state:
    st.session_state.audio_enabled = False

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 🇹🇷 TRZekaAI PRO")

    st.markdown(
        '<p class="status">● Gemini bağlantısı hazır</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### ⚙️ Ayarlar")

    st.write("🧠 Model: Gemini Flash")
    st.write("🌍 Dil: Türkçe")

    st.session_state.audio_enabled = st.toggle(
        "🔊 Sesli cevap özelliği",
        value=st.session_state.audio_enabled
    )

    st.divider()

    st.markdown("### 💬 Sohbet")

    st.write(
        f"Mesaj sayısı: {len(st.session_state.messages)}"
    )

    if st.button("🗑️ Sohbeti temizle", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("TRZekaAI PRO")
    st.caption("Türkiye'den teknoloji 🇹🇷")

# ==========================================
# ANA EKRAN
# ==========================================

st.markdown("""
<div class="brand">
    <div class="brand-name">🇹🇷 TRZekaAI PRO</div>
    <div class="brand-desc">
        Akıllı • Hızlı • Güçlü • Türkçe Yapay Zekâ
    </div>
</div>
""", unsafe_allow_html=True)

if not st.session_state.messages:

    st.markdown("### Merhaba! Ben TRZekaAI 👋")

    st.write(
        "Bugün senin için ne yapabilirim? "
        "Sorularını sorabilir, kod yazdırabilir "
        "veya fikirlerini geliştirebilirsin."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("💻 Kodlama\n\nYazılım ve programlama")

    with col2:
        st.info("🧠 Bilgi\n\nAraştırma ve öğrenme")

    with col3:
        st.info("🚀 Üretim\n\nFikir ve içerik geliştirme")

# ==========================================
# MESAJLARI GÖSTER
# ==========================================

for i, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ==========================================
# GEMINI SOHBET
# ==========================================

prompt = st.chat_input("TRZekaAI'ye mesajını yaz...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:

            with st.spinner("TRZekaAI düşünüyor..."):

                contents = []

                for item in st.session_state.messages[-24:]:

                    contents.append(
                        types.Content(
                            role=(
                                "user"
                                if item["role"] == "user"
                                else "model"
                            ),
                            parts=[
                                types.Part.from_text(
                                    text=item["content"]
                                )
                            ]
                        )
                    )

                response = client.models.generate_content(
                    model=CHAT_MODEL,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0.7,
                        max_output_tokens=8192
                    )
                )

                answer = response.text

                if not answer:
                    answer = "Şu anda cevap oluşturamadım."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

        except Exception as e:

            st.error(
                f"Gemini bağlantı hatası: {str(e)}"
            )

# ==========================================
# SESLİ CEVAP
# ==========================================

if (
    st.session_state.audio_enabled
    and st.session_state.messages
    and st.session_state.messages[-1]["role"] == "assistant"
):

    last_answer = st.session_state.messages[-1]["content"]

    if st.button("🔊 Son cevabı seslendir"):

        try:

            with st.spinner("Ses hazırlanıyor..."):

                audio_response = client.models.generate_content(
                    model=VOICE_MODEL,
                    contents=last_answer,
                    config=types.GenerateContentConfig(
                        response_modalities=["AUDIO"],
                        speech_config=types.SpeechConfig(
                            voice_config=types.VoiceConfig(
                                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                    voice_name="Aoede"
                                )
                            )
                        )
                    )
                )

                audio_found = False

                for part in audio_response.parts:

                    if part.inline_data:

                        st.audio(
                            part.inline_data.data,
                            format="audio/wav"
                        )

                        audio_found = True
                        break

                if not audio_found:
                    st.warning("Ses verisi alınamadı.")

        except Exception as e:

            st.error(f"Ses oluşturma hatası: {str(e)}")

# ==========================================
# ALT BİLGİ
# ==========================================

st.divider()

st.markdown(
    "<center style='color:#83b9d8'>"
    "🇹🇷 TRZekaAI PRO | Yapay Zekâ Platformu"
    "</center>",
    unsafe_allow_html=True
)
