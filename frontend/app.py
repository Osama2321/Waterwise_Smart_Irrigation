import streamlit as st
import requests

st.title("🌱 WaterWise AI Advisor")

with st.sidebar:
    crop = st.selectbox("Crop", ["Wheat", "Rice", "Tomato"])
    moist = st.slider("Moisture %", 0, 100, 30)
    temp = st.number_input("Temp °C", value=25)

up_file = st.file_uploader("Upload Field Photo", type=["jpg", "jpeg", "png"])

if up_file and st.button("Analyze"):
    files = {"image": (up_file.name, up_file.getvalue(), up_file.type)}
    payload = {"crop": crop, "moisture": moist, "temp": temp}
    
    res = requests.post("http://127.0.0.1:8000/analyze", data=payload, files=files)
    
    if res.status_code == 200:
        st.markdown(res.json()["report"])
        st.audio("http://127.0.0.1:8000/audio")