import asyncio
import hashlib
import json
import os
import time
import edge_tts
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI GOLD", page_icon="👑", layout="wide")
client = genai.Client(api_key=st.secrets["API_KEY"])

DOSYA = "kullanicilar.json"

def yukle():
    if not os.path.exists(DOSYA):
        return {}
    with open(DOSYA, "r", encoding="utf-8") as f:
        return json.load(f)

def kaydet(ad, sifre):
    veri = yukle()
    if ad in veri:
        return False
    veri[ad] = hashlib.sha256(sifre.encode()).hexdigest()
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(veri, f)
    return True

def dogrula(ad, sifre):
    veri = yukle()
    return ad in veri and veri[ad] == hashlib.sha256(sifre.encode()).hexdigest()

for k, v in [("giris", False), ("user", "Burak"), ("mesajlar", []), ("sayfa", "Sohbet"), ("zaman", 0.0), ("sesli", True), ("ses", "tr-TR-AhmetNeural")]:
    if k not in st.session_state:
        st.session_state[k] = v

st.markdown("""
<style>
    #MainMenu, .stDeployButton, div[class*="viewerBadge"] { display: none !important; }
    header[data-testid="stHeader"] { background: transparent !important; }
    .stApp { background: radial-gradient(circle at 15% 15%, rgba(185,28,28,0.38), transparent 52%), radial-gradient(circle at 85% 18%, rgba(245,158,11,0.28), transparent 58%), linear-gradient(135deg, #050a14, #091526, #0d1f3a) !important; color: #fff; }
    section[data-testid="stSidebar"] { background-color: #050d1a !important; border-right: 1.5px solid rgba(251,191,36,0.45); }
    section[data-testid="stSidebar"] * { color: #f8fafc; }
    .block-container { max-width: 900px !important; margin: 0 auto !important; padding-bottom: 6rem !important; }
    div[data-testid="column"] .stButton > button { background: rgba(10,20,40,0.88) !important; border: 1.5px solid rgba(251,191,36,0.65) !important; border-radius: 16px !important; min-height: 95px !important; color: #fff !important; font-weight: 600 !important; white-space: pre-line !important; }
    div[data-testid="stChatMessage"] { background: rgba(10,22,44,0.88); border: 1px solid rgba(251,191,36,0.45); border-radius: 18px; }
    div[data-testid="stBottom"] { background: linear-gradient(180deg, transparent, #050a14 35%) !important; padding-bottom: 12px !important; }
    div[data-testid="stChatInput"] > div { background-color: #071224 !important; border: 2px solid #fbbf24 !important; border-radius: 28px !important; }
    div[data-testid="stChatInput"] textarea { color: #fff !important; }
</style>
""", unsafe_allow_html=True)

if not st.session_state.giris:
    st.markdown("<div style='text-align:center;padding:20px;'><div style='font-size:3rem;color:#fbbf24;'>☪️</div><div style='font-size:3rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.5rem;color:#fbbf24;'>GOLD</span></div></div>", unsafe_allow_html=True)
    _, orta, _ = st.columns([1, 2, 1])
    with orta:
        t1, t2 = st.tabs(["🔐 Giriş Yap", "📝 Kayıt Ol"])
        with t1:
            gad = st.text_input("Kullanıcı Adı", key="gad")
            gsif = st.text_input("Şifre", type="password", key="gsif")
            if st.button("🚀 Giriş Yap", use_container_width=True):
                if dogrula(gad.strip(), gsif):
                    st.session_state.giris = True
                    st.session_state.user = gad.strip()
                    st.rerun()
                st.error("❌ Hatalı kullanıcı adı veya şifre!")
            if st.button("👤 Misafir Girişi", use_container_width=True):
                st.session_state.giris = True
                st.session_state.user = "Burak"
                st.rerun()
        with t2:
            kad = st.text_input("Yeni Kullanıcı Adı", key="kad")
            ksif = st.text_input("Yeni Şifre", type="password", key="ksif")
            if st.button("✨ Kayıt Ol", use_container_width=True):
                if len(kad.strip()) >= 3 and len(ksif) >= 4 and kaydet(kad.strip(), ksif):
                    st.success("✅ Kayıt tamam! Şimdi Giriş Yap sekmesinden gir.")
                else:
                    st.warning("⚠️ Ad en az 3, şifre en az 4 karakter olmalı veya ad alınmış.")
    st.stop()

async def ses_yap(metin, kod):
    temiz = metin.replace("*", "").replace("#", "").replace("`", "")[:600]
    iletisim = edge_tts.Communicate(temiz, kod, rate="+18%")
    veri = b""
    async for p in iletisim.stream():
        if p["type"] == "audio":
            veri += p["data"]
    return veri

def seslendir(metin, kod):
    try:
        return asyncio.run(ses_yap(metin, kod))
    except Exception:
        return None

def resim_yap(istek):
    yanit = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=istek,
        config=types.GenerateContentConfig(response_modalities=["IMAGE"])
    )
    for p in yanit.candidates[0].content.parts:
        if p.inline_data:
            return p.inline_data.data
    return None

