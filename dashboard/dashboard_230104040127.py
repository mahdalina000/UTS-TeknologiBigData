import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
import os

# 1. KONFIGURASI HALAMAN
st.set_page_config(
    page_title="Smart Campus Analytics", 
    page_icon="🎓", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. CUSTOM CSS (Memperbaiki Visibilitas Teks KPI)
st.markdown("""
    <style>
    /* Mengatur latar belakang aplikasi */
    .main { background-color: #0e1117; }
    
    /* Mempercantik kartu KPI agar teks Putih terlihat jelas */
    [data-testid="stMetric"] {
        background-color: #1a2a6c; 
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #00CC96;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.5);
    }
    
    /* Memaksa warna teks Label & Nilai menjadi Putih */
    [data-testid="stMetricLabel"] p {
        color: #ffffff !important;
        font-size: 16px !important;
        font-weight: bold !important;
    }
    [data-testid="stMetricValue"] div {
        color: #ffffff !important;
        font-size: 28px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. HEADER
st.title("🎓 Smart Campus Attendance Real-Time Analytics")
st.write(f"Monitoring Kepadatan Gedung | **Mahdalina** | **230104040127**")
st.markdown("---")

# 4. DATA LOADING (Path Absolute sesuai standar UTS)
base_path = "/home/mahdalina/bigdata-project/uts-tbg-230104040127/output"
path_ml = f"{base_path}/ml_attendance"

def load_data():
    if os.path.exists(path_ml):
        # Membaca data Parquet yang dihasilkan Spark
        return pd.read_parquet(path_ml)
    return None

df = load_data()

if df is not None and not df.empty:
    # --- SIDEBAR CONTROL ---
    list_gedung = df['building'].unique()
    selected_gedung = st.sidebar.selectbox("📍 Pilih Gedung/Zona", list_gedung)
    
    # Filter data berdasarkan pilihan gedung
    df_filtered = df[df['building'] == selected_gedung].sort_values("timestamp")

    # --- SECTION 1: KPI METRICS ---
    st.subheader("📊 Key Performance Indicators")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        current = df_filtered['attendance_count'].iloc[-1]
        st.metric("Pengunjung Sekarang", f"{current} Mhs")
    with col2:
        avg_val = int(df_filtered['attendance_count'].mean())
        st.metric("Rata-rata Harian", f"{avg_val} Mhs")
    with col3:
        max_val = df_filtered['attendance_count'].max()
        st.metric("Puncak Kepadatan", f"{max_val} Mhs")

    # --- SECTION 2: TREN VISUALIZATION ---
    st.markdown("---")
    st.subheader(f"📈 Visualisasi Tren Kehadiran: {selected_gedung}")
    
    fig = px.area(
        df_filtered, 
        x="timestamp", 
        y="attendance_count",
        color_discrete_sequence=['#00CC96'],
        labels={"attendance_count": "Jumlah Mahasiswa", "timestamp": "Waktu"},
        template="plotly_dark"
    )
    fig.update_layout(height=400, margin=dict(l=20, r=20, t=30, b=20))
    st.plotly_chart(fig, use_container_width=True)

    # --- SECTION 3: AI PREDICTION (LINEAR REGRESSION) ---
    st.markdown("---")
    st.subheader("🤖 AI Prediction & Analisis Jam Sibuk")
    
    left_col, right_col = st.columns([1, 2])
    
    # Menyiapkan fitur (Jam) dan target (Jumlah Mahasiswa)
    X = df_filtered[['hour']].values
    y = df_filtered['attendance_count'].values

    if len(X) > 2:
        # Melatih model Linear Regression secara real-time
        model = LinearRegression().fit(X, y)
        
        with left_col:
            st.info("Gunakan slider untuk memprediksi jumlah mahasiswa pada jam tertentu.")
            input_jam = st.select_slider("Pilih Jam Operasional (07-21)", options=list(range(7, 22)), value=12)
            prediction = model.predict([[input_jam]])
            pred_value = max(0, int(prediction[0])) # Memastikan hasil tidak negatif
            
        with right_col:
            # Gauge Chart untuk visualisasi hasil prediksi
            fig_gauge = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = pred_value,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': f"Prediksi Jam {input_jam}:00", 'font': {'size': 20}},
                gauge = {
                    'axis': {'range': [0, 350]},
                    'bar': {'color': "#636EFA"},
                    'steps': [
                        {'range': [0, 100], 'color': "#2ecc71"}, # Hijau (Sepi)
                        {'range': [100, 250], 'color': "#f1c40f"}, # Kuning (Normal)
                        {'range': [250, 350], 'color': "#e74c3c"}], # Merah (Padat)
                }
            ))
            fig_gauge.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20), paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_gauge, use_container_width=True)

        # Output Analisis (Wajib untuk UTS)
        status = "PADAT (Siaga)" if pred_value > 200 else "NORMAL / SEPI"
        st.success(f"**Hasil Analisis:** Pada jam {input_jam}:00, gedung **{selected_gedung}** diprediksi akan memiliki status **{status}** dengan estimasi **{pred_value} mahasiswa**.")
    else:
        st.warning("⚠️ Menunggu data lebih banyak dari Spark untuk menjalankan prediksi AI...")

else:
    st.error("❌ Data Parquet belum ditemukan! Pastikan script 'main_uts' sudah berjalan di Terminal 1.")
    st.info("Tips: Tunggu sekitar 20 detik setelah menjalankan script ingestion.")