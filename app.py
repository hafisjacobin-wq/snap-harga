import streamlit as st
import urllib.parse, base64, requests, os
from PIL import Image
import io

AFF_LINK = "https://s.shopee.com.my/1BOGIYlc2f"
GEMINI_KEY = os.getenv("GEMINI_API_KEY", "")

st.set_page_config(page_title="Snap Harga", page_icon="📸", layout="centered")
st.title("📸 Snap Harga")
st.markdown("<p style='text-align:center; color:grey;'>Snap dulu, check sini, baru beli.</p>", unsafe_allow_html=True)

def kenal_barang(image_bytes):
    b64 = base64.b64encode(image_bytes).decode()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_KEY}"
    payload = {"contents": [{"parts": [{"text": "Kenal pasti produk dalam gambar. Jawab NAMA PRODUK sahaja, contoh: Milo 1kg."}, {"inline_data": {"mime_type": "image/jpeg", "data": b64}}]}]}
    try:
        r = requests.post(url, json=payload, timeout=20)
        return r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
    except:
        return None

def tunjuk_banding(nama):
    kw = urllib.parse.quote(nama)
    st.markdown(f"### Ni {nama} kan?")
    st.link_button("Check Kat SHOPEE", f"https://shopee.com.my/search?keyword={kw}", use_container_width=True)
    st.link_button("Check Kat LAZADA", f"https://www.lazada.com.my/catalog/?q={kw}", use_container_width=True)
    st.link_button("Check Kat TIKTOK SHOP", f"https://www.tiktok.com/search?q={kw}", use_container_width=True)

st.markdown("### 1. Snap Barang Tu")
pilihan = st.segmented_control("", ["Camera", "Gallery"], default="Camera", label_visibility="collapsed")
uploaded = None
if pilihan == "Camera":
    cam = st.camera_input("Snap", label_visibility="collapsed")
    if cam:
        uploaded = cam
else:
    up = st.file_uploader("Pilih gambar", type=["jpg","jpeg","png","webp"], label_visibility="collapsed")
    if up:
        uploaded = up

if uploaded:
    img_bytes = uploaded.getvalue()
    img = Image.open(io.BytesIO(img_bytes))
    img.thumbnail((800, 800))
    st.image(img, use_column_width=True)
    if not GEMINI_KEY:
        nama_ai = st.text_input("Barang apa ni?", placeholder="Contoh: Milo 1kg")
    else:
        with st.spinner("AI tengah tengok..."):
            nama_ai = kenal_barang(img_bytes)
        if nama_ai:
            st.success(f"AI kata: {nama_ai}")
            nama_ai = st.text_input("Kalau salah, betulkan sini:", value=nama_ai)
        else:
            nama_ai = st.text_input("Barang apa ni?", placeholder="Contoh: Milo 1kg")
    if nama_ai:
        tunjuk_banding(nama_ai)

st.divider()
st.markdown("### 2. Atau Taip Je Nama Barang")
nama_cepat = st.text_input("", placeholder="Taip sini... contoh: Pampers M", label_visibility="collapsed", key="cepat")
if nama_cepat:
    tunjuk_banding(nama_cepat)
else:
    st.link_button("Terus Buka SHOPEE", AFF_LINK, use_container_width=True)

with st.expander("Disclaimer"):
    st.caption("Snap Harga adalah platform perbandingan harga. Harga online boleh berubah. Kami tidak jual produk. Sesetengah link adalah affiliate, kami mungkin terima komisen kecil. Semak harga akhir sebelum beli.")
