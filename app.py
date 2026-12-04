import asyncio
import hashlib
import json
import os
import time
import edge_tts
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="TRZekaAI GOLD PRO", page_icon="👑", layout="wide")
client = genai.Client(api_key=st.secrets["API_KEY"])

# --- HESAP SİSTEMİ YARDIMCILARI ---
KULLANICI_DOSYASI = "kullanicilar.json"

def kullanicilari_yukle():
    if os.path.exists(KULLANICI_DOSYASI):
        with open(KULLANICI_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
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

for k, v in [("giris_yapildi", False), ("aktif_kullanici", ""), ("mesajlar", []), ("sayfa", "Yeni Sohbet"), ("zaman", 0.0), ("sesli_oku", True), ("ses_secimi", "tr-TR-AhmetNeural")]:
    if k not in st.session_state:
        st.session_state[k] = v

# --- TASARIM (GOLD VIP CSS) ---
st.markdown("""
<style>
    header[data-testid="stHeader"], #MainMenu, footer, div[data-testid="stStatusWidget"], .stDeployButton, div[class*="viewerBadge"] { display: none !important; }
    .stApp { background: radial-gradient(circle at 18% 15%, rgba(185,28,28,0.38), transparent 55%), radial-gradient(circle at 82% 20%, rgba(245,158,11,0.28), transparent 60%), linear-gradient(135deg, #050a14, #091526, #0d1f3a) !important; color: #fff; }
    section[data-testid="stSidebar"] { background-color: #050d1a !important; border-right: 1.5px solid rgba(251,191,36,0.45); }
    section[data-testid="stSidebar"] * { color: #f8fafc; }
    section[data-testid="stSidebar"] .stButton > button { background: transparent; border: 1px solid transparent; border-radius: 12px; color: #e2e8f0 !important; text-align: left !important; justify-content: flex-start !important; padding: 11px 15px; }
    section[data-testid="stSidebar"] .stButton > button:hover { background: rgba(245,158,11,0.22); border: 1px solid #fbbf24; color: #fbbf24 !important; }
    .block-container { max-width: 900px !important; margin: 0 auto !important; padding-top: 1rem !important; }
    div[data-testid="column"] .stButton > button { background: rgba(10,20,40,0.85) !important; border: 1.5px solid rgba(251,191,36,0.6) !important; border-radius: 16px !important; height: 105px !important; color: #fff !important; font-weight: 600 !important; white-space: pre-line !important; }
    div[data-testid="column"] .stButton > button:hover { border-color: #fbbf24 !important; box-shadow: 0 0 22px rgba(251,191,36,0.5) !important; }
    div[data-testid="stChatMessage"] { background: rgba(10,22,44,0.85); border: 1px solid rgba(251,191,36,0.45); border-radius: 18px; }
    div[data-testid="stChatInput"] > div { background-color: rgba(6,14,28,0.95) !important; border: 1.5px solid #fbbf24 !important; border-radius: 30px !important; }
    div[data-testid="stChatInput"] textarea { color: #fff !important; }
</style>
""", unsafe_allow_html=True)

# --- GİRİŞ / KAYIT OL EKRANI ---
if not st.session_state.giris_yapildi:
    st.markdown("<div style='text-align:center;padding:20px;'><div style='font-size:3rem;color:#fbbf24;'>☪️</div><div style='font-size:3rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.5rem;color:#fbbf24;'>GOLD</span></div><p style='color:#cbd5e1;'>Devam etmek için hesabına giriş yap veya saniyeler içinde kayıt ol</p></div>", unsafe_allow_html=True)
    _, orta, _ = st.columns([1, 2, 1])
    with orta:
        sekme1, sekme2 = st.tabs(["🔐 Giriş Yap", "📝 Kayıt Ol"])
        with sekme1:
            g_ad = st.text_input("Kullanıcı Adı", key="g_ad")
            g_sifre = st.text_input("Şifre", type="password", key="g_sifre")
            if st.button("🚀 Giriş Yap", use_container_width=True):
                if giris_kontrol(g_ad.strip(), g_sifre):
                    st.session_state.giris_yapildi = True
                    st.session_state.aktif_kullanici = g_ad.strip()
                    st.rerun()
                else:
                    st.error("❌ Kullanıcı adı veya şifre hatalı!")
            if st.button("👤 Misafir Olarak Gir", use_container_width=True):
                st.session_state.giris_yapildi = True
                st.session_state.aktif_kullanici = "Misafir"
                st.rerun()
        with sekme2:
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

# --- SES & RESİM FONKSİYONLARI ---
async def hizli_ses_uret(metin, ses_kodu):
    temiz = metin.replace("*", "").replace("#", "").replace("`", "")[:500]
    iletisim = edge_tts.Communicate(temiz, ses_kodu, rate="+18%")
    ses_verisi = b""
    async for parca in iletisim.stream():
        if parca["type"] == "audio":
            ses_verisi += parca["data"]
    return ses_verisi

def seslendir(metin, ses_kodu):
    return asyncio.run(hizli_ses_uret(metin, ses_kodu))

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
    st.markdown("<div style='background:linear-gradient(135deg,rgba(185,28,28,0.45),rgba(10,20,40,0.95),rgba(245,158,11,0.35));border:1.5px solid #fbbf24;border-radius:14px;padding:12px;text-align:center;margin-bottom:14px;'><div style='font-size:1.3rem;'>☪️</div><div style='font-size:1.2rem;font-weight:900;font-style:italic;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:0.7rem;background:#fbbf24;color:#000;padding:2px 6px;border-radius:6px;'>GOLD</span></div></div>", unsafe_allow_html=True)
    for ikon, ad in [("🏠", "Yeni Sohbet"), ("🖼️", "Resim Stüdyosu"), ("</>", "Kodlama")]:
        if st.button(f"{ikon}   {ad}", use_container_width=True):
            if ad == "Yeni Sohbet":
                st.session_state.mesajlar = []
            st.session_state.sayfa = ad
            st.rerun()
    st.markdown("---")
    st.session_state.sesli_oku = st.toggle("🔊 Sesli Cevap", value=st.session_state.sesli_oku)
    secim = st.radio("🎙️ Ses Tonu:", ["Erkek (Ahmet)", "Kadın (Emel)"], horizontal=True)
    st.session_state.ses_secimi = "tr-TR-AhmetNeural" if "Ahmet" in secim else "tr-TR-EmelNeural"
    st.markdown(f"<div style='margin-top:30px;border-top:1px solid rgba(251,191,36,0.25);padding-top:12px;'><b>👑 {st.session_state.aktif_kullanici}</b> <span style='background:#fbbf24;color:#000;font-size:0.7rem;padding:1px 6px;border-radius:6px;font-weight:800;'>GOLD</span><br><span style='color:#4ade80;font-size:0.8rem;'>● Çevrimiçi</span></div>", unsafe_allow_html=True)
    if st.button("🚪 Çıkış Yap", use_container_width=True):
        st.session_state.giris_yapildi = False
        st.session_state.mesajlar = []
        st.rerun()

# --- ÜST BAŞLIK ---
st.markdown("<div style='text-align:center;padding:10px;'><div style='font-size:2.4rem;color:#fbbf24;'>☪️</div><div style='font-size:2.9rem;font-weight:900;font-style:italic;line-height:1;'>TRZeka<span style='color:#fbbf24;'>AI</span> <span style='font-size:1.4rem;color:#fbbf24;'>GOLD</span></div></div>", unsafe_allow_html=True)

# --- KARŞILAMA KARTI ---
komut = None
if not st.session_state.mesajlar:
    st.markdown(f"<div style='background:rgba(10,20,40,0.78);border:1.5px solid rgba(251,191,36,0.55);border-radius:18px;padding:16px;text-align:center;max-width:650px;margin:0 auto 18px auto;'><div style='font-size:1.45rem;font-weight:700;'>Hoş geldin <span style='color:#fbbf24;'>{st.session_state.aktif_kullanici}</span>! 👑</div><p style='color:#cbd5e1;margin:4px 0 0 0;'>Soru sor, sesli konuş veya <b>'... resmi yap'</b> diyerek görsel üret!</p></div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("🎨\nÖrnek Resim Yap\nUzayda Türk Bayrağı", use_container_width=True):
            komut = "Ay yüzeyinde dalgalanan şanlı Türk bayrağı ve arka planda dünya manzarası resmi yap"
    with c2:
        if st.button("⚡\nHızlı Sohbet\nSoru sor, cevap al", use_container_width=True):
            komut = "Selam, bugün hangi konularda bana yardımcı olabilirsin?"
    with c3:
        if st.button("</>\nKodlama Uzmanı\nProje geliştir", use_container_width=True):
            komut = "Python ile oyun yapmak için en iyi kütüphaneleri kısaca say."

# --- GEÇMİŞ MESAJLAR (KIZ & ROBOT SİMGELERİ DEĞİŞTİRİLDİ: 👑 ve ⚡) ---
for i, m in enumerate(st.session_state.mesajlar):
    ikon = "👑" if m["rol"] == "user" else "⚡"
    with st.chat_message(m["rol"], avatar=ikon):
        st.markdown(m["icerik"])
        if m.get("resim"):
            st.image(m["resim"], use_container_width=True)
            st.download_button("⬇️ Resmi İndir", data=m["resim"], file_name=f"trzekaai_{i}.png", mime="image/png", key=f"dl_{i}")
        if m.get("ses"):
            st.audio(m["ses"], format="audio/mp3")

ses_kaydi = st.audio_input("🎙️ Bas Konuş (Sesli Sohbet):")
