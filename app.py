import streamlit as st
import re
from PIL import Image
import pytesseract
import urllib.parse

# --- LINK AFFILIATE KAU ---
AFFILIATE_LINK = "https://s.shopee.com.my/1BOGIYlc2f"

st.set_page_config(page_title="Snap Harga - Scan Resit", page_icon="🧾")
st.title("🧾 Snap Harga")
st.caption("Snap resit, terus tahu total. Nak beli lagi murah? Beli kat Shopee 👇")

# Banner Affiliate - Paling Penting Untuk Komisen
st.markdown(f"""
<div style="background-color:#EE4D2D; padding:15px; border-radius:10px; text-align:center;">
<a href="{AFFILIATE_LINK}" target="_blank" style="color:white; font-size:18px; font-weight:bold; text-decoration:none;">🛒 BELI KAT SHOPEE - HARGA LAGI MURAH & FREE SHIPPING</a>
<p style="color:white; margin:5px 0 0 0; font-size:13px;">Tekan sini sebelum beli, support Snap Harga ❤️</p>
</div>
""", unsafe_allow_html=True)

st.write("---")

uploaded = st.file_uploader("Upload gambar resit", type=["jpg","jpeg","png","heic","webp"])

if uploaded:
    img = Image.open(uploaded)
    st.image(img, use_column_width=True)

    with st.spinner("Tengah scan..."):
        try:
            text = pytesseract.image_to_string(img, lang="eng+msa")
        except:
            text = pytesseract.image_to_string(img)

    st.subheader("📋 Result Scan")
    st.text_area("Text dari resit", text, height=150)

    # Cari harga - pattern RM 12.90 / 12.90
    prices = re.findall(r"(?:RM\s*)?(\d+\.\d{2})", text)
    prices_float = [float(p) for p in prices]

    # Cari nama barang - line yang ada harga
    lines = text.split("\n")
    items = []
    for line in lines:
        m = re.search(r"(.+?)\s+(?:RM\s*)?(\d+\.\d{2})", line)
        if m:
            name = m.group(1).strip()
            price = m.group(2).strip()
            if len(name) > 2 and "TOTAL" not in name.upper() and "CASH" not in name.upper():
                items.append((name, price))

    if items:
        st.subheader("🛒 Barang Dikesan")
        for name, price in items:
            col1, col2, col3 = st.columns([3, 1, 2])
            with col1:
                st.write(f"**{name}**")
            with col2:
                st.write(f"RM {price}")
            with col3:
                # Butang cari barang tu kat Shopee - guna link affiliate kau
                # Bila tekan, Shopee akan ingat dia datang dari link kau 7 hari
                search_url = f"https://shopee.com.my/search?keyword={urllib.parse.quote(name)}"
                st.markdown(f'<a href="{AFFILIATE_LINK}" target="_blank" style="background:#EE4D2D;color:white;padding:5px 10px;border-radius:5px;text-decoration:none;font-size:13px;">Beli Kat Shopee 🛒</a>', unsafe_allow_html=True)

        if prices_float:
            st.success(f"💰 Anggaran Total: RM {max(prices_float):.2f} (ambil harga paling besar - selalunya TOTAL)")
    else:
        st.warning("Tak dapat kesan barang. Cuba gambar lebih terang.")

    st.write("---")
    st.markdown(f"""
    ### Nak Jimat Lagi?
    Tekan butang bawah ni, lepas tu cari je apa-apa barang kau nak beli kat Shopee. Semua pembelian kau lepas tekan link ni, akan support app ni.
    """)
    st.link_button("🛒 Pergi Ke Shopee Sekarang - Claim Voucher", AFFILIATE_LINK, use_container_width=True)
    st.caption("Link Affiliate Snap Harga - Hafis Jacobin")
else:
    st.info("👆 Upload gambar resit dulu untuk scan.")
    st.markdown(f"Atau terus shopping kat sini 👉 [Buka Shopee]({AFFILIATE_LINK})")
