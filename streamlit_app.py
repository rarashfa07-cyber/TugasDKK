import streamlit as st

st.title ("TUGAS DKK")
st.markdown(
    """ 
Tiara Wulandari (33) X TJKT 1
    """
)

import streamlit as st
import math

st.title(" Aplikasi Menghitung Volume Tabung")

r = st.number_input("Jari-jari (cm)", min_value=0.0)
t = st.number_input("Tinggi (cm)", min_value=0.0)

if st.button("Hitung"):
    volume = math.pi * r**2 * t
    st.success(f"Volume tabung = {volume:.2f} cm³")
if st.button("Send balloons!"):
    st.balloons()
