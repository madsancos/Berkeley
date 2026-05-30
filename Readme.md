# 🏗️ Berkeley Image Restoration Project
<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow" />
  <img src="https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white" alt="Keras" />
  <img src="https://img.shields.io/badge/U--Net_Architecture-00599C?style=for-the-badge&logo=blueprint&logoColor=white" alt="U-Net" />
  <img src="https://img.shields.io/badge/Computer_Vision-5D3FD3?style=for-the-badge&logo=opencv&logoColor=white" alt="Computer Vision" />
  <img src="https://img.shields.io/badge/Gradio-FFBB00?style=for-the-badge&logo=huggingface&logoColor=black" alt="Gradio" />
  <img src="https://img.shields.io/badge/Dataset-Berkeley-orange?style=for-the-badge&logo=database&logoColor=white" alt="Berkeley Dataset" />
</p>

Bu proje, Berkeley veri seti üzerinde derin öğrenme tekniklerini kullanarak görüntü restorasyonu, renklendirme ve iyileştirme çalışmalarını kapsamaktadır. 

## 🚀 Proje Özeti
Şantiyemizde farklı mimari yaklaşımları bir araya getirerek, az veriyle (200 adet 224x224 görsel) maksimum görsel kaliteyi hedefledik. Proje kapsamında Streamlit üzerinden canlı bir tahmin arayüzü de geliştirilmiştir.

### [Canlı Uygulama](https://huggingface.co/spaces/sancos/Berkeley)

## 🛠️ Teknik Envanter
* **Dil:** Python 3.x
* **Kütüphaneler:** TensorFlow, Keras, Streamlit, OpenCV, Matplotlib
* **Mimariler:** Advanced U-Net, GAN (Pix2Pix), Vision Transformer, Autoencoder

## 📊 Performans Metrikleri
Projenin en kararlı modeli olan **Advanced U-Net** ile elde edilen sonuçlar:
- **Ortalama PSNR:** ~28-31 dB (Temiz ve gürültüsüz görüntü)
- **Yapısal Benzerlik (SSIM):** %91.20
- **Eğitim Süresi:** 50 Epoch (Nvidia GPU Destekli)

## 💻 Streamlit Uygulaması
Modeli dışarıdan gelen resimlerle test etmek için:
1. `berkeley_unet_model.keras` dosyasını ana dizine ekleyin.
2. Terminale `streamlit run app.py` yazın.
3. Kendi resimlerinizi yükleyip restorasyon sürecini izleyin.

## 📁 Dosya Yapısı
- `app.py`: Streamlit arayüz kodu.
- `model_training.ipynb`: Tüm deneme süreçlerini içeren Jupyter defteri.
- `berkeley_unet_model.keras`: En başarılı modelin ağırlık dosyası.

## 👷 Mühendislik Notu
"Bu proje, yapay zekada verinin niceliği ile mimarinin niteliği arasındaki dengeyi anlamak adına bir laboratuvar çalışması niteliğindedir."

---

## 🧱 Dijital İmza ve Bağlantılar

Yirmi yıl boyunca fiziksel yapılar inşa ettikten sonra, şimdi veri yığınları arasında dijital mimariler kuruyorum.

## 👨‍💻 Serdar ÖNAL
**Kıdemli İnşaat Mühendisi & Yapay Zeka Geliştiricisi | 2026**


[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/serdarönal1981)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/madsancos)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/sancos)

---
