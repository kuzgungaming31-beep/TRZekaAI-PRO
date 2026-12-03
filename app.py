import time
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI PRO", page_icon="🇹🇷", layout="wide")
client = genai.Client(api_key=st.secrets["API_KEY"])

for k, v in [("mesajlar", []), ("sayfa", "Yeni Sohbet"), ("zaman", 0.0), ("isim", "Burak"), ("stil", "Samimi Kanka & PRO Uzman")]:
    if k not in st.session_state:
        st.session_state[k] = v

st.markdown("""
<style>
    header[data-testid="stHeader"], #MainMenu, footer, div[data-testid="stStatusWidget"], .stDeployButton, div[class*="viewerBadge"] { display: none !important; }
    .stApp { background: radial-gradient(circle at 18% 15%, rgba(185,28,28,0.42), transparent 55%), radial-gradient(circle at 82% 22%, rgba(14,165,233,0.45), transparent 65%), linear-gradient(135deg, #040b16, #061529, #08203e) !important; color: #fff; }
    section[data-testid="stSidebar"] { background-color: #050d1a !important; border-right: 1px solid rgba(56,189,248,0.25); }
    section[data-testid="stSidebar"] * { color: #e2e8f0; }
    section[data-testid="stSidebar"] .stButton > button { background: transparent; border: 1px solid transparent; border-radius: 12px; color: #cbd5e1 !important; text-align: left !important; justify-content: flex-start !important; padding: 12px 16px; }
    section[data-testid="stSidebar"] .stButton > button:hover { background: rgba(14,165,233,0.25); border: 1px solid #38bdf8; color: #fff !important; }
    .block-container { max-width: 920px !important; margin: 0 auto !important; padding-top: 1rem !important; }
    div[data-testid="column"] .stButton > button { background: rgba(7,25,52,0.8) !important; border: 1.5px solid rgba(56,189,248,0.55) !important; border-radius: 16px !important; height: 110px !important; color: #fff !important; font-weight: 600 !important; white-space: pre-line !important; }
    div[data-testid="column"] .stButton > button:hover { border-color: #38bdf8 !important; box-shadow: 0 0 22px rgba(56,189,248,0.55) !important; }
    div[data-testid="stChatMessage"] { background: rgba(8,25,50,0.82); border: 1px solid rgba(56,189,248,0.4); border-radius: 18px; }
    div[data-testid="stChatInput"] > div { background-color: rgba(6,18,38,0.92) !important; border: 1.5px solid #38bdf8 !important; border-radius: 30px !important; box-shadow: 0 0 22px rgba(56,189,248,0.38) !important; }
    div[data-testid="stChatInput"] textarea { color: #fff !important; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("<div style='background:linear-gradient(135deg,rgba(185,28,28,0.45),rgba(7,25,52,0.95),rgba(14,165,233,0.35));border:1px solid rgba(56,189,248,0.4);border-radius:14px;padding:14px;text-align:center;margin-bottom:16px;'><div style='font-size:1.5rem;'>☪️</div><div style='font-size:1.25rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#38bdf8;'>AI</span> <span style='font-size:0.75rem;background:#0284c7;padding:2px 6px;border-radius:6px;'>PRO</span></div></div>", unsafe_allow_html=True)
    for ikon, ad in [("🏠", "Yeni Sohbet"), ("🕒", "Sohbetlerim"), ("🖼️", "Görsel Oluştur"), ("</>", "Kodlama"), ("⚙️", "Ayarlar")]:
        if st.button(f"{ikon}   {ad}", use_container_width=True):
            if ad == "Yeni Sohbet":
                st.session_state.mesajlar = []
            st.session_state.sayfa = ad
            st.rerun()
    st.markdown(f"<div style='margin-top:70px;border-top:1px solid rgba(56,189,248,0.2);padding-top:14px;'><b>👑 {st.session_state.isim}</b><br><span style='color:#4ade80;font-size:0.8rem;'>● Çevrimiçi</span><p style='text-align:center;font-style:italic;font-size:0.8rem;color:#94a3b8;margin-top:14px;'>“Daha fazlası için...<br><b>TRZekaAI PRO</b>”</p></div>", unsafe_allow_html=True)

st.markdown("<div style='text-align:center;padding:18px;'><div style='font-size:3rem;color:#7dd3fc;text-shadow:0 0 25px #38bdf8;'>☪️</div><div style='font-size:3.4rem;font-weight:900;font-style:italic;line-height:1;'>TRZeka<span style='color:#38bdf8;'>AI</span></div><div style='font-size:2rem;font-weight:900;font-style:italic;color:#38bdf8;letter-spacing:3px;'>PRO</div><div style='color:#cbd5e1;margin-top:6px;'>——— &nbsp; Yapay zekânın en güçlü hâli. &nbsp; ———</div></div>", unsafe_allow_html=True)

if st.session_state.sayfa == "Ayarlar":
    st.session_state.isim = st.text_input("Ekranda Görünecek İsmin:", value=st.session_state.isim)
    st.session_state.stil = st.selectbox("Konuşma Tarzı:", ["Samimi Kanka & PRO Uzman", "Yazılım & Kodlama Dehası", "Ciddi & Akademik Asistan"])
    if st.button("💾 Kaydet ve Dön"):
        st.session_state.sayfa = "Yeni Sohbet"
        st.rerun()
    st.stop()

if st.session_state.sayfa == "Sohbetlerim":
    st.info(f"Aktif oturumda {len(st.session_state.mesajlar)} mesaj bulunuyor.")
    if st.button("🏠 Sohbete Dön"):
        st.session_state.sayfa = "Yeni Sohbet"
        st.rerun()
    st.stop()

komut = None
if not st.session_state.mesajlar:
    st.markdown(f"<div style='background:rgba(8,24,48,0.72);border:1px solid rgba(56,189,248,0.45);border-radius:18px;padding:20px;text-align:center;max-width:650px;margin:0 auto 22px auto;'><div style='font-size:1.6rem;font-weight:700;'>💬 Merhaba <span style='color:#38bdf8;'>{st.session_state.isim}</span>! 👋</div><p style='color:#94a3b8;margin:4px 0 0 0;'>Bugün sana nasıl yardımcı olabilirim?</p></div>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("🤖\nYeni Sohbet\nSoru sor, sohbet et", use_container_width=True):
            komut = "Selam TRZekaAI PRO! Bugün hangi konuda ortalığın altını üstüne getirelim?"
    with c2:
        if st.button("🖼️\nGörsel Oluştur\nHayal et, oluştur", use_container_width=True):
            komut = "Bana yapay zeka görsel araçları için sinematik bir Atatürk ve Türk Bayrağı sahnesi tarifi yazar mısın?"
    with c3:
        if st.button("</>\nKodlama\nKod yaz, geliştir", use_container_width=True):
            komut = "Bana sıfırdan modern bir web sitesi veya oyun yapmak için adım adım yol haritası çıkarır mısın?"
    with c4:
        if st.button("⚙️\nAyarlar\nDeneyimi özelleştir", use_container_width=True):
            st.session_state.sayfa = "Ayarlar"
            st.rerun()

for m in st.session_state.mesajlar:
    with st.chat_message(m["rol"]):
        st.markdown(m["icerik"])

girdi = komut if komut else st.chat_input("Mesajını yaz...")
if girdi:
    if time.time() - st.session_state.zaman < 2.5:
        st.warning("🛡️ Çok hızlı mesaj gönderiyorsun kankam, 2 saniye bekle.")
        st.stop()
    st.session_state.zaman = time.time()
    st.session_state.mesajlar.append({"rol": "user", "icerik": girdi})
    with st.chat_message("user"):
        st.markdown(girdi)
    gecmis = [types.Content(role=("user" if m["rol"] == "user" else "model"), parts=[types.Part.from_text(text=m["icerik"])]) for m in st.session_state.mesajlar[-16:]]
    with st.chat_message("assistant"):
        with st.spinner("TRZekaAI PRO düşünüyor..."):
            cevap = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=gecmis,
                config=types.GenerateContentConfig(system_instruction=f"Sen TRZekaAI PRO'sun. {st.session_state.isim} tarafından Türkiye'de geliştirildin. Stil: {st.session_state.stil}. Samimi ('kankam', 'reisim' gibi), detaylı ve Türkçe konuş.", temperature=0.8)
            )
            st.markdown(cevap.text)
            st.session_state.mesajlar.append({"rol": "assistant", "icerik": cevap.text})
            if komut:
                st.rerun()
# BITTI
