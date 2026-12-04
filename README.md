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



.
