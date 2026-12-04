import asyncio
import hashlib
import json
import os
import time
import edge_tts
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI GOLD ULTRA", page_icon="👑", layout="wide")
client = genai.Client(api_key=st.secrets["API_KEY"])

# --- HESAP YÖNETİMİ ---
KULLANICI_DOSYASI = "kullanicilar.json"

def kullanicilari_yukle():
    if os.path.exists(KULLANICI_DOSYASI):
        try:
            with open(KULLANICI_DOSYASI, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def kullanici_kaydet(k_adi, sifre):
    veri = kullanicilari_yukle()
    if k_adi in veri:
        return False
    veri[k_adi] = hashlib.sha256(sifre.encode()).hexdigest()
    with open(KULLANICI_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(veri, f)
    return True

def giris_kontrol(k_adi, sifre):
    veri = kullanicilari_yukle()
    return k_adi in veri and veri[k_adi] == hashlib.sha256(sifre.encode()).hexdigest()

for k, v in [
    ("giris_yapildi", False),
    ("aktif_kullanici", ""),
    ("mesajlar", []),
    ("sayfa", "Yeni Sohbet"),
    ("zaman", 0.0),
    ("sesli_oku", True),
    ("ses_secimi", "tr-TR-AhmetNeural"),
    ("uzmanlik", "Genel & Her Şeyi Çözen Uzman"),
]:
    if k not in st.session_state:
        st.session_state[k] = v

# --- VIP GOLD TASARIM (MESAJ KUTUSU HER ZAMAN GÖRÜNÜR) ---
st.markdown("""
<style>
    #MainMenu, .stDeployButton, div[class*="viewerBadge"] { display: none !important; }
    header[data-testid="stHeader"] { background: transparent !important; }
    .stApp {
        background: radial-gradient(circle at 15% 15%, rgba(185,28,28,0.38), transparent 52%),
                    radial-gradient(circle at 85% 18%, rgba(245,158,11,0.28), transparent 58%),
                    linear-gradient(135deg, #050a14, #091526, #0d1f3a) !important;
        color: #ffffff;
    }
    section[data-testid="stSidebar"] {
        background-color: #050d1a !important;
        border-right: 1.5px solid rgba(251,191,36,0.45);
    }
    section[data-testid="stSidebar"] * { color: #f8fafc; }
    section[data-testid="stSidebar"] .stButton > button {
        background: transparent;
        border: 1px solid transparent;
        border-radius: 12px;
        color: #e2e8f0 !important;
        text-align: left !important;
        justify-content: flex-start !important;
        padding: 10px 14px;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(245,158,11,0.22);
        border: 1px solid #fbbf24;
        color: #fbbf24 !important;
    }
    .block-container {
        max-width: 920px !important;
        margin: 0 auto !important;
        padding-top: 1rem !important;
        padding-bottom: 6rem !important;
    }
    div[data-testid="column"] .stButton > button {
        background: rgba(10,20,40,0.88) !important;
        border: 1.5px solid rgba(251,191,36,0.65) !important;
        border-radius: 16px !important;
        min-height: 100px !important;
        color: #ffffff !important;
        font-weight: 600 !important;
        white-space: pre-line !important;
    }
    div[data-testid="column"] .stButton > button:hover {
        border-color: #fbbf24 !important;
        box-shadow: 0 0 22px rgba(251,191,36,0.5) !important;
        transform: translateY(-2px) !important;
    }
    div[data-testid="stChatMessage"] {
        background: rgba(10,22,44,0.88);
        border: 1px solid rgba(251,191,36,0.45);
        border-radius: 18px;
        padding: 12px 16px;
    }
    /* Mesaj Yazma Kutusu Her Zaman Altta ve Görünür */
    div[data-testid="stBottom"] {
        background: linear-gradient(180deg, transparent, #050a14 35%) !important;
        padding-bottom: 12px !important;
    }
    div[data-testid="stChatInput"] > div {
        background-color: #071224 !important;
        border: 2px solid #fbbf24 !important;
        border-radius: 28px !important;
        box-shadow: 0 0 22px rgba(251,191,36,0.4) !important;
    }
    div[data-testid="stChatInput"] textarea {
        color: #ffffff !important;
        font-size: 1rem !important;
    }
</style>
""", unsafe_allow_html=True)

# --- GİRİŞ / KAYIT EKRANI ---
if not st.session_state.giris_yapildi:
    st.markdown("<div style='text-align:center;padding:24px;'><div style='font-size:3.2rem;color:#fbbf24;'>☪️</div><div style='font-size:3rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.5rem;color:#fbbf24;'>GOLD</span></div><p style='color:#cbd5e1;'>Hesabına giriş yap veya saniyeler içinde yeni hesap oluştur</p></div>", unsafe_allow_html=True)
    _, orta, _ = st.columns([1, 2, 1])
    with orta:
        s1, s2 = st.tabs(["🔐 Giriş Yap", "📝 Kayıt Ol"])
        with s1:
            g_ad = st.text_input("Kullanıcı Adı", key="g_ad")
            g_sifre = st.text_input("Şifre", type="password", key="g_sifre")
            if st.button("🚀 Giriş Yap", use_container_width=True):
                if giris_kontrol(g_ad.strip(), g_sifre):
                    st.session_state.giris_yapildi = True
                    st.session_state.aktif_kullanici = g_ad.strip()
                    st.rerun()
                else:
                    st.error("❌ Kullanıcı adı veya şifre hatalı!")
            if st.button("👤 Misafir Olarak Devam Et", use_container_width=True):
                st.session_state.giris_yapildi = True
                st.session_state.aktif_kullanici = "Burak"
                st.rerun()
        with s2:
            k_ad = st.text_input("Yeni Kullanıcı Adı", key="k_ad")
            k_sifre = st.text_input("Yeni Şifre (en az 4 karakter)", type="password", key="k_sifre")
            if st.button("✨ Hesap Oluştur", use_container_width=True):
                if len(k_ad.strip()) < 3 or len(k_sifre) < 4:
                    st.warning("⚠️ Kullanıcı adı en az 3, şifre en az 4 karakter olmalı.")
                elif kullanici_kaydet(k_ad.strip(), k_sifre):
                    st.success("✅ Hesabın oluşturuldu! Şimdi 'Giriş Yap' sekmesinden girebilirsin.")
                else:
                    st.error("❌ Bu kullanıcı adı zaten alınmış!")
    st.stop()

# --- YARDIMCI MOTORLAR ---
async def hizli_ses_uret(metin, ses_kodu):
    temiz = metin.replace("*", "").replace("#", "").replace("`", "")[:600]
    iletisim = edge_tts.Communicate(temiz, ses_kodu, rate="+18%")
    ses_verisi = b""
    async for parca in iletisim.stream():
        if parca["type"] == "audio":
            ses_verisi += parca["data"]
    return ses_verisi

def seslendir(metin, ses_kodu):
    try:
        return asyncio.run(hizli_ses_uret(metin, ses_kodu))
    except Exception:
        return None

def resim_olustur(istek):
    yanit = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=istek,
        config=types.GenerateContentConfig(response_modalities=["IMAGE"])
    )
    for parca in yanit.candidates[0].content.parts:
        if parca.inline_data:
            return parca.inline_data.data
    return None

# --- SOL YAN MENÜ ---
with st.sidebar:
    st.markdown("<div style='background:linear-gradient(135deg,rgba(185,28,28,0.45),rgba(10,20,40,0.95),rgba(245,158,11,0.35));border:1.5px solid #fbbf24;border-radius:14px;padding:12px;text-align:center;margin-bottom:14px;'><div style='font-size:1.4rem;'>☪️</div><div style='font-size:1.25rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:0.7rem;background:#fbbf24;color:#000;padding:2px 6px;border-radius:6px;font-weight:900;'>GOLD</span></div></div>", unsafe_allow_html=True)

    for ikon, ad in [("🏠", "Yeni Sohbet"), ("🖼️", "Resim Stüdyosu"), ("</>", "Kodlama"), ("📜", "Sohbet Geçmişi")]:
        if st.button(f"{ikon}   {ad}", use_container_width=True):
            if ad == "Yeni Sohbet":
                st.session_state.mesajlar = []
                st.session_state.uzmanlik = "Genel & Her Şeyi Çözen Uzman"
            elif ad == "Kodlama":
                st.session_state.uzmanlik = "Kıdemli Yazılım & Oyun Geliştirme Uzmanı"
            st.session_state.sayfa = ad
            st.rerun()

    st.markdown("---")
    st.session_state.sesli_oku = st.toggle("🔊 Sesli Cevap", value=st.session_state.sesli_oku)
    secim = st.radio("🎙️ Ses Tonu:", ["Erkek (Ahmet)", "Kadın (Emel)"], horizontal=True)
    st.session_state.ses_secimi = "tr-TR-AhmetNeural" if "Ahmet" in secim else "tr-TR-EmelNeural"

    st.markdown(f"<div style='margin-top:24px;border-top:1px solid rgba(251,191,36,0.25);padding-top:12px;'><b>👑 {st.session_state.aktif_kullanici}</b> <span style='background:#fbbf24;color:#000;font-size:0.7rem;padding:1px 6px;border-radius:6px;font-weight:800;'>GOLD</span><br><span style='color:#4ade80;font-size:0.8rem;'>● Çevrimiçi</span></div>", unsafe_allow_html=True)
    if st.button("🚪 Çıkış Yap", use_container_width=True):
        st.session_state.giris_yapildi = False
        st.session_state.mesajlar = []
        st.rerun()

# --- ÜST BAŞLIK ---
st.markdown("<div style='text-align:center;padding:8px 0 14px 0;'><div style='font-size:2.4rem;color:#fbbf24;'>☪️</div><div style='font-size:2.9rem;font-weight:900;font-style:italic;line-height:1;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.4rem;color:#fbbf24;'>GOLD</span></div></div>", unsafe_allow_html=True)

# --- ÖZEL RESİM STÜDYOSU SAYFASI ---
if st.session_state.sayfa == "Resim Stüdyosu":
    st.markdown("### 🎨 TRZekaAI GOLD Resim Stüdyosu")
    tarif = st.text_area("Nasıl bir resim çizmemi istersin?", placeholder="Örn: İstanbul Boğazı üzerinde gün batımında uçan fütüristik Türk jetleri, sinematik 4K")
    if st.button("✨ Resmi Oluştur", use_container_width=True):
        if tarif.strip():
            with st.spinner("🎨 Yapay zeka resmini çiziyor..."):
                try:
                    img_data = resim_olustur(tarif)
                    if img_data:
