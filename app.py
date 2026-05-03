import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np
import os

# ==========================================
#  SAYFA AYARLARI
# ==========================================
st.set_page_config(
    page_title="Berkeley Görüntü Restorasyon",
    page_icon="🏗️",
    layout="wide" # Geniş ekran, sonuçları yan yana görmek için daha iyi
)

# ==========================================
#  MODEL YÜKLEME (GÜVENLİ MOD)
# ==========================================
@st.cache_resource
def load_berkeley_model():
    model_path = 'berkeley_unet_model.keras'
    
    if not os.path.exists(model_path):
        return None
    try:
        # Berkeley U-Net modelini tam olarak yükler
        return tf.keras.models.load_model(model_path)
    except:
        return None

# Model yükleme işlemini başlat
model = load_berkeley_model()

# Kenar çubuğunda durum bilgisi
if model is not None:
    st.sidebar.success("✅ Berkeley U-Net Modeli Yüklendi")
else:
    st.sidebar.error("❌ Model Dosyası Bulunamadı!")
    st.sidebar.info("Lütfen 'berkeley_unet_model.keras' dosyasının uygulama ile aynı klasörde olduğundan emin olun.")

# ==========================================
#  ARAYÜZ VE GÖRSELLEŞTİRME
# ==========================================
st.title("🏗️ Berkeley Görüntü Restorasyon Sistemi")
st.markdown("""
    Bu sistem, **Berkeley Segmentation Veri Seti** üzerinde eğitilmiş **U-Net** mimarisi kullanarak 
    görüntüleri analiz eder ve restorasyon/segmentasyon çıktısı üretir.
""")

uploaded_file = st.file_uploader("Analiz edilecek resmi seçin...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    if model is None:
        st.error("Model yüklenemediği için analiz yapılamıyor.")
    else:
        # Resmi yükle
        image = Image.open(uploaded_file).convert('RGB')
        
        # Ekranı ikiye bölelim: Giriş ve Çıkış
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🖼️ Orijinal Resim")
            st.image(image, use_container_width=True)
        
        # --- ÖN İŞLEME ---
        # U-Net genellikle 224x224 veya 256x256 çalışır. 
        # Modelinizin eğitim boyutuna göre (224, 224) olarak ayarladık.
        img_resized = image.resize((224, 224))
        img_array = np.array(img_resized) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        # --- TAHMİN ---
        with st.spinner('🚀 U-Net derin analiz yapıyor...'):
            prediction = model.predict(img_array)
            # Prediction genellikle (1, 224, 224, C) formatındadır.
            output_image = prediction[0]
        
        with col2:
            st.subheader("🤖 Model Çıktısı (Restorasyon)")
            # clamp=True görüntünün 0-1 arasında kalmasını sağlar
            st.image(output_image, clamp=True, use_container_width=True)

        st.success("✅ Analiz başarıyla tamamlandı.")

# ==========================================
#  ALT BİLGİ
# ==========================================
st.divider()
st.caption("Serdar ÖNAL | İnşaat Mühendisi & Yapay Zeka Geliştiricisi | 2026")