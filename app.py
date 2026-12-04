import asyncio
import time
import edge_tts
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI GOLD PRO", page_icon="👑", layout="wide")
client = genai.Client(api_key=st.secrets["API_KEY"])

for k, v in [("mesajlar", []), ("sayfa", "Yeni Sohbet"), ("zaman", 0.0), ("isim", "Burak"), ("sesli_oku", True), ("ses_secimi", "tr-TR-AhmetNeural")]:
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
    div[data-testid="column"] .stButton > button { background: rgba(10,20,40,0.85) !important; border: 1.5px solid rgba(251,191,36,0.6) !important; border-radius: 16px !important; height: 108px !important; color: #fff !important; font-weight: 600 !important; white-space: pre-line !important; }
    div[data-testid="column"] .stButton > button:hover { border-color: #fbbf24 !important; box-shadow: 0 0 22px rgba(251,191,36,0.5) !important; transform: translateY(-2px) !important; }
    div[data-testid="stChatMessage"] { background: rgba(10,22,44,0.85); border: 1px solid rgba(251,191,36,0.45); border-radius: 18px; }
    div[data-testid="stChatInput"] > div { background-color: rgba(6,14,28,0.95) !important; border: 1.5px solid #fbbf24 !important; border-radius: 30px !important; }
    div[data-testid="stChatInput"] textarea { color: #fff !important; }
</style>
""", unsafe_allow_html=True)

async def hizli_ses_uret(metin, ses_kodu):
    temiz = metin.replace("*", "").replace("#", "").replace("`", "")
    iletisim = edge_tts.Communicate(temiz, ses_kodu, rate="+18%")
    ses_verisi = b""
    async for parca in iletisim.stream():
        if parca["type"] == "audio":
            ses_verisi += parca["data"]
    return ses_verisi

def seslendir(metin, ses_kodu):
    return asyncio.run(hizli_ses_uret(metin, ses_kodu))

with st.sidebar:
    st.markdown("<div style='background:linear-gradient(135deg,rgba(185,28,28,0.45),rgba(10,20,40,0.95),rgba(245,158,11,0.35));border:1.5px solid #fbbf24;border-radius:14px;padding:12px;text-align:center;margin-bottom:14px;'><div style='font-size:1.3rem;'>☪️</div><div style='font-size:1.2rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:0.7rem;background:#fbbf24;color:#000;padding:2px 6px;border-radius:6px;'>GOLD</span></div></div>", unsafe_allow_html=True)
    for ikon, ad in [("🏠", "Yeni Sohbet"), ("🕒", "Sohbetlerim"), ("🖼️", "Görsel Fikirleri"), ("</>", "Kodlama"), ("⚙️", "Ayarlar")]:
        if st.button(f"{ikon}   {ad}", use_container_width=True):
            if ad == "Yeni Sohbet":
                st.session_state.mesajlar = []
            st.session_state.sayfa = ad
            st.rerun()
    st.markdown("---")
    st.session_state.sesli_oku = st.toggle("🔊 Sesli Cevap", value=st.session_state.sesli_oku)
    secim = st.radio("🎙️ Ses Tonu:", ["Erkek (Ahmet)", "Kadın (Emel)"], horizontal=True)
    st.session_state.ses_secimi = "tr-TR-AhmetNeural" if "Ahmet" in secim else "tr-TR-EmelNeural"
    st.markdown(f"<div style='margin-top:30px;border-top:1px solid rgba(251,191,36,0.25);padding-top:12px;'><b>👑 {st.session_state.isim}</b> <span style='background:#fbbf24;color:#000;font-size:0.7rem;padding:1px 6px;border-radius:6px;font-weight:800;'>VIP GOLD</span><br><span style='color:#4ade80;font-size:0.8rem;'>● Çevrimiçi</span></div>", unsafe_allow_html=True)

st.markdown("<div style='text-align:center;padding:12px;'><div style='font-size:2.5rem;color:#fbbf24;text-shadow:0 0 20px #f59e0b;'>☪️</div><div style='font-size:3rem;font-weight:900;font-style:italic;line-height:1;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.5rem;color:#fbbf24;'>GOLD</span></div><div style='color:#cbd5e1;margin-top:6px;'>——— &nbsp; Sesli ve Sınırsız Yapay Zekânın Zirvesi. &nbsp; ———</div></div>", unsafe_allow_html=True)

if st.session_state.sayfa == "Ayarlar":
    st.session_state.isim = st.text_input("Ekranda Görünecek İsmin:", value=st.session_state.isim)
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
    st.markdown(f"<div style='background:rgba(10,20,40,0.78);border:1.5px solid rgba(251,191,36,0.55);border-radius:18px;padding:18px;text-align:center;max-width:650px;margin:0 auto 20px auto;'><div style='font-size:1.5rem;font-weight:700;'>💬 Merhaba <span style='color:#fbbf24;'>{st.session_state.isim}</span>! 👑</div><p style='color:#cbd5e1;margin:4px 0 0 0;'>İster yaz, ister mikrofona basıp hızlı ve net sesli sohbet et!</p></div>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("🤖\nYeni Sohbet\nSoru sor, sohbet et", use_container_width=True):
            komut = "Selam, bugün hangi konuda bana yardımcı olabilirsin?"
    with c2:
        if st.button("🖼️\nGörsel Fikirleri\nHayal et, tasarla", use_container_width=True):
            komut = "Bana yapay zeka görsel araçları için efsane bir Atatürk ve Türk Bayrağı sahnesi tarifi yazar mısın?"
    with c3:
        if st.button("</>\nKodlama\nKod yaz, geliştir", use_container_width=True):
            komut = "Bana sıfırdan modern bir web sitesi veya oyun yapmak için kısa ve net bir yol haritası ver."
    with c4:
        if st.button("⚙️\nAyarlar\nDeneyimi özelleştir", use_container_width=True):
            st.session_state.sayfa = "Ayarlar"
            st.rerun()

for m in st.session_state.mesajlar:
    with st.chat_message(m["rol"]):
        st.markdown(m["icerik"])
        if m.get("ses"):
            st.audio(m["ses"], format="audio/mp3")

ses_kaydi = st.audio_input("🎙️ Bas Konuş (Sesli Sohbet):")
yazili_metin = st.chat_input("Mesajını yaz...")
aktif_girdi = komut or ses_kaydi or yazili_metin

if aktif_girdi:
    if time.time() - st.session_state.zaman < 1.5:
        st.stop()
    st.session_state.zaman = time.time()

    kullanici_gosterim = "🎙️ *(Sesli Mesaj)*" if ses_kaydi else aktif_girdi
    st.session_state.mesajlar.append({"rol": "user", "icerik": kullanici_gosterim})
    with st.chat_message("user"):
        st.markdown(kullanici_gosterim)

    icerik = types.Part.from_bytes(data=ses_kaydi.getvalue(), mime_type="audio/wav") if ses_kaydi else aktif_girdi

    with st.chat_message("assistant"):
        with st.spinner("⚡ Düşünüyor..."):
            cevap = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=icerik,
                config=types.GenerateContentConfig(
                    system_instruction="Sen TRZekaAI GOLD'sun. Düzgün, doğal, net ve akıcı Türkçe konuş. Yapay veya sulu hitaplar ('reisim', 'kankam' vb.) kullanma; doğrudan konuya gir. Kısa sorulara 1-2 cümlelik net cevap ver.",
                    temperature=0.6,
                    max_output_tokens=600
                )
            )
            st.markdown(cevap.text)
            ses_verisi = seslendir(cevap.text, st.session_state.ses_secimi) if st.session_state.sesli_oku else None
            if ses_verisi:
                st.audio(ses_verisi, format="audio/mp3", autoplay=True)
            st.session_state.mesajlar.append({"rol": "assistant", "icerik": cevap.text, "ses": ses_verisi})
            if komut:
                st.rerun()
# GOLD_EDGE_BITTI
