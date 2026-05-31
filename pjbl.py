import streamlit as st

# Mengonfigurasi judul halaman dan ikon tab browser
st.set_page_config(
    page_title="Matematika Geometri",
    page_icon="📐"
)

# --- BAGIAN SIDEBAR (KIRI) ---
with st.sidebar:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        # Menggunakan logo.png hasil buatanmu sendiri
        st.image("STR.png") 
        
    st.title("Bangun Datar")
    
    # Menambahkan Segitiga dan Jajar Genjang ke dalam menu pilihan
    pilihan = st.selectbox(
        "Pilihan Bangun Datar",
        ["Persegi", "Persegi Panjang", "Lingkaran", "Segitiga", "Jajar Genjang"]
    )
    
    st.caption("Dibuat dengan Dani Sulestyo") # GANTI DENGAN NAMAMU

# --- BAGIAN HALAMAN UTAMA (KANAN) ---
match pilihan:
    case "Persegi":
        st.title("Persegi")
        st.markdown("Menghitung luas dan keliling `persegi`")
        sisi = st.number_input("Masukkan Sisi", min_value=0.0)
        
        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi
            st.snow()
            st.success(f"Luas persegi adalah {luas:.2f} dan kelilingnya adalah {keliling:.2f}")
            
    case "Persegi Panjang":
        st.title("Persegi Panjang")
        st.markdown("Menghitung luas dan keliling `persegi panjang`")
        panjang = st.number_input("Masukkan Panjang", min_value=0.0)
        lebar = st.number_input("Masukkan Lebar", min_value=0.0)
        
        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)
            st.balloons()
            st.success(f"Luas persegi panjang adalah {luas:.2f} dan kelilingnya adalah {keliling:.2f}")
            
    case "Lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung luas dan keliling `lingkaran`")
        jari_jari = st.number_input("Masukkan Jari-Jari", min_value=0.0)
        
        if st.button("Hitung", type="primary"):
            luas = 3.14 * jari_jari * jari_jari
            keliling = 2 * 3.14 * jari_jari
            st.balloons()
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Luas", value=f"{luas:.2f}", border=True)
            with col2:
                st.metric(label="Keliling", value=f"{keliling:.2f}", border=True)

    # --- TAMBAHAN 1: SEGITIGA ---
    case "Segitiga":
        st.title("Segitiga Sama Sisi")
        st.markdown("Menghitung luas dan keliling `segitiga sama sisi`")
        alas = st.number_input("Masukkan Alas / Sisi", min_value=0.0)
        tinggi = st.number_input("Masukkan Tinggi", min_value=0.0)
        
        if st.button("Hitung", type="primary"):
            luas = 0.5 * alas * tinggi
            keliling = 3 * alas # Rumus khusus segitiga sama sisi agar inputnya simpel
            st.snow()
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Luas", value=f"{luas:.2f}", border=True)
            with col2:
                st.metric(label="Keliling", value=f"{keliling:.2f}", border=True)

    # --- TAMBAHAN 2: JAJAR GENJANG ---
    case "Jajar Genjang":
        st.title("Jajar Genjang")
        st.markdown("Menghitung luas dan keliling `jajar genjang`")
        alas = st.number_input("Masukkan Alas", min_value=0.0)
        tinggi = st.number_input("Masukkan Tinggi", min_value=0.0)
        miring = st.number_input("Masukkan Sisi Miring", min_value=0.0)
        
        if st.button("Hitung", type="primary"):
            luas = alas * tinggi
            keliling = 2 * (alas + miring)
            st.balloons()
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Luas", value=f"{luas:.2f}", border=True)
            with col2:
                st.metric(label="Keliling", value=f"{keliling:.2f}", border=True)
                
    case _:
        st.error("Terjadi kesalahan")