# 🧪 Taiga Proje Yönetim Platformu — Kabul Testleri & Test Otomasyonu

[![Python](https://img.shields.io/badge/Python-3.11.9-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![pytest](https://img.shields.io/badge/pytest-8.2.0-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Taiga](https://img.shields.io/badge/Target-Taiga_REST_API_v1-4E9A06?style=for-the-badge)](https://taiga.io/)

> **Fırat Üniversitesi — Mühendislik Fakültesi — Yazılım Mühendisliği Bölümü**  
> **Ders:** YMÜ 415 Yazılım Geçerleme ve Sınama  
> **Proje Konusu:** Taiga Proje Yönetim Platformunda Kullanıcı Hikâyelerinden Kabul Testleri Türetilmesi ve `pytest` ile Test Otomasyonu

---

## 📋 Proje Özeti

Bu proje, çok rollü ve kapsamlı bir çevik proje yönetim platformu olan açık kaynaklı **Taiga** uygulaması üzerinde sistematik bir **Kara Kutu (Black-Box)** ve **Davranış Odaklı (BDD — Given-When-Then)** test sürecini uygular.

Projede temel olarak **gereksinim ile test arasındaki izlenebilirlik kopukluğunu gidermek** hedeflenmiştir. Bu amaçla:
- **4 farklı kullanıcı rolü** (`admin`, `gelistirici`, `paydas`, `yabanci`) tanımlanmıştır.
- **7 Kullanıcı Hikâyesi (User Story)** ve bunlara bağlı **25 ölçülebilir Kabul Kriteri (Acceptance Criteria)** yazılmıştır.
- Kabul kriterlerinden **30 adet Given-When-Then test senaryosu** (10 Pozitif, 17 Negatif, 3 Alternatif Akış) türetilmiştir.
- Senaryoların **tamamı (30/30)** `pytest` ve `requests` kütüphaneleri kullanılarak Taiga REST API (`/api/v1/...`) düzeyinde otomatikleştirilmiştir.
- Seçilen **18 kritik senaryo** ayrıca Taiga web arayüzü üzerinde **manuel olarak** doğrulanmış ve ekran görüntüleriyle belgelenmiştir.
- Her test koşumunda özel `@pytest.mark.iz` kancası sayesinde **otomatik izlenebilirlik matrisi** ve **HTML sonuç raporu** üretilmektedir.

---

## 👥 Proje Ekibi (Grup 1)

| Adı Soyadı | Öğrenci Numarası | Rol / Katkı |
| :--- | :---: | :--- |
| **Tuanna Karadağoğlu** | `230290002` | Test Mimarisi, API Otomasyonu, Manuel Test & Raporlama |
| **Melike Yanlıç** | `230290008` | Senaryo Tasarımı, Test Otomasyonu & Dokümantasyon |
| **Ecem Beyza Dartay** | `230290020` | Kabul Kriterleri, Manuel Test & Doğrulama |
| **Zeynep Turan** | `230290072` | Test Verileri, Senaryo Analizi & Raporlama |

---

## 🏗️ Proje Dizin Yapısı

```text
taiga-test-otomasyonu/
├── docs/
│   ├── Grup1_Sinama_230290002_230290008_230290020_230290072.pdf  # Detaylı Proje Raporu ve Manuel Test Kanıtları
│   └── senaryolar.md                                             # Given-When-Then Test Senaryoları Dokümanı
├── rapor/
│   ├── izlenebilirlik.md                                         # Otomatik üretilen Gereksinim-Test İzlenebilirlik Tablosu
│   ├── sonuc_raporu.html                                         # Özel tasarımlı bağımsız HTML sonuç raporu
│   └── test_raporu.html                                          # Standart pytest-html raporu
├── tests/
│   ├── test_us1_giris.py                                         # US1: Kimlik Doğrulama ve Oturum Yönetimi Testleri
│   ├── test_us2_hikaye_ekleme.py                                 # US2: Product Owner Backlog Hikâye Ekleme Testleri
│   ├── test_us3_durum_guncelleme.py                              # US3: İş Akışı Durum Güncelleme ve Sürüm Kontrolü
│   ├── test_us4_sprint.py                                        # US4: Sprint Planlama ve Hikâye Atama Testleri
│   ├── test_us5_gorev.py                                         # US5: Geliştirici Görev (Task) Oluşturma Testleri
│   ├── test_us6_paydas_yetkileri.py                              # US6: Paydaş (Stakeholder) Rol Kısıtları ve Issue Testleri
│   └── test_us7_ozel_proje.py                                    # US7: Özel Proje Gizliliği ve Yetkisiz Erişim Testleri
├── .gitignore
├── conftest.py                                                   # Ortak API istemcileri, dinamik proje fixture'ları ve rapor üretici
├── kullanici_olustur.py                                          # Taiga Django kabuğunda test rollerini oluşturan betik
├── pytest.ini                                                    # pytest ve özel marker (@pytest.mark.iz) yapılandırması
├── README.md
└── requirements.txt                                              # Python bağımlılıkları
🎯 Test Kapsamı ve Kullanıcı HikâyeleriTestler, Taiga'nın varsayılan Scrum şablonundaki roller üzerinden yürütülmüştür:Hikâye IDİlgili RolKullanıcı Hikâyesi ÖzetiKabul KriteriSenaryo SayısıUS1Kullanıcı (admin)Doğru kimlik bilgileriyle oturum açma ve token doğrulama46 (2P, 4N)US2Product Owner (admin)Backlog'a yeni kullanıcı hikâyesi ekleme44 (2P, 2N)US3Product Owner (admin)Hikâye durumunu güncelleme ve eşzamanlılık (version) kontrolü44 (1P, 2N, 1A)US4Product Owner (admin)Tarih doğrulamalı Sprint oluşturma ve hikâye atama44 (1P, 2N, 1A)US5Geliştirici (gelistirici)Hikâyelere alt görev (task) ekleme ve listeleme33 (2P, 1N)US6Paydaş (paydas)Hikâyeleri salt okunur izleme, değişiklik engeli ve hata (issue) bildirimi46 (1P, 4N, 1A)US7Dış Kullanıcı (yabanci)Özel projelere ve içeriklerine yetkisiz erişimin engellenmesi23 (1P, 2N)TOPLAM4 Rol7 Kullanıcı Hikâyesi25 AC30 Senaryo(P: Pozitif Akış, N: Negatif Akış, A: Alternatif Akış)🚀 Kurulum ve Çalıştırma AdımlarıTestleri yerel bilgisayarınızda çalıştırmak için önce resmi Taiga Docker ortamını ayağa kaldırmanız, ardından test kullanıcılarını oluşturup pytest paketini çalıştırmanız gerekir.Ön GereksinimlerDocker Desktop (ve Docker Compose)Python 3.11+Git1. Taiga Uygulamasını Docker ile Ayağa KaldırmaTaiga'nın resmi deposunu klonlayın, servisleri başlatın ve yönetici (admin) hesabını oluşturun:Bashgit clone [https://github.com/taigaio/taiga-docker.git](https://github.com/taigaio/taiga-docker.git)
cd taiga-docker
docker compose up -d
docker compose -f docker-compose.yml -f docker-compose-inits.yml run --rm taiga-manage createsuperuser
Servisler tamamen başladıktan sonra tarayıcıdan http://localhost:9000 adresine giderek Taiga arayüzünün açıldığını doğrulayın.2. Test Kullanıcılarını OluşturmaTaiga'da dışarıdan herkese açık kayıt varsayılan olarak kapalıdır. Bu repoda yer alan kullanici_olustur.py dosyasını taiga-docker klasörünün içine kopyalayın ve Django kabuğu üzerinden çalıştırın:Windows PowerShell için:PowerShellGet-Content kullanici_olustur.py | docker compose -f docker-compose.yml -f docker-compose-inits.yml run --rm -T taiga-manage shell
(Bu komut gelistirici, paydas ve yabanci kullanıcılarını otomatik olarak oluşturur.)3. Otomasyon Bağımlılıklarını Yükleme ve Testleri ÇalıştırmaBu test otomasyonu deposuna geçin, gerekli Python kütüphanelerini kurun ve belirlediğiniz admin şifresini ortam değişkeni olarak atayarak testleri başlatın:PowerShell# Bağımlılıkları yükle
python -m pip install -r requirements.txt

# Admin şifresini ortam değişkenine tanımla
$env:TAIGA_ADMIN_PASS="<olusturdugunuz_admin_sifresi>"

# Tüm testleri çalıştır
python -m pytest -v
4. Tekil Senaryo veya Hikâye Bazlı ÇalıştırmaÖrneğin yalnızca Paydaş yetkilerini (US6) test etmek için:PowerShellpython -m pytest tests/test_us6_paydas_yetkileri.py -v
📊 Test Sonuçları ve İzlenebilirlik Raporuİzolasyon ve Tekrarlanabilirlik: conftest.py içindeki proje fixture'ı, her test oturumu başında temiz bir özel Scrum projesi oluşturur, rolleri atar ve testler tamamlandığında projeyi otomatik olarak siler. Böylece testler birbirini etkilemeden istenildiği kadar tekrarlanabilir.Başarı Oranı: 30 otomatik test senaryosunun tamamı (30/30 PASSED) ortalama 4.10 – 5.05 saniye içerisinde başarıyla tamamlanmaktadır.Otomatik Raporlama: Test koşumu bittiğinde sonuçlar otomatik olarak şu dosyalara yazılır:rapor/sonuc_raporu.html (Tarayıcıda doğrudan açılabilen görsel izlenebilirlik ve sonuç raporu)rapor/izlenebilirlik.md (Markdown formatında Hikâye → Kriter → Senaryo → Test → Sonuç matrisi)docs/Grup1_Sinama_230290002_230290008_230290020_230290072.pdf (18 manuel testin adım adım ekran görüntülerini ve teknik analizleri içeren proje raporu)
---

### Dosyayı Kaydetme ve GitHub'a Gönderme
1. VS Code'da içerideki `taiga-testleri` klasörünün içindeki `README.md` dosyasını aç, mevcut içeriği silip yukarıdaki kodun tamamını yapıştır ve **`Ctrl + S`** ile kaydet.
2. Ardından terminalde içerideki `taiga-testleri` klasöründe olduğundan emin olup şu komutlarla repoya gönder:

```powershell
git init
git add .
git commit -m "Proje dosyalari, otomasyon kodlari, raporlar ve detayli README eklendi"
git branch -M main
git remote add origin https://github.com/tuannakaradagoglu/REPO_ADIN.git
git push -u origin main
(Komuttaki REPO_ADIN kısmını az önce GitHub'da oluşturduğun reponun adıyla değiştirmeyi unutma.)
