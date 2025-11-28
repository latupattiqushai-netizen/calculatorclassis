# Import library Streamlit
import streamlit as st

# Judul aplikasi
st.title("Kalkulator Sederhana")

# Input untuk angka pertama
num1 = st.number_input("Masukkan angka pertama", value=0.0)

# Input untuk angka kedua
num2 = st.number_input("Masukkan angka kedua", value=0.0)

# Pilih operasi
operation = st.selectbox("Pilih operasi", ["Tambah", "Kurang", "Kali", "Bagi"])

# Tombol untuk menghitung
if st.button("Hitung"):
    if operation == "Tambah":
        result = num1 + num2
    elif operation == "Kurang":
        result = num1 - num2
    elif operation == "Kali":
        result = num1 * num2
    elif operation == "Bagi":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Tidak bisa bagi dengan nol"
    
    # Tampilkan hasil
    st.write(f"Hasil: {result}")
