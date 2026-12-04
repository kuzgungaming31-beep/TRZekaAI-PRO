import io
import time
import streamlit as st
import streamlit.components.v1 as components
import speech_recognition as sr
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI GOLD PRO", page_icon="👑", layout="wide")
client = genai.Client(api_key=st.secrets["API_KEY"])

for k, v in [("mesajlar", []), ("sayfa", "Yeni Sohbet"), ("zaman", 0.0), ("isim", "Burak"), ("stil", "Samimi Kanka & GOLD Uzman"), ("sesli_oku", True)]:
    if k not in st.session_state:
        st.session_state[k] = v

st.markdown("""
<style>
    header[data-testid="stHeader"], #MainMenu, footer, div[data-testid="stStatusWidget"], .stDeployButton, div[class*="viewerBadge"] { display: none !important; }
    .stApp { background: radial-gradient(circle at 18% 15%, rgba(185,28,28,0.38), transparent 55%), radial-gradient(circle at 82% 20%, rgba(245,158,11,0.28), transparent 60%), linear-gradient(135deg, #050a14, #091526, #0d1f3a) !important; color: #fff; }
    section[data-testid="stSidebar"] { background-color: #050a14 !important; border-right: 1.5px solid rgba(251,191,36,0.45); }
    section[data-testid="stSidebar"] * { color: #f8fafc; }
    section[data-testid="stSidebar"] .stButton > button { background: transparent; border: 1px solid transparent; border-radius: 12px; color: #e2e8f0 !important; text-align: left !important; justify-content: flex-start !important; padding: 11px 15px; }
    section[data-testid="stSidebar"] .stButton > button:hover { background: linear-gradient(90deg, rgba(245,158,11,0.25), transparent); border: 1px solid #fbbf24; color: #fbbf24 !important; }
    .block-container { max-width: 920px !important; margin: 0 auto !important; padding-top: 1rem !important; }
    div[data-testid="column"] .stButton > button { background: rgba(10,20,40,0.85) !important; border: 1.5px solid rgba(251,191,36,0.6) !important; border-radius: 16px !important; height: 110px !important; color: #fff !important; font-weight: 600 !important; white-space: pre-line !important; }
    div[data-testid="column"] .stButton > button:hover { border-color: #fbbf24 !important; box-shadow: 0 0 22px rgba(251,191,36,0.5) !important; transform: translateY(-2px) !important; }
    div[data-testid="stChatMessage"] { background: rgba(10,22,44,0.85); border: 1px solid rgba(251,191,36,0.45); border-radius: 18px; }
    div[data-testid="stChatInput"] > div { background-color: rgba(6,14,28,0.95) !important; border: 1.5px solid #fbbf24 !important; border-radius: 30px !important; box-shadow: 0 0 20px rgba(251,191,36,0.35) !important; }
    div[data-testid="stChatInput"] textarea { color: #fff !important; }
</style>
""", unsafe_allow_html=True)

def turkce_seslendir(metin):
    temiz = metin.replace('"', '').replace("'", "").replace("\n", " ").replace("*", "")[:600]
    components.html(f"<script>window.speechSynthesis.cancel(); var u = new SpeechSynthesisUtterance('{temiz}'); u.lang = 'tr-TR'; u.rate = 1.05; window.speechSynthesis.speak(u);</script>", height=0)

with st.sidebar:
    st.markdown("<div style='background:linear-gradient(135deg,rgba(185,28,28,0.45),rgba(10,20,40,0.95),rgba(245,158,11,0.35));border:1.5px solid #fbbf24;border-radius:14px;padding:14px;text-align:center;margin-bottom:14px;'><div style='font-size:1.4rem;'>☪️</div><div style='font-size:1.25rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:0.75rem;background:linear-gradient(90deg,#f59e0b,#fbbf24);color:#000;padding:2px 7px;border-radius:6px;font-weight:900;'>GOLD</span></div></div>", unsafe_allow_html=True)
    for ikon, ad in [("🏠", "Yeni Sohbet"), ("🕒", "Sohbetlerim"), ("🖼️", "Görsel Oluştur"), ("</>", "Kodlama"), ("⚙️", "Ayarlar")]:
        if st.button(f"{ikon}   {ad}", use_container_width=True):
            if ad == "Yeni Sohbet":
                st.session_state.mesajlar = []
            st.session_state.sayfa = ad
            st.rerun()
    st.markdown("---")
    st.session_state.sesli_oku = st.toggle("🔊 Cevapları Sesli Oku", value=st.session_state.sesli_oku)
    st.markdown(f"<div style='margin-top:45px;border-top:1px solid rgba(251,191,36,0.25);padding-top:12px;'><b>👑 {st.session_state.isim}</b> <span style='background:#fbbf24;color:#000;font-size:0.7rem;padding:1px 6px;border-radius:6px;font-weight:800;'>VIP GOLD</span><br><span style='color:#4ade80;font-size:0.8rem;'>● Çevrimiçi</span><p style='text-align:center;font-style:italic;font-size:0.8rem;color:#cbd5e1;margin-top:12px;'>“Daha fazlası için...<br><b style='color:#fbbf24;'>TRZekaAI GOLD PRO</b>”</p></div>", unsafe_allow_html=True)

st.markdown("<div style='text-align:center;padding:14px;'><div style='font-size:2.8rem;color:#fbbf24;text-shadow:0 0 25px #f59e0b;'>☪️</div><div style='font-size:3.3rem;font-weight:900;font-style:italic;line-height:1;'>TRZeka<span style='color:#fbbf24;'>AI</span></div><div style='font-size:1.6rem;font-weight:900;letter-spacing:3px;color:#fbbf24;text-shadow:0 0 15px rgba(251,191,36,0.7);'>👑 GOLD PREMIUM</div><div style='color:#e2e8f0;margin-top:6px;'>——— &nbsp; Sesli ve Sınırsız Yapay Zekânın Zirvesi. &nbsp; ———</div></div>", unsafe_allow_html=True)

if st.session_state.sayfa == "Ayarlar":
    st.session_state.isim = st.text_input("Ekranda Görünecek İsmin:", value=st.session_state.isim)
    st.session_state.stil = st.selectbox("Konuşma Tarzı:", ["Samimi Kanka & GOLD Uzman", "Yazılım & Kodlama Dehası", "Ciddi & Akademik Asistan"])
    if st.button("💾 Ayarları Kaydet ve Dön"):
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
    st.markdown(f"<div style='background:rgba(10,20,40,0.78);border:1.5px solid rgba(251,191,36,0.55);border-radius:18px;padding:18px;text-align:center;max-width:650px;margin:0 auto 20px auto;box-shadow:0 0 25px rgba(251,191,36,0.18);'><div style='font-size:1.6rem;font-weight:700;'>💬 Merhaba <span style='color:#fbbf24;'>{st.session_state.isim}</span>! 👑</div><p style='color:#cbd5e1;margin:4px 0 0 0;'>İster yaz, ister mikrofona basıp sesli konuş!</p></div>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("🤖\nYeni Sohbet\nSoru sor, sohbet et", use_container_width=True):
            komut = "Selam TRZekaAI GOLD! Bugün hangi imkansızı birlikte çözelim?"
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

ses_kaydi = st.audio_input("🎙️ Sesli Konuşmak İçin Mikrofona Bas:")
sesli_metin = None
if ses_kaydi:
    try:
        r = sr.Recognizer()
        with sr.AudioFile(io.BytesIO(ses_kaydi.getvalue())) as kaynak:
            sesli_metin = r.recognize_google(r.record(kaynak), language="tr-TR")
    except Exception:
        st.warning("🎙️ Sesin tam anlaşılamadı kankam, lütfen tekrar dene veya aşağıdan yaz.")

yazili_metin = st.chat_input("Mesajını yaz veya yukarıdan sesli konuş...")
girdi = komut or sesli_metin or yazili_metin

if girdi:
    if time.time() - st.session_state.zaman < 2.0:
        st.warning("🛡️ Çok hızlı mesaj gönderiyorsun kankam, 2 saniye bekle.")
        st.stop()
    st.session_state.zaman = time.time()
    st.session_state.mesajlar.append({"rol": "user", "icerik": girdi})
    with st.chat_message("user"):
        st.markdown(girdi)
    gecmis = [types.Content(role=("user" if m["rol"] == "user" else "model"), parts=[types.Part.from_text(text=m["icerik"])]) for m in st.session_state.mesajlar[-16:]]
    with st.chat_message("assistant"):
        with st.spinner("👑 TRZekaAI GOLD PRO düşünüyor..."):
            cevap = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=gecmis,
                config=types.GenerateContentConfig(system_instruction=f"Sen TRZekaAI GOLD PRO'sun. {st.session_state.isim} tarafından Türkiye'de geliştirilmiş en üst düzey premium yapay zekasın. Stil: {st.session_state.stil}. Samimi ('kankam', 'reisim' gibi), detaylı ve akıcı Türkçe konuş.", temperature=0.8)
            )
            st.markdown(cevap.text)
            st.session_state.mesajlar.append({"rol": "assistant", "icerik": cevap.text})
            if st.session_state.sesli_oku:
                turkce_seslendir(cevap.text)
            if komut:
                st.rerun()
# GOLD_BITTI
