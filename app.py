import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

st.set_page_config(page_title="Snap Harga", page_icon="📸", layout="centered")

st.title("📸 Snap Harga")
st.caption("Snap gambar harga kedai, AI baca & bandingkan terus.")

# --- Setup Gemini ---
api_key = os.getenv("GEMINI_API_KEY", "")
ai_on = False
model = None

if api_key:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")
        ai_on = True
    except Exception as e:
        ai_on = False

if ai_on:
    st.success("✅ AI ON - Snap je, AI baca automatik")
else:
    st.warning("⚠️ AI OFF - Masukkan GEMINI_API_KEY kat Render > Environment")

# --- Snap / Upload ---
st.subheader("1. Snap Gambar")
img_file = st.camera_input("Ambil gambar harga")
if img_file is None:
    img_file = st.file_uploader("Atau upload gambar", type=["jpg", "jpeg", "png"])

if img_file is not None:
    img = Image.open(img_file)
    st.image(img, use_container_width=True)
    st.subheader("2. Keputusan")

    if ai_on:
        with st.spinner("AI tengah baca gambar..."):
            try:
                prompt = (
                    "Baca semua harga dalam gambar ini. "
                    "Senaraikan nama barang dan harga RM. "
                    "Jika ada harga murah / mahal, komen sikit. "
                    "Jawab dalam Bahasa Melayu, ringkas dan jelas."
                )
                res = model.generate_content([prompt, img])
                st.markdown("### 🤖 AI kata:")
                st.write(res.text)
            except Exception as e:
                st.error(f"AI error: {e}")
                st.info("Cuba snap sekali lagi. Kalau masih error, check API Key kat Render.")
    else:
        st.info("AI belum ON. Isi dulu harga secara manual kat bawah.")
        nama = st.text_input("Nama barang")
        harga = st.number_input("Harga RM", min_value=0.0, step=0.1)
        if st.button("Simpan"):
            st.success(f"Simpan: {nama} - RM {harga:.2f}")
else:
    st.info("👆 Snap gambar dulu kat atas.")
