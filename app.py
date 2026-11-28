import streamlit as st
import urllib.parse
from PIL import Image

SHOPEE_AFFILIATE = "https://s.shopee.com.my/1BOGIYlc2f"

st.set_page_config(page_title="Snap Harga", page_icon="📸")
st.title("📸 Snap Harga")
st.caption("Snap barang kat kedai, banding Shopee vs Lazada vs TikTok Shop!")

# DISCLAIMER - LETAK ATAS TERUS BIAR NAMPAK
with st.expander("⚠️ Baca Disclaimer / Penafian - Tekan Sini", expanded=True):
    st.caption("""
    Snap Harga adalah platform perbandingan harga. Harga di Shopee, Lazada dan TikTok Shop adalah harga semasa dari penjual dan boleh berubah bila-bila masa.
    Harga kedai yang anda masukkan adalah anggaran. Kami tidak menjual produk tersebut secara langsung.
    Sesetengah pautan di laman ini adalah pautan affiliate - jika anda membeli melaluinya, kami mungkin menerima komisen kecil tanpa kos tambahan kepada anda.
    Sila semak harga akhir, kos penghantaran, voucher dan rating penjual sebelum membeli.
    """)

st.markdown(f"""
<div style="background-color:#EE4D2D; padding:15px; border-radius:10px; text-align:center;">
<a href="{SHOPEE_AFFILIATE}" target="_blank" style="color:white; font-size:18px; font-weight:bold; text-decoration:none;">🛒 CHECK HARGA KAT SHOPEE</a>
</div>
""", unsafe_allow_html=True)

st.write("---")
st.subheader("⚖️ Banding Harga - 3 Platform")

# BANDING HARGA - SENTIASA NAMPAK, TAK PAYAH SNAP DULU
nama_cepat = st.text_input("Taip nama barang nak banding cepat", placeholder="Contoh: Milo 1kg", key="cepat")
if nama_cepat:
    kw = urllib.parse.quote(nama_cepat)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.link_button("🟠 Shopee", f"https://shopee.com.my/search?keyword={kw}", use_container_width=True)
    with c2:
        st.link_button("🔵 Lazada", f"https://www.lazada.com.my/catalog/?q={kw}", use_container_width=True)
    with c3:
        st.link_button("⚫ TikTok Shop", f"https://www.tiktok.com/search?q={kw}", use_container_width=True)
else:
    st.info("Taip nama barang kat atas tu, nanti 3 butang Shopee / Lazada / TikTok terus keluar.")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.link_button("🟠 Shopee", SHOPPEE_AFFILIATE, use_container_width=True)
    with col2:
        st.link_button("🔵 Lazada", "https://www.lazada.com.my/", use_container_width=True)
    with col3:
        st.link_button("⚫ TikTok Shop", "https://www.tiktok.com/shop", use_container_width=True)

st.write("---")
st.subheader("📷 Snap Gambar Produk")

tab1, tab2 = st.tabs(["📷 Snap Guna Camera", "🖼️ Upload Gambar Produk"])
uploaded = None
with tab1:
    cam = st.camera_input("Snap gambar produk tu")
    if cam:
        uploaded = cam
with tab2:
    up = st.file_uploader("Upload gambar produk", type=["jpg","jpeg","png","webp"])
    if up:
        uploaded = up

if uploaded:
    img = Image.open(uploaded)
    st.image(img, use_column_width=True)
    st.success("Gambar produk dah dapat! ✅")
    nama = st.text_input("Nama produk dalam gambar ni", placeholder="Contoh: Pampers M 60pcs")
    harga_kedai = st.number_input("Harga kat kedai RM", min_value=0.0, step=0.10)
    if nama:
        kw2 = urllib.parse.quote(nama)
        st.write(f"**Harga Kedai:** RM {harga_kedai:.2f} | **Produk:** {nama}")
        st.link_button(f"🟠 Banding {nama} Kat Shopee", f"https://shopee.com.my/search?keyword={kw2}", use_container_width=True)
        st.link_button(f"🔵 Banding {nama} Kat Lazada", f"https://www.lazada.com.my/catalog/?q={kw2}", use_container_width=True)
        st.link_button(f"⚫ Banding {nama} Kat TikTok Shop", f"https://www.tiktok.com/search?q={kw2}", use_container_width=True)

st.write("---")
st.caption("⚠️ Disclaimer: Harga online boleh berubah. Link affiliate - kami mungkin terima komisen kecil jika anda membeli. Semak harga akhir & penghantaran sebelum beli.")
