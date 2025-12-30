import streamlit as st

# Pengaturan Judul Halaman
st.set_page_config(page_title="Portal Kesehatan Digital", page_icon="🏥")

# Judul Utama
st.title("🏥 Akses Informasi Kesehatan")
st.write("Selamat datang di platform informasi kesehatan sederhana. Pilih topik yang ingin Anda ketahui.")

# Sidebar untuk Navigasi
menu = st.sidebar.selectbox("Pilih Menu:", ["Beranda", "Cek Gejala Umum", "Tips Hidup Sehat"])

if menu == "Beranda":
    st.subheader("Tentang Portal Ini")
    st.write("Website ini dirancang untuk memberikan akses cepat terhadap informasi kesehatan dasar bagi masyarakat.")
    st.image("https://images.unsplash.com/photo-1505751172876-fa1923c5c528?auto=format&fit=crop&q=80&w=800")

elif menu == "Cek Gejala Umum":
    st.subheader("Informasi Gejala Ringan")
    gejala = st.text_input("Masukkan gejala yang Anda rasakan (contoh: Demam, Batuk):")
    
    if gejala.lower() == "demam":
        st.warning("Pastikan istirahat cukup dan minum banyak air putih. Jika suhu > 38°C, segera hubungi dokter.")
    elif gejala.lower() == "batuk":
        st.info("Gunakan masker dan hindari minuman dingin. Minum madu atau jahe hangat dapat membantu.")
    elif gejala:
        st.write("Informasi untuk gejala tersebut belum tersedia. Tetap konsultasikan dengan ahli medis.")

elif menu == "Tips Hidup Sehat":
    st.subheader("Tips Harian")
    st.success("1. Minum air putih minimal 8 gelas sehari.")
    st.success("2. Olahraga rutin minimal 30 menit.")
    st.success("3. Tidur yang cukup (7-8 jam).")