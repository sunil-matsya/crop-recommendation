import streamlit as st
import pickle

# Load model only once
model = pickle.load(open(r"S:\Notes\water conversion\croprecommendation\model.pkl", "rb"))

st.title("Crop Recommendation System")

N = st.number_input("Nitrogen")
P = st.number_input("Phosphorous")
K = st.number_input("Potassium")
temp = st.number_input("Temperature")
hum = st.number_input("Humidity")
ph = st.number_input("pH")
rain = st.number_input("Rainfall")

if st.button("Recommend Crop"):
    result = model.predict([[N, P, K, temp, hum, ph, rain]])
    st.success(f"Recommended Crop: {result[0]}")
