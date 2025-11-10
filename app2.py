import streamlit as st
import math

st.title("Kalkulator Geometri Interaktif Lengkap")

st.write("Masukkan parameter bentuk geometri untuk menghitung luas dan volume.")

bentuk = st.selectbox("Pilih bentuk geometri", [
    "Kubus", "Balok", "Prisma Segitiga", "Limas Segiempat", "Limas Persegi Panjang", 
    "Limas Segitiga", "Tabung", "Bola", "Kerucut"
])

if bentuk == "Kubus":
    sisi = st.number_input("Panjang sisi (cm)", min_value=0.0, step=0.1)
    if sisi > 0:
        if st.button("Hitung Luas dan Volume"):
            luas = 6 * sisi**2
            volume = sisi**3
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Balok":
    p = st.number_input("Panjang (cm)", min_value=0.0, step=0.1)
    l = st.number_input("Lebar (cm)", min_value=0.0, step=0.1)
    t = st.number_input("Tinggi (cm)", min_value=0.0, step=0.1)
    if p > 0 and l > 0 and t > 0:
        if st.button("Hitung Luas dan Volume"):
            luas = 2 * (p*l + p*t + l*t)
            volume = p * l * t
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Prisma Segitiga":
    a = st.number_input("Alas segitiga (cm)", min_value=0.0, step=0.1)
    t_s = st.number_input("Tinggi segitiga (cm)", min_value=0.0, step=0.1)
    T = st.number_input("Tinggi prisma (cm)", min_value=0.0, step=0.1)
    if a > 0 and t_s > 0 and T > 0:
        if st.button("Hitung Luas dan Volume"):
            luas_alas = 0.5 * a * t_s
            luas = (2 * luas_alas) + (a + t_s + math.sqrt(a**2 + t_s**2)) * T
            volume = luas_alas * T
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Limas Segiempat":
    s = st.number_input("Panjang sisi alas (cm)", min_value=0.0, step=0.1)
    t = st.number_input("Tinggi limas (cm)", min_value=0.0, step=0.1)
    if s > 0 and t > 0:
        if st.button("Hitung Luas dan Volume"):
            luas_alas = s**2
            tinggi_sisi = math.sqrt((s/2)**2 + t**2)
            luas_selubung = 2 * s * tinggi_sisi / 2
            luas = luas_alas + luas_selubung
            volume = (1/3) * luas_alas * t
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Limas Persegi Panjang":
    p = st.number_input("Panjang alas (cm)", min_value=0.0, step=0.1)
    l = st.number_input("Lebar alas (cm)", min_value=0.0, step=0.1)
    t = st.number_input("Tinggi limas (cm)", min_value=0.0, step=0.1)
    if p > 0 and l > 0 and t > 0:
        if st.button("Hitung Luas dan Volume"):
            luas_alas = p * l
            luas = luas_alas + (p + l) * math.sqrt((t**2) + ((p/2)**2))
            volume = (1/3) * luas_alas * t
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Limas Segitiga":
    a = st.number_input("Alas segitiga (cm)", min_value=0.0, step=0.1)
    t_s = st.number_input("Tinggi segitiga alas (cm)", min_value=0.0, step=0.1)
    t_l = st.number_input("Tinggi limas (cm)", min_value=0.0, step=0.1)
    if a > 0 and t_s > 0 and t_l > 0:
        if st.button("Hitung Luas dan Volume"):
            luas_alas = 0.5 * a * t_s
            luas = luas_alas + 3 * (0.5 * a * math.sqrt((t_l**2) + ((a/2)**2)))
            volume = (1/3) * luas_alas * t_l
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Tabung":
    r = st.number_input("Jari-jari alas (cm)", min_value=0.0, step=0.1)
    t = st.number_input("Tinggi tabung (cm)", min_value=0.0, step=0.1)
    if r > 0 and t > 0:
        if st.button("Hitung Luas dan Volume"):
            luas = 2 * math.pi * r * (r + t)
            volume = math.pi * r**2 * t
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Bola":
    r = st.number_input("Jari-jari (cm)", min_value=0.0, step=0.1)
    if r > 0:
        if st.button("Hitung Luas dan Volume"):
            luas = 4 * math.pi * r**2
            volume = (4/3) * math.pi * r**3
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

elif bentuk == "Kerucut":
    r = st.number_input("Jari-jari alas (cm)", min_value=0.0, step=0.1)
    t = st.number_input("Tinggi (cm)", min_value=0.0, step=0.1)
    if r > 0 and t > 0:
        if st.button("Hitung Luas dan Volume"):
            s = math.sqrt(r**2 + t**2)
            luas = math.pi * r * (r + s)
            volume = (1/3) * math.pi * r**2 * t
            st.success(f"Luas Permukaan = {luas:.2f} cm² | Volume = {volume:.2f} cm³")

st.info("Isi semua nilai terlebih dahulu, lalu tekan tombol 'Hitung Luas dan Volume' untuk melihat hasil.")