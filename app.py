import streamlit as st
import urllib.parse
from PIL import Image

AFFILIATE_LINK = "https://s.shopee.com.my/1BOGIYlc2f"

st.set_page_config(page_title="Snap Harga - Snap Barang", page_icon="📸")
st.title("📸 Snap Harga")
st.caption("Nampak barang kat kedai mahal? Snap je, banding dengan Shopee!")

st.markdown(f"""
<div style="background-color:#EE4D2D; padding:15px; border-radius:10px; text-align:center;">
<a href="{AFFILIATE_LINK}" target="_blank" style="color:white; font-size:18px; font-weight:bold; text-decoration:none;">🛒 BELI KAT SHOPEE - LAGI MURAH</a>
</div>
""", unsafe_allow_html=True)

st.write("---")

tab1, tab2 = st.tabs(["📷 Snap Guna Camera", "🖼️ Upload Gambar Barang"])

uploaded = None
with tab1:
    cam = st.camera_input("Snap barang kat kedai tu")
    if cam:
        uploaded = cam
with tab2:
    up = st.file_uploader("Atau upload gambar barang", type=["jpg","jpeg","png","webp"])
    if up:
        uploaded = up

if uploaded:
    img = Image.open(uploaded)
    st.image(img, use_column_width=True)
    st.success("Gambar barang dah dapat! ✅")

    st.subheader("🏷️ Barang Apa Ni?")
    nama_barang = st.text_input("Taip nama barang", placeholder="Contoh: Milo 1kg, Beras 10kg, Pampers M")
    harga_kedai = st.number_input("Harga kat kedai tu berapa? RM", min_value=0.0, step=0.10)

    if nama_barang:
        # Link cari barang tu kat Shopee
        keyword = urllib.parse.quote(nama_barang)
        shopee_search = f"https://shopee.com.my/search?keyword={keyword}"

        st.write("---")
        st.subheader("⚖️ Banding Harga")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("🏪 Harga Kedai", f"RM {harga_kedai:.2f}")
        with col2:
            st.metric("🛒 Harga Shopee", "Check Sini 👇")

        st.info(f"Kau nak beli **{nama_barang}** ni kat kedai harga RM {harga_kedai:.2f}. Kat Shopee selalunya lagi murah + ada voucher + free shipping.")

        st.link_button(f"🔍 Check Harga {nama_barang} Kat Shopee", shopee_search, use_container_width=True)
        st.markdown(f"[Atau tekan sini untuk masuk Shopee guna link komisen kau]({AFFILIATE_LINK})")
        st.caption("Kalau orang beli lepas tekan link ni, kau dapat komisen 💰")

else:
    st.info("👆 Snap gambar barang dulu. Contoh snap Milo, snap Pampers, snap apa-apa barang kat kedai.")

    st.write("### Contoh barang orang selalu banding:")
    st.write("- 🍼 Susu anak - Selalu Shopee lagi murah RM 10-20")
    st.write("- 🧻 Tisu / Pampers - Shopee ada bundle murah")
    st.write("- 🍫 Milo / Nescafe - Shopee ada voucher")
