import time
import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI GOLD PRO", page_icon="👑", layout="wide")
client = genai.Client(api_key=st.secrets["API_KEY"])

for k, v in [("mesajlar", []), ("sayfa", "Yeni Sohbet"), ("zaman", 0.0), ("isim", "Burak"), ("sesli_oku", True)]:
    if k not in st.session_state:
        st.session_state[k] = v

st.markdown("""
<style>
    header[data-testid="stHeader"], #MainMenu, footer, div[data-testid="stStatusWidget"], .stDeployButton, div[class*="viewerBadge"] { display: none !important; }
    .stApp { background: radial-gradient(circle at 18% 15%, rgba(185,28,28,0.38), transparent 55%), radial-gradient(circle at 82% 20%, rgba(245,158,11,0.28), transparent 60%), linear-gradient(135deg, #050a14, #091526, #0d1f3a) !important; color: #fff; }
    section[data-testid="stSidebar"] { background-color: #050d1a !important; border-right: 1.5px solid rgba(251,191,36,0.45); }
    section[data-testid="stSidebar"] * { color: #f8fafc; }
    section[data-testid="stSidebar"] .stButton > button { background: transparent; border: 1px solid transparent; border-radius: 12px; color: #e2e8f0 !important; text-align: left !important; justify-content: flex-start !important; padding: 11px 15px; }
    section[data-testid="stSidebar"] .stButton > button:hover { background: rgba(245,158,11,0.22); border: 1px solid #fbbf24; color: #fbbf24 !important; }
    .block-container { max-width: 900px !important; margin: 0 auto !important; padding-top: 1rem !important; }
    div[data-testid="stChatMessage"] { background: rgba(10,22,44,0.85); border: 1px solid rgba(251,191,36,0.45); border-radius: 18px; }
    div[data-testid="stChatInput"] > div { background-color: rgba(6,14,28,0.95) !important; border: 1.5px solid #fbbf24 !important; border-radius: 30px !important; }
    div[data-testid="stChatInput"] textarea { color: #fff !important; }
</style>
""", unsafe_allow_html=True)

def turkce_seslendir(metin):
    temiz = metin.replace('"', '').replace("'", "").replace("\n", " ").replace("*", "")[:500]
    components.html(f"<script>window.speechSynthesis.cancel(); var u = new SpeechSynthesisUtterance('{temiz}'); u.lang = 'tr-TR'; u.rate = 1.1; window.speechSynthesis.speak(u);</script>", height=0)

with st.sidebar:
    st.markdown("<div style='background:linear-gradient(135deg,rgba(185,28,28,0.45),rgba(10,20,40,0.95),rgba(245,158,11,0.35));border:1.5px solid #fbbf24;border-radius:14px;padding:12px;text-align:center;margin-bottom:14px;'><div style='font-size:1.3rem;'>☪️</div><div style='font-size:1.2rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:0.7rem;background:#fbbf24;color:#000;padding:2px 6px;border-radius:6px;'>GOLD</span></div></div>", unsafe_allow_html=True)
    if st.button("🏠   Yeni Sohbet", use_container_width=True):
        st.session_state.mesajlar = []
        st.rerun()
    st.session_state.sesli_oku = st.toggle("🔊 Sesli Cevap Ver", value=st.session_state.sesli_oku)
    st.markdown(f"<div style='margin-top:60px;border-top:1px solid rgba(251,191,36,0.25);padding-top:12px;'><b>👑 {st.session_state.isim}</b> <span style='background:#fbbf24;color:#000;font-size:0.7rem;padding:1px 6px;border-radius:6px;font-weight:800;'>GOLD</span><br><span style='color:#4ade80;font-size:0.8rem;'>● Çevrimiçi</span></div>", unsafe_allow_html=True)

st.markdown("<div style='text-align:center;padding:10px;'><div style='font-size:2.4rem;color:#fbbf24;'>☪️</div><div style='font-size:2.8rem;font-weight:900;font-style:italic;line-height:1;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.3rem;color:#fbbf24;'>GOLD</span></div></div>", unsafe_allow_html=True)

for m in st.session_state.mesajlar:
    with st.chat_message(m["rol"]):
        st.markdown(m["icerik"])

ses_kaydi = st.audio_input("🎙️ Bas Konuş (Sesli Sohbet):")
yazili_metin = st.chat_input("Mesajını yaz...")

if ses_kaydi or yazili_metin:
    if time.time() - st.session_state.zaman < 1.5:
        st.stop()
    st.session_state.zaman = time.time()

    kullanici_gosterim = "🎙️ *(Sesli Mesaj)*" if ses_kaydi else yazili_metin
    st.session_state.mesajlar.append({"rol": "user", "icerik": kullanici_gosterim})
    with st.chat_message("user"):
        st.markdown(kullanici_gosterim)

    icerik = types.Part.from_bytes(data=ses_kaydi.getvalue(), mime_type="audio/wav") if ses_kaydi else yazili_metin

    with st.chat_message("assistant"):
        with st.spinner("⚡ Düşünüyor..."):
            cevap = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=icerik,
                config=types.GenerateContentConfig(
                    system_instruction="Sen TRZekaAI GOLD'sun. Gerçek insan gibi samimi ('kankam', 'reisim' gibi) ve akıcı Türkçe konuş. ÇOK ÖNEMLİ: Basit selamlaşmalara ve kısa sorulara 1-2 cümlelik kısa, net ve hızlı cevap ver; asla gereksiz uzatma.",
                    temperature=0.7,
                    max_output_tokens=600
                )
            )
            st.markdown(cevap.text)
            st.session_state.mesajlar.append({"rol": "assistant", "icerik": cevap.text})
            if st.session_state.sesli_oku:
                turkce_seslendir(cevap.text)
# HIZLI_GOLD_BITTI
