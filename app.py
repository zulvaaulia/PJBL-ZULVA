import streamlit as st

st.set_page_config(
    page_title="quick Math",
    page_icon="👑"
)

with st.sidebar:
    col1, col2, col3 = st.columns([1,2,1])
    with col2 :
        st.image("WhatsApp_Image_2026-06-01_at_12.05.04_PM-removebg-preview.png")
    st.title("Bangun Datar")
    pilihan = st.selectbox("Pilihan Bangun Datar", ["Persegi", "Persegi Panjang", "Segitiga", "Lingkaran", "Jajar Genjang"])
    st.caption("Dibuat dengan :fire: oleh **Zulva Aulia Nur Azizah**")

match pilihan:
    case "Persegi":
        st.title("Persegi")
        st.markdown("Menghitung luas dan keliling persegi")
        sisi = st.number_input("Masukkan Sisi")
        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi
            st.success(f"Luas Persegi adalah {luas : .2f} dan kelilingnya adalah {keliling : .2f}")
            st.balloons()

    case "Persegi Panjang":
        st.title("Persegi Panjang")
        st.markdown("Menghitung luas dan keliling persegi panjang")
        panjang = st.number_input("Masukkan Panjang")
        lebar = st.number_input("Masukkan Lebar")
        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)
            st.success(f"Luas Persegi Panjang adalah {luas : .2f} dan kelilingnya adalah {keliling : .2f}")
            st.balloons()

    case "Segitiga":
        st.title("Segitiga")
        st.markdown("Menghitung luas dan keliling segitiga")
        alas = st.number_input("Masukkan Alas")
        tinggi = st.number_input("Masukkan Tinggi")
        sisi1 = st.number_input("Masukkan Sisi 1")
        sisi2 = st.number_input("Masukkan Sisi 2")
        sisi3 = st.number_input("Masukkan Sisi 3")
        if st.button("Hitung", type="primary"):
            luas = 0.5 * alas * tinggi
            keliling = sisi1 + sisi2 + sisi3
            st.success(f"Luas Segitiga adalah {luas : .2f} dan kelilingnya adalah {keliling : .2f}")
            st.balloons()

    case "Lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung luas dan keliling lingkaran")
        jari_jari = st.number_input("Masukkan Jari-Jari")
        if st.button("Hitung", type="primary"):
            luas = 3.14 * jari_jari ** 2
            keliling = 2 * 3.14 * jari_jari
            st.success(f"Luas Lingkaran adalah {luas : .2f} dan kelilingnya adalah {keliling : .2f}")
            st.balloons()

    case "Jajar Genjang":
        st.title("Jajar Genjang")
        st.markdown("Menghitung luas dan keliling jajar genjang")
        alas = st.number_input("Masukkan Alas")
        tinggi = st.number_input("Masukkan Tinggi")
        sisi_miring = st.number_input("Masukkan Sisi Miring")
        if st.button("Hitung", type="primary"):
            luas = alas * tinggi
            keliling = 2 * (alas + sisi_miring)
            st.success(f"Luas Jajar Genjang adalah {luas : .2f} dan kelilingnya adalah {keliling : .2f}")
            st.balloons()

    case _:
        st.error("Terjadi Kesalahan")
