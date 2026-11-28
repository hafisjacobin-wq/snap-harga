import streamlit as st
import re
import urllib.parse
import requests
from PIL import Image
import io

st.set_page_config(page_title="SNAP HARGA V2.1", page_icon="📸")
st.title("📸 SNAP HARGA V2.1")
st.write("Tangkap / Upload gambar, dia detect sendiri & tunjuk harga terus.")

# --- 1. AUTO DETECT GUNA CLOUD OCR ---
def detect_text_cloud(image):
    try:
        buf = io.BytesIO()
        image.save(buf, format="JPEG")
        buf.seek(0)
        r = requests.post(
            "https://api.ocr.space/parse/image",
            files={"file": ("img.jpg", buf, "image/jpeg")},
            data={"apikey": "helloworld", "language": "eng", "OCREngine": "2"},
            timeout=30
        )
        data = r.json()
        text = data["ParsedResults"][0]["ParsedText"]
        text = re.sub(r'[^A-Za-z0-9 ]', ' ', text)
        words = [w for w in text.split() if len(w) > 2]
        stop = ["NUTRITION", "FACTS", "INGREDIENTS", "NET", "WEIGHT"]
        words = [w for w in words if w.upper() not in stop]
        return " ".join(words[:4])
    except:
        return ""

# --- 2. CARI HARGA ---
def cari_harga(product):
    try:
        from duckduckgo_search import DDGS
        harga_list = []
        with DDGS() as ddgs:
            for site in ["shopee.com.my", "lazada.com.my"]:
                results = ddgs.text(f"{product} harga {site} RM", max_results=5)
                for r in results:
                    text_all = (r.get('title', '') + " " + r.get('body', ''))
                    found = re.findall(r'RM\s?(\d+\.\d{2}|\d+)', text_all)
                    for f in found:
                        try:
                            price = float(f)
                            if 0.5 < price < 500:
                                harga_list.append((price, site, r.get('title', '')[:60], r.get('href', '')))
                        except:
                            pass
        return sorted(list(set(harga_list)))[:6]
    except:
        return []

# --- 3. PILIH CAMERA ATAU UPLOAD ---
pilihan = st.radio("Nak macam mana?", ["📷 Tangkap Gambar Terus", "📁 Upload Dari Gallery"], horizontal=True)

uploaded = None
if pilihan == "📷 Tangkap Gambar Terus":
    uploaded = st.camera_input("Tangkap Barang")
else:
    uploaded = st.file_uploader("Upload Gambar Barang", type=["jpg", "png", "jpeg"])

# --- 4. PROSES GAMBAR ---
if uploaded:
    image = Image.open(uploaded)
    st.image(image, caption="Gambar kau", use_container_width=True)

    with st.spinner("AI tengah baca gambar..."):
        auto_name = detect_text_cloud(image)

    if auto_name:
        st.success(f"AI detect: **{auto_name}**")
    else:
        st.info("AI tak dapat baca, taip manual je kat bawah.")

    product = st.text_input("Nama Barang (boleh edit kalau AI salah):", value=auto_name if auto_name else "milo kotak")

    if st.button("🔍 CARI HARGA PALING MURAH", type="primary"):
        with st.spinner(f"Tengah cari harga {product}..."):
            results = cari_harga(product)

        if results:
            st.subheader(f"💰 Harga untuk '{product}':")
            for price, site, title, link in results:
                st.markdown(f"**RM{price:.2f}** - {site} - {title}")
                st.markdown(f"[Buka Link]({link})")
                st.divider()
            st.success(f"🏆 PALING MURAH: RM{results[0][0]:.2f} kat {results[0][1]}")
        else:
            st.warning("Tak jumpa harga auto. Try klik manual kat bawah:")

        st.subheader("Buka Manual:")
        q = urllib.parse.quote(product)
        st.link_button("Beli di Shopee 🛒", f"https://shopee.com.my/search?keyword={q}")
        st.link_button("Beli di Lazada 🛍️", f"https://www.lazada.com.my/catalog/?q={q}")
        st.link_button("Beli di TikTok Shop 🎵", f"https://www.tiktok.com/search?q={q}")