import streamlit as st
import pandas as pd
import joblib

# --- 1. SETTING HALAMAN ---
st.set_page_config(page_title="Dashboard Irigasi Pintar", page_icon="🌿", layout="wide")

# --- 2. CUSTOM CSS (WARNA KHAKI & HIJAU HUTAN) ---
st.markdown("""
    <style>
    /* Latar belakang utama: KHAKI (Redup & Earthy) */
    .stApp {
        background-color: #C3B091;
    }
    
    /* Toolbar/Sidebar: HIJAU HUTAN TUA (Dark Forest) */
    [data-testid="stSidebar"] {
        background-color: #1B3022;
    }

    /* --- KOREKSI FONT AGAR SANGAT TAJAM --- */
    
    /* Semua teks di Area Utama (Khaki) diganti menjadi PUTIH murni */
    .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label, .stApp div {
        color: #FFFFFF !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5); /* Shadow lebih tebal agar putih menyala di atas Khaki */
        font-weight: 600;
    }

    /* Teks di Sidebar (Hijau) diganti menjadi KHAKI agar senada */
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3, [data-testid="stSidebar"] p, 
    [data-testid="stSidebar"] label, [data-testid="stSidebar"] span {
        color: #C3B091 !important; 
        opacity: 1 !important;     
    }

    /* Ikon Tumbuhan warna Putih */
    .plant-icon {
        font-size: 70px;
        text-align: center;
        margin-top: 10px;
        color: #FFFFFF; 
    }

    /* Tombol: HIJAU HUTAN dengan teks PUTIH dan border KHAKI */
    .stButton>button {
        background-color: #1B3022;
        color: #FFFFFF;
        border-radius: 8px;
        font-weight: bold;
        border: 2px solid #C3B091;
        width: 100%;
        transition: 0.3s;
    }
    
    .stButton>button:hover {
        background-color: #2D3E33;
        border: 2px solid #FFFFFF;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
    }

    /* Mempertegas angka pada Input Box di Sidebar */
    [data-testid="stSidebar"] input {
        color: #1B3022 !important; 
        background-color: #C3B091 !important; 
        font-weight: bold !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. LOAD ASSETS ---
@st.cache_resource
def load_assets():
    model = joblib.load('model_iot.pkl')
    scaler = joblib.load('scaler_iot.pkl')
    return model, scaler

model, scaler = load_assets()

# --- 4. TAMPILAN HEADER ---
st.markdown('<p class="plant-icon">🌿</p>', unsafe_allow_html=True)
st.markdown("<h1 style='text-align: center;'>Smart Irrigation System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Monitoring & Prediksi Pengairan Urban Farming</p>", unsafe_allow_html=True)

st.divider()

# --- 5. SIDEBAR (TOOLS INPUT) ---
with st.sidebar:
    st.header("⚙️ Kontrol Sensor")
    st.write("Input data kondisi lahan:")
    
    moisture = st.slider("Kelembapan Tanah (%)", 0, 100, 50)
    ph = st.slider("pH Tanah", 4.0, 9.0, 6.5)
    temp = st.number_input("Suhu Udara (°C)", value=27.0)
    hum = st.number_input("Kelembapan Udara (%)", value=65.0)
    rain = st.number_input("Curah Hujan (mm)", value=0.0)

# --- 6. AREA UTAMA (HASIL) ---
st.write("### 📉 Status Sensor Saat Ini")
m1, m2, m3 = st.columns(3)
with m1:
    st.metric("Soil Moisture", f"{moisture}%")
with m2:
    st.metric("Temperature", f"{temp}°C")
with m3:
    st.metric("Soil pH", f"{ph}")

st.write("")

if st.button("🚀 JALANKAN ANALISIS AI"):
    input_df = pd.DataFrame([[ph, moisture, temp, hum, rain]], 
                            columns=['Soil_pH', 'Soil_Moisture', 'Temperature_C', 'Humidity', 'Rainfall_mm'])
    
    input_scaled = scaler.transform(input_df)
    prediksi = model.predict(input_scaled)[0]
    
    st.divider()
    
    if prediksi == 0:
        st.info("💡 **STATUS: TIDAK PERLU DISIRAM**. Kondisi tanah masih ideal.")
    elif prediksi == 1:
        st.warning("⚠️ **STATUS: PERLU PENYIRAMAN**. Pompa diaktifkan secara normal.")
    else:
        st.error("❗ **STATUS: PENYIRAMAN DARURAT**. Tanah kritis! Pompa durasi maksimal.")