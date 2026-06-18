import streamlit as st
import pickle
import pandas as pd
import time

st.set_page_config(page_title="EcoKal AI", page_icon="🌲", layout="centered")
st.title("🌲 EcoKal: Deteksi Dini Karhutla & Kualitas Udara")
st.markdown("Masukkan parameter cuaca hari ini. *Machine Learning* akan memprediksi tingkat kerawanan lingkungan berdasarkan data historis.")

# Load Model AI
@st.cache_resource
def load_model():
    with open('model_ecokal.pkl', 'rb') as file:
        return pickle.load(file)

try:
    model = load_model()
    model_ready = True
except FileNotFoundError:
    st.error("Model AI tidak ditemukan! Silakan jalankan train.py terlebih dahulu.")
    model_ready = False

if model_ready:
    st.markdown("### 🌡️ Parameter Cuaca Saat Ini")
    
    col1, col2 = st.columns(2)
    
    with col1:
        suhu = st.slider("Suhu Udara (°C)", min_value=20.0, max_value=45.0, value=32.0, step=0.5)
        kelembaban = st.slider("Kelembaban Relatif / RH (%)", min_value=10.0, max_value=100.0, value=60.0, step=1.0)
        
    with col2:
        angin = st.slider("Kecepatan Angin (km/h)", min_value=0.0, max_value=50.0, value=10.0, step=1.0)
        hujan = st.slider("Curah Hujan (mm)", min_value=0.0, max_value=100.0, value=5.0, step=1.0)

    st.markdown("---")
    
    if st.button("Analisis Risiko Lingkungan", type="primary"):
        with st.spinner("Mengomparasi cuaca saat ini dengan database Karhutla historis..."):
            time.sleep(1.5) 
            
            input_data = pd.DataFrame(
                [[suhu, kelembaban, angin, hujan]], 
                columns=['Temperature', 'RH', 'Ws', 'Rain']
            )
            
            prediksi = model.predict(input_data)[0]
            
        st.subheader("Hasil Analisis AI:")
        
        if "AMAN" in prediksi:
            st.success(f"**{prediksi}**")
            st.info("Saran: Kualitas udara terpantau baik. Tidak ada indikasi suhu ekstrem yang memicu titik api.")
        else:
            st.error(f"**{prediksi}**")
            st.info("Saran: RISIKO TINGGI! Parameter cuaca ini secara historis sering memicu Karhutla. Laporkan jika melihat titik api dan kurangi aktivitas luar ruangan.")
            
        st.caption("**Catatan Etika:** Sistem peringatan dini ini dibangun dari data historis cuaca. Penetapan status darurat bencana sepenuhnya berada di bawah wewenang pemerintah dan BPBD setempat.")