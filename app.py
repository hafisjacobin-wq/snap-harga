import streamlit as st
import urllib.parse
import base64
import requests
import os
from PIL import Image
import io

AFF = "https://s.shopee.com.my/1BOGIYlc2f"
KEY = os.getenv("GEMINI_API_KEY", "")

st.set_page_config(
    page_title="Snap Harga",
    page_icon="📸",
    layout="centered"
)
st.title("📸 Snap Harga")
st.markdown("Snap dulu, check sini, baru beli.")

def kenal(img_bytes):
    b64 = base64.b64encode(img_bytes).decode()
    url = "https://generativelanguage.googleapis.com/"
    url += "v1beta/models/gemini-1.5-flash:"
    url += "generateContent?key=" + KEY
    prompt = "Kenal pasti produk ini. "
    prompt += "Jawab NAMA PRODUK sahaja. "
    prompt += "Contoh: Milo 1kg"
    body = {}
    body["contents"] = [{
        "parts": [
            {"text": prompt},
            {"inline_data": {
                "mime_type": "image/jpeg",
                "data": b64
            }}
        ]
    }]
    try:
        r = requests.post(url, json=body, timeout=20)
        j = r.json()
        t = j["candidates"][0]
        t = t["content"]["parts"][0]["text"]
        return t.strip()
    except:
        return None

def banding(nama):
    kw = urllib.parse.quote(nama)
    st.markdown(f"### Ni {nama} kan?")
    link1 = "https://shopee.com.my/search?keyword=" + kw
    link2 = "https://www.lazada.com.my/catalog/?q=" + kw
    link3 = "https://www.tiktok.com/search?q=" + kw
    st.link_button(
        "Check Kat SHOPEE",
        link1,
        use_container_width=True
    )
    st.link_button(
        "Check Kat LAZADA",
        link2,
        use_container_width=True
    )
    st.link_button(
        "Check Kat TIKTOK SHOP",
        link3,
        use_container_width=True
    )

st.markdown("### 1. Snap Barang Tu")
pilih = st.segmented_control(
    "",
    ["Camera", "Gallery"],
    default="Camera",
    label_visibility="collapsed"
)

up = None
if pilih == "Camera":
    cam = st.camera_input(
        "Snap",
        label_visibility="collapsed"
    )
    if cam:
        up = cam
else:
    f = st.file_uploader(
        "Pilih gambar",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed"
    )
    if f:
        up = f

if up:
    b = up.getvalue()
    img = Image.open(io.BytesIO(b))
    img.thumbnail((800, 800))
    st.image(img, use_column_width=True)
    if not KEY:
        nama = st.text_input(
            "Barang apa ni?",
            placeholder="Contoh: Milo 1kg"
        )
    else:
        with st.spinner("AI tengah tengok..."):
            nama = kenal(b)
        if nama:
            st.success(f"AI kata: {nama}")
            nama = st.text_input(
                "Kalau salah, betulkan:",
                value=nama
            )
        else:
            nama = st.text_input(
                "Barang apa ni?",
                placeholder="Contoh: Milo 1kg"
            )
    if nama:
        banding(nama)

st.divider()
st.markdown("### 2. Atau Taip Je")
cepat = st.text_input(
    "",
    placeholder="Taip sini... Pampers M",
    label_visibility="collapsed",
    key="cepat"
)
if cepat:
    banding(cepat)
else:
    st.link_button(
        "Terus Buka SHOPEE",
        AFF,
        use_container_width=True
    )

with st.expander("Disclaimer"):
    st.caption(
        "Snap Harga adalah platform perbandingan harga. "
        "Harga online boleh berubah. "
        "Kami tidak jual produk. "
        "Sesetengah link adalah affiliate."
    )
