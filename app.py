import time
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI PRO | Yapay Zekânın En Güçlü Hâli", page_icon="🇹🇷", layout="wide")

try:
    API_KEY = st.secrets["API_KEY"]
except Exception:
    st.error("⚠️ Güvenlik Uyarısı: API Anahtarı henüz Secrets kasasına eklenmemiş!")
    st.stop()

client = genai.Client(api_key=API_KEY)

if "mesajlar" not in st.session_state:
    st.session_state.mesajlar = []
if "aktif_sayfa" not in st.session_state:
    st.session_state.aktif_sayfa = "Yeni Sohbet"
if "son_mesaj_zamani" not in st.session_state:
    st.session_state.son_mesaj_zamani = 0.0
if "kullanici_adi" not in st.session_state:
    st.session_state.kullanici_adi = "Burak"
if "konusma_stili" not in st.session_state:
    st.session_state.konusma_stili = "Samimi Kanka & PRO Uzman"

st.markdown("""
<style>
    header[data-testid="stHeader"], #MainMenu, footer, div[data-testid="stStatusWidget"] {
        visibility: hidden !important;
        height: 0px !important;
    }
    .stDeployButton, div[class*="viewerBadge"] {
        display: none !important;
    }
    .stApp {
        background: 
            radial-gradient(circle at 18% 15%, rgba(185, 28, 28, 0.42) 0%, rgba(127, 29, 29, 0.15) 28%, transparent 55%),
            radial-gradient(circle at 82% 22%, rgba(14, 165, 233, 0.45) 0%, rgba(2, 132, 199, 0.2) 35%, transparent 65%),
            linear-gradient(135deg, #040b16 0%, #061529 50%, #08203e 100%) !important;
        color: #ffffff;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    section[data-testid="stSidebar"] {
        background-color: #050d1a !important;
        border-right: 1px solid rgba(56, 189, 248, 0.25);
        width: 270px !important;
    }
    section[data-testid="stSidebar"] * {
        color: #e2e8f0;
    }
    section[data-testid="stSidebar"] .stButton > button {
        background: transparent;
        border: 1px solid transparent;
        border-radius: 12px;
        color: #cbd5e1 !important;
        text-align: left !important;
        justify-content: flex-start !important;
        padding: 12px 16px;
        font-size: 0.98rem;
        font-weight: 500;
        transition: all 0.25s ease;
        margin-bottom: 4px;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: linear-gradient(90deg, rgba(14, 165, 233, 0.28) 0%, rgba(14, 165, 233, 0.05) 100%);
        border: 1px solid #38bdf8;
        color: #ffffff !important;
        box-shadow: 0 0 18px rgba(56, 189, 248, 0.35);
    }
    .block-container {
        max-width: 920px !important;
        margin: 0 auto !important;
        padding-top: 1rem !important;
    }
    .hero-alan {
        text-align: center;
        padding: 24px 20px 16px 20px;
        border-radius: 24px;
        margin-bottom: 16px;
    }
    .ay-yildiz {
        font-size: 3.1rem;
        color: #7dd3fc;
        text-shadow: 0 0 25px #38bdf8, 0 0 45px #0284c7;
        margin-bottom: -10px;
    }
    .ana-logo-yazi {
        font-size: 3.5rem;
        font-weight: 900;
        font-style: italic;
        letter-spacing: -1px;
        margin: 0;
        line-height: 1.05;
        text-shadow: 0 4px 25px rgba(0, 0, 0, 0.8);
    }
    .ana-logo-tr {
        color: #f8fafc;
    }
    .ana-logo-ai {
        color: #38bdf8;
        text-shadow: 0 0 20px rgba(56, 189, 248, 0.8);
    }
    .ana-logo-pro {
        font-size: 2rem;
        font-weight: 900;
        font-style: italic;
        color: #38bdf8;
        letter-spacing: 3px;
        text-shadow: 0 0 18px rgba(56, 189, 248, 0.75);
        margin-top: -4px;
    }
    .slogan-cizgi {
        color: #cbd5e1;
        font-size: 1rem;
        letter-spacing: 1px;
        margin-top: 8px;
        opacity: 0.9;
    }
    .merhaba-kart {
        background: rgba(8, 24, 48, 0.72);
        border: 1px solid rgba(56, 189, 248, 0.45);
        border-radius: 18px;
        padding: 20px 28px;
        text-align: center;
        max-width: 660px;
        margin: 0 auto 24px auto;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.45), inset 0 0 20px rgba(56, 189, 248, 0.12);
        backdrop-filter: blur(12px);
    }
    .merhaba-baslik {
        font-size: 1.65rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 6px;
    }
    .merhaba-alt {
        font-size: 0.98rem;
        color: #94a3b8;
        margin: 0;
    }
    div[data-testid="column"] .stButton > button {
        background: rgba(7, 25, 52, 0.78) !important;
        border: 1.5px solid rgba(56, 189, 248, 0.55) !important;
        border-radius: 16px !important;
        padding: 18px 10px !important;
        height: 118px !important;
        color: #ffffff !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        line-height: 1.4 !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4), inset 0 0 15px rgba(14, 165, 233, 0.15) !important;
        transition: all 0.25s ease !important;
        white-space: pre-line !important;
    }
    div[data-testid="column"] .stButton > button:hover {
        border-color: #38bdf8 !important;
        background: rgba(12, 45, 88, 0.92) !important;
        box-shadow: 0 0 25px rgba(56, 189, 248, 0.55) !important;
        transform: translateY(-3px) !important;
    }
    div[data-testid="stChatMessage"] {
        background: rgba(8, 25, 50, 0.82);
        border: 1px solid rgba(56, 189, 248, 0.4);
        border-radius: 18px;
        padding: 14px 18px;
        margin-bottom: 12px;
        backdrop-filter: blur(8px);
    }
    div[data-testid="stChatInput"] {
        background: transparent !important;
    }
    div[data-testid="stChatInput"] > div {
        background-color: rgba(6, 18, 38, 0.92) !important;
        border: 1.5px solid #38bdf8 !important;
        border-radius: 30px !important;
        box-shadow: 0 0 22px rgba(56, 189, 248, 0.38) !important;
        padding: 4px 10px !important;
    }
    div[data-testid="stChatInput"] textarea {
        color: #ffffff !important;
    }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(185,28,28,0.45) 0%, rgba(7,25,52,0.95) 60%, rgba(14,165,233,0.35) 100%);
                border: 1px solid rgba(56,189,248,0.4); border-radius: 14px; padding: 14px; text-align: center; margin-bottom: 18px;">
        <div style="font-size: 1.5rem; color: #ffffff; text-shadow: 0 0 10px #ef4444;">☪️</div>
        <div style="font-size: 1.25rem; font-weight: 900; font-style: italic; letter-spacing: 0.5px;">
            <span style="color:#ffffff;">TRZeka</span><span style="color:#38bdf8;">AI</span> 
            <span style="font-size:0.75rem; background:#0284c7; color:#fff; padding:2px 6px; border-radius:6px;">PRO</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🏠   Yeni Sohbet", use_container_width=True):
        st.session_state.mesajlar = []
        st.session_state.aktif_sayfa = "Yeni Sohbet"
        st.rerun()

    if st.button("🕒   Sohbetlerim", use_container_width=True):
        st.session_state.aktif_sayfa = "Sohbetlerim"

    if st.button("🖼️   Görsel Oluştur", use_container_width=True):
        st.session_state.aktif_sayfa = "Görsel Oluştur"

    if st.button("</>   Kodlama", use_container_width=True):
        st.session_state.aktif_sayfa = "Kodlama"

    if st.button("⚙️   Ayarlar", use_container_width=True):
        st.session_state.aktif_sayfa = "Ayarlar"

    st.markdown("<div style='height: 75px;'></div>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color: rgba(56,189,248,0.2); margin: 10px 0;'>", unsafe_allow_html=True)

    st.markdown(f"""
    <div style="display: flex; align-items: center; gap: 12px; padding: 8px 6px;">
        <div style="width: 42px; height: 42px; border-radius: 50%; background: rgba(14,165,233,0.2);
                    border: 1.5px solid #38bdf8; display: flex; align-items: center; justify-content: center; font-size: 1.2rem;">
            👑
        </div>
        <div>
            <div style="font-weight: 700; font-size: 1rem; color: #ffffff;">{st.session_state.kullanici_adi}</div>
            <div style="font-size: 0.8rem; color: #4ade80;">● Çevrimiçi</div>
        </div>
    </div>
    <hr style='border-color: rgba(56,189,248,0.2); margin: 10px 0;'>
    <div style="text-align: center; font-style: italic; font-size: 0.82rem; color: #94a3b8; padding-top: 4px;">
        “Daha fazlası için...<br><strong style="color:#e2e8f0;">TRZekaAI PRO</strong>”
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="hero-alan">
    <div class="ay-yildiz">☪️</div>
    <div class="ana-logo-yazi">
        <span class="ana-logo-tr">TRZeka</span><span class="ana-logo-ai">AI</span>
    </div>
    <div class="ana-logo-pro">PRO</div>
    <div class="slogan-cizgi">——— &nbsp; Yapay zekânın en güçlü hâli. &nbsp; ———</div>
</div>
""", unsafe_allow_html=True)

if st.session_state.aktif_sayfa == "Ayarlar":
    st.markdown("### ⚙️ TRZekaAI PRO Ayarları")
    yeni_isim = st.text_input("Ekranda Görünecek İsmin:", value=st.session_state.kullanici_adi)
    yeni_stil = st.selectbox("Yapay Zeka Konuşma Tarzı:", ["Samimi Kanka & PRO Uzman", "Yazılım & Kodlama Dehası", "Ciddi & Akademik Asistan"])
    if st.button("💾 Ayarları Kaydet ve Sohbete Dön"):
        st.session_state.kullanici_adi = yeni_isim
        st.session_state.konusma_stili = yeni_stil
        st.session_state.aktif_sayfa = "Yeni Sohbet"
        st.rerun()
    st.stop()

if st.session_state.aktif_sayfa == "Sohbetlerim":
    st.markdown("### 🕒 Aktif Oturum Geçmişi")
    if len(st.session_state.mesajlar) == 0:
        st.info("Henüz bir sohbet başlatmadın kankam. Yeni Sohbet'e geçip ilk mesajını yazabilirsin!")
    else:
        st.success(f"Şu anki oturumda toplam {len(st.session_state.mesajlar)} mesaj bulunuyor.")
    if st.button("🏠 Sohbet Ekranına Dön"):