with st.sidebar:
    st.markdown("<div style='border:1.5px solid #fbbf24;border-radius:14px;padding:12px;text-align:center;margin-bottom:14px;'><div style='font-size:1.3rem;'>☪️</div><b>TRZeka<span style='color:#fbbf24;'>AI</span> GOLD</b></div>", unsafe_allow_html=True)
    if st.button("🏠 Yeni Sohbet", use_container_width=True):
        st.session_state.mesajlar = []
        st.session_state.sayfa = "Sohbet"
        st.rerun()
    if st.button("🖼️ Resim Stüdyosu", use_container_width=True):
        st.session_state.sayfa = "Resim"
        st.rerun()
    st.markdown("---")
    st.session_state.sesli = st.toggle("🔊 Sesli Cevap", value=st.session_state.sesli)
    ton = st.radio("🎙️ Ses:", ["Erkek (Ahmet)", "Kadın (Emel)"], horizontal=True)
    st.session_state.ses = "tr-TR-AhmetNeural" if "Ahmet" in ton else "tr-TR-EmelNeural"
    st.markdown(f"<div style='margin-top:24px;'><b>👑 {st.session_state.user}</b> • <span style='color:#4ade80;'>Çevrimiçi</span></div>", unsafe_allow_html=True)
    if st.button("🚪 Çıkış Yap", use_container_width=True):
        st.session_state.giris = False
        st.session_state.mesajlar = []
        st.rerun()

st.markdown("<div style='text-align:center;padding:8px;'><div style='font-size:2.3rem;color:#fbbf24;'>☪️</div><div style='font-size:2.8rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.4rem;color:#fbbf24;'>GOLD</span></div></div>", unsafe_allow_html=True)

if st.session_state.sayfa == "Resim":
    st.markdown("### 🎨 Resim Stüdyosu")
    tarif = st.text_input("Çizilecek resmi tarif et:")
    if st.button("✨ Resmi Oluştur", use_container_width=True) and tarif.strip():
        with st.spinner("🎨 Çiziliyor..."):
            img = resim_yap(tarif)
            if img:
                st.image(img, use_container_width=True)
                st.download_button("⬇️ İndir", data=img, file_name="trzekaai.png", mime="image/png")
    if st.button("🏠 Sohbete Dön"):
        st.session_state.sayfa = "Sohbet"
        st.rerun()
    st.stop()

komut = None
if not st.session_state.mesajlar:
    st.markdown(f"<div style='background:rgba(10,20,40,0.82);border:1.5px solid #fbbf24;border-radius:16px;padding:16px;text-align:center;margin-bottom:16px;'><b>Hoş geldin {st.session_state.user}! 👑</b><br>Alttan yaz, sesli konuş veya <b>'... resmi yap'</b> de.</div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("🎨\nÖrnek Resim Yap\nUzayda Türk Bayrağı", use_container_width=True):
            komut = "Ay yüzeyinde dalgalanan şanlı Türk bayrağı resmi yap"
    with c2:
        if st.button("⚡\nHızlı Sohbet\nSoru sor, cevap al", use_container_width=True):
            komut = "Selam, bugün bana nasıl yardımcı olabilirsin?"
    with c3:
        if st.button("</>\nKodlama\nKod yaz, geliştir", use_container_width=True):
            komut = "Python ile oyun yapmak için en iyi kütüphaneleri kısaca say."

for i, m in enumerate(st.session_state.mesajlar):
    with st.chat_message(m["rol"], avatar=("👑" if m["rol"] == "user" else "⚡")):
        st.markdown(m["icerik"])
        if m.get("resim"):
            st.image(m["resim"], use_container_width=True)
            st.download_button("⬇️ İndir", data=m["resim"], file_name=f"resim_{i}.png", mime="image/png", key=f"d_{i}")
        if m.get("ses"):
            st.audio(m["ses"], format="audio/mp3")

ses_kaydi = st.audio_input("🎙️ Bas Konuş:")
yazi = st.chat_input("Mesajını yaz...")
girdi = komut or ses_kaydi or yazi

if girdi:
    if time.time() - st.session_state.zaman < 1.5:
        st.stop()
    st.session_state.zaman = time.time()

    gosterim = "🎙️ *(Sesli Mesaj)*" if ses_kaydi else girdi
    st.session_state.mesajlar.append({"rol": "user", "icerik": gosterim})
    with st.chat_message("user", avatar="👑"):
        st.markdown(gosterim)

    resim_mi = isinstance(girdi, str) and any(k in girdi.lower() for k in ["resim yap", "resmi yap", "görsel yap", "görsel oluştur", "resim çiz"])

    with st.chat_message("assistant", avatar="⚡"):
        if resim_mi:
            with st.spinner("🎨 Çiziliyor..."):
                img = resim_yap(girdi)
                if img:
                    st.markdown("İstediğin görseli hazırladım!")
                    st.image(img, use_container_width=True)
                    st.download_button("⬇️ İndir", data=img, file_name="trzekaai.png", mime="image/png")
                    st.session_state.mesajlar.append({"rol": "assistant", "icerik": "İstediğin görseli hazırladım!", "resim": img})
                else:
                    st.error("Görsel üretilemedi, tekrar dene.")
        if not resim_mi:
            icerik = types.Part.from_bytes(data=ses_kaydi.getvalue(), mime_type="audio/wav") if ses_kaydi else girdi
            with st.spinner("⚡ Düşünüyor..."):
                cevap = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                model="gemini-3.5-flash-lite",
                contents=icerik,
                config=types.GenerateContentConfig(
                    system_instruction="Sen TRZekaAI GOLD'sun. Net, doğal ve akıcı Türkçe konuş. Kısa sorulara 1-2 cümlelik net cevap ver.",
                    temperature=0.6
                )
            )
            st.markdown(cevap.text)
            ses_verisi = seslendir(cevap.text, st.session_state.ses) if st.session_state.sesli else None
            if ses_verisi:
                st.audio(ses_verisi, format="audio/mp3", autoplay=True)
            st.session_state.mesajlar.append({"rol": "assistant", "icerik": cevap.text, "ses": ses_verisi})
