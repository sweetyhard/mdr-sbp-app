1️⃣ Streamlit Community Cloud (ÖNERİLEN – en kolay)
Ne gerekir?

GitHub hesabı

Uygulama dosyan (app.py)

requirements.txt

Dosya yapısı
mdr-sbp-app/
├─ app.py
└─ requirements.txt


requirements.txt

streamlit

Adımlar

GitHub’da yeni repo aç

Public olsun

Repo adı: mdr-sbp-score

Dosyaları yükle

app.py

requirements.txt

Streamlit Cloud’a gir

https://share.streamlit.io

GitHub ile giriş yap

New app → repo’yu seç

Branch: main

File path: app.py

Deploy’a bas
⏱️ ~30 saniye sonra link hazır

Sonuç

https://mdr-sbp-score.streamlit.app

HTTPS var

Ücretsiz

Klinik demo / eğitim için ideal

📌 Artı: Kod güncellersen otomatik redeploy
📌 Eksi: Çok yoğun trafik veya hasta verisi için uygun değil

2️⃣ Hugging Face Spaces (ücretsiz, stabil)

Streamlit’i aynen çalıştırır, bazen Streamlit Cloud’dan bile stabil.

Adımlar

https://huggingface.co
 → hesap aç

New Space

Space type: Streamlit

Dosyaları yükle:

app.py

requirements.txt

Save → otomatik build

Link örneği
https://huggingface.co/spaces/kullaniciadi/mdr-sbp


📌 Artı

Uzun süre açık kalır

Sağlık eğitimi projeleri için çok kullanılıyor

📌 Eksi

Domain adı daha “teknik”

3️⃣ Kendi sunucun (VPS) – hastane / kurumsal kullanım

Hasta verisi girilecekse önerilen yol budur

Gerekenler

VPS (DigitalOcean, Hetzner, AWS, Türk Telekom Bulut vs.)

Linux (Ubuntu)

Domain (isteğe bağlı)

Özet mimari
Internet
  ↓
Nginx (HTTPS)
  ↓
Streamlit (localhost:8501)

Temel komutlar (özet)
sudo apt update
sudo apt install python3-pip nginx
pip install streamlit
streamlit run app.py --server.port 8501


Nginx reverse proxy ile dışarı açılır.

📌 Artı

KVKK uyumlu yapı kurulabilir

Şifre, kullanıcı girişi eklenebilir

📌 Eksi

Teknik bakım gerekir

4️⃣ Hangisini seçmeliyim?
Amaç	Öneri
Eğitim / sunum / demo	Streamlit Cloud
Uzun süre açık, ücretsiz	Hugging Face Spaces
Klinik içi kullanım	VPS
Hasta verisi girilecek	VPS + HTTPS + auth
5️⃣ Kritik uyarı (önemli ⚠️)

Bu uygulama:

Tıbbi karar destek niteliğinde

Hasta verisi giriliyorsa:

Açık internet uygun değildir

KVKK / GDPR sorumluluğu doğar

Bu nedenle herkese açık sürümde mutlaka şu ibareyi tut:

“Bu araç eğitim amaçlıdır, klinik kararın yerini tutmaz.”

(İstersen hukuken düzgün bir disclaimer metni de yazarım.)

İstersek bir üst seviye yapabiliriz

Bir sonraki adımda şunları yapabilirim:

🔐 Şifreli giriş (login)

🧾 PDF rapor çıktısı

🏥 Hastane içi kullanım için lokal kurulum paketi

📱 Mobil uyumlu sade arayüz

🌍 Türkçe–İngilizce toggle

Hangisini hedefliyorsan söyle, oradan devam edelim.
