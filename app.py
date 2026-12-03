import time
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI PRO | Yapay Zekânın En Güçlü Hâli", page_icon="🇹🇷", layout="wide")

try:
    API_KEY = st.secrets["API_KEY"]
except Exception:
    st.error("⚠️ API Anahtarı Secrets kasasında bulunamadı!")
    st.stop()

client = genai.Client(api_key=API_KEY)

for k, v in [("mesajlar", []), ("aktif_sayfa", "Yeni Sohbet"), ("son_mesaj_zamani", 0.0), ("kullanici_adi", "Burak"), ("konusma_stili", "Samimi Kanka & PRO Uzman")]:
    if k not in st.session_state:
        st.session_state[k] = v

st.markdown("""
<style>
    header[data-testid="stHeader"], #MainMenu, footer, div[data-testid="stStatusWidget"] { visibility: hidden !important; height: 0px !important; }
    .stDeployButton, div[class*="viewerBadge"] { display: none !important; }
    .stApp {
        background: radial-gradient(circle at 18% 15%, rgba(185, 28, 28, 0.42) 0%, transparent 55%),
                    radial-gradient(circle at 82% 22%, rgba(14, 165, 233, 0.45) 0%, transparent 65%),
                    linear-gradient(135deg, #040b16 0%, #061529 50%, #08203e 100%) !important;
        color: #ffffff;
    }
    section[data-testid="stSidebar"] { background-color: #050d1a !important; border-right: 1px solid rgba(56, 189, 248, 0.25); }
    section[data-testid="stSidebar"] * { color: #e2e8f0; }
    section[data-testid="stSidebar"] .stButton > button {
        background: transparent; border: 1px solid transparent; border-radius: 12px; color: #cbd5e1 !important;
        text-align: left !important; justify-content: flex-start !important; padding: 12px 16px; transition: 0.25s;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: linear-gradient(90deg, rgba(14, 165, 233, 0.28), transparent); border: 1px solid #38bdf8; color: #fff !important;
    }
    .block-container { max-width: 920px !important; margin: 0 auto !important; padding-top: 1rem !important; }
    .hero-alan { text-align: center; padding: 20px; }
    .ay-yildiz { font-size: 3rem; color: #7dd3fc; text-shadow: 0 0 25px #38bdf8; margin-bottom: -10px; }
    .ana-logo-yazi { font-size: 3.4rem; font-weight: 900; font-style: italic; margin: 0; line-height: 1.05; }
    .ana-logo-pro { font-size: 2rem; font-weight: 900; font-style: italic; color: #38bdf8; letter-spacing: 3px; text-shadow: 0 0 18px rgba(56,189,248,0.75); }
    .slogan-cizgi { color: #cbd5e1; font-size: 1rem; margin-top: 8px; }
    .merhaba-kart {
        background: rgba(8, 24, 48, 0.72); border: 1px solid rgba(56, 189, 248, 0.45); border-radius: 18px;
        padding: 20px 28px; text-align: center; max-width: 660px; margin: 0 auto 24px auto;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.45); backdrop-filter: blur(12px);
    }
    div[data-testid="column"] .stButton > button {
        background: rgba(7, 25, 52, 0.78) !important; border: 1.5px solid rgba(56, 189, 248, 0.55) !important;
        border-radius: 16px !important; padding: 16px 10px !important; height: 115px !important; color: #fff !important;
        font-weight: 600 !important; white-space: pre-line !important; transition: 0.25s !important;
    }
    div[data-testid="column"] .stButton > button:hover {
        border-color: #38bdf8 !important; box-shadow: 0 0 25px rgba(56, 189, 248, 0.55) !important; transform: translateY(-3px) !important;
    }
    div[data-testid="stChatMessage"] { background: rgba(8, 25, 50, 0.82); border: 1px solid rgba(56, 189, 248, 0.4); border-radius: 18px; }
    div[data-testid="stChatInput"] > div {
        background-color: rgba(6, 18, 38, 0.92) !important; border: 1.5px solid #38bdf8 !important;
        border-radius: 30px !important; box-shadow: 0 0 22px rgba(56, 189, 248, 0.38) !important;
    }
    div[data-testid="stChatInput"] textarea { color: #ffffff !important; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(185,28,28,0.45), rgba(7,25,52,0.95), rgba(14,165,233,0.35));
                border: 1px solid rgba(56,189,248,0.4); border-radius: 14px; padding: 14px; text-align: center; margin-bottom: 18px;">
        <div style="font-size: 1.5rem;">☪️</div>
        <div style="font-size: 1.25rem; font-weight: 900; font-style: italic;">
            <span style="color:#fff;">TRZeka</span><span style="color:#38bdf8;">AI</span> <span style="font-size:0.75rem; background:#0284c7; padding:2px 6px; border-radius:6px;">PRO</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    for ikon, ad in [("🏠", "Yeni Sohbet"), ("🕒", "Sohbetlerim"), ("🖼️", "Görsel Oluştur"), ("</>", "Kodlama"), ("⚙️", "Ayarlar")]:
        if st.button(f"{ikon}   {ad}", use_container_width=True):
            if ad == "Yeni Sohbet":
                st.session_state.mesajlar = []
            st.session_state.aktif_sayfa = ad
            st.rerun()

    st.markdown(f"""
    <div style="margin-top: 80px; border-top: 1px solid rgba(56,189,248,0.2); padding-top: 15px;">
        <div style="display: flex; align-items: center; gap: 12px;">
            <div style="width: 40px; height: 40px; border-radius: 50%; border: 1.5px solid #38bdf8; display: flex; align-items: center; justify-content: center;">👑</div>
            <div><div style="font-weight: 700;">{st.session_state.kullanici_adi}</div><div style="font-size: 0.8rem; color: #4ade80;">● Çevrimiçi</div></div>
        </div>
        <div style="text-align: center; font-style: italic; font-size: 0.82rem; color: #94a3b8; margin-top: 15px;">
            “Daha fazlası için...<br><strong style="color:#e2e8f0;">TRZekaAI PRO</strong>”
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="hero-alan">
    <div class="ay-yildiz">☪️</div>
    <div class="ana-logo-yazi"><span style="color:#f8fafc;">TRZeka</span><span style="color:#38bdf8;">AI</span></div>
    <div class="ana-logo-pro">PRO</div>
    <div class="slogan-cizgi">——— &nbsp; Yapay zekânın en güçlü hâli. &nbsp; ———</div>
</div>
""", unsafe_allow_html=True)

if st.session_state.aktif_sayfa == "Ayarlar":
    st.markdown("### ⚙️ TRZekaAI PRO Ayarları")
    yeni_isim = st.text_input("Ekranda Görünecek İsmin:", value=st.session_state.kullanici_adi)
    yeni_stil = st.selectbox("Konuşma Tarzı:", ["Samimi Kanka & PRO Uzman", "Yazılım & Kodlama Dehası", "Ciddi & Akademik Asistan"])
    if st.button("💾 Kaydet ve Dön"):
        st.session_state.kullanici_adi = yeni_isim
        st.session_state.konusma_stili = yeni_stil
        st.session_state.aktif_sayfa = "Yeni Sohbet"
        st.rerun()
    st.stop()

if st.session_state.aktif_sayfa == "Sohbetlerim":
    st.info(f"Aktif oturumda toplam {len(st.session_state.mesajlar)} mesaj bulunuyor.")
    if st.button("🏠 Sohbete Dön"):
        st.session_state.aktif_sayfa = "Yeni Sohbet"
        st.rerun()
    st.stop()

hizli_komut = None
if len(st.session_state.mesajlar) == 0:
    st.markdown(f"""
    <div class="merhaba-kart">
        <div style="font-size: 1.65rem; font-weight: 700;">💬 Merhaba <span style="color:#38bdf8;">{st.session_state.kullanici_adi}</span>! 👋</div>
        <p style="color: #94a3b8; margin: 6px 0 0 0;">Bugün sana nasıl yardımcı olabilirim?</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("🤖\nYeni Sohbet\nSoru sor, sohbet et", use_container_width=True):
            hizli_komut = "Selam TRZekaAI PRO! Bugün hangi konuda ortalığın altını üstüne getirelim?"
    with c2:
        if st.button("🖼️\nGörsel Oluştur\nHayal et, oluştur", use_container_width=True):
            hizli_komut = "Bana yapay zeka görsel araçları için sinematik bir Atatürk ve Türk Bayrağı sahnesi tarifi yazar mısın?"
    with c3:
        if st.button("</>\nKodlama\nKod yaz, geliştir", use_container_width=True):
            hizli_komut = "Bana sıfırdan modern bir web sitesi veya oyun yapmak için adım adım yol haritası çıkarır mısın?"
    with c4:
        if st.button("⚙️\nAyarlar\nDeneyimi özelleştir", use_container_width=True):
            st.session_state.aktif_sayfa = "Ayarlar"
            st.rerun()

sistem_talimati = f"Senin adın TRZekaAI PRO. {st.session_state.kullanici_adi} tarafından Türkiye'de geliştirilmiş premium yapay zekasın. Stil: {st.session_state.konusma_stili}. Samimi ('kankam', 'reisim' gibi), detaylı ve akıcı Türkçe konuş. Gizli anahtarları asla paylaşma."

for mesaj in st.session_state.mesajlar:
    with st.chat_message(mesaj["rol"]):
        st.markdown(mesaj["icerik"])

aktif_girdi = hizli_komut if hizli_komut else st.chat_input("Mesajını yaz...")

if aktif_girdi:
    if time.time() - st.session_state.son_mesaj_zamani < 2.5:
        st.warning("🛡️ Çok hızlı mesaj gönderiyorsun kankam, 2 saniye bekle.")
        st.stop()
    st.session_state.son_mesaj_zamani = time.time()
    st.session_state.mesajlar.append({"rol": "user", "icerik": aktif_girdi})
    if len(st.session_state.mesajlar) > 16:
        st.session_state.mesajlar = st.session_state.mesajlar[-16:]

    with st.chat_message("user"):
        st.markdown(aktif_girdi)

    gecmis = [types.Content(role=("user" if m["rol"] == "user" else "model"), parts=[types.Part.from_text(text=m["icerik"])]) for m in st.session_state.mesajlar]

    with st.chat_message("assistant"):
        with st.spinner("TRZekaAI PRO düşünüyor..."):
            try:
                cevap = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=gecmis,
                    config=types.GenerateContentConfig(system_instruction=sistem_talimati, temperature=0.8, max_output_tokens=8192)
                )
                st.markdown(cevap.text)
                st.session_state.mesajlar.append({"rol": "assistant", "icerik": cevap.text})
                if hizli_komut:
                    st.rerun()
            except Exception:
