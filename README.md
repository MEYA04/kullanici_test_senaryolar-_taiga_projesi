# Taiga Kabul Testleri (pytest)

Yazılım Geçerleme ve Sınama dersi projesi. Taiga'nın REST API'si üzerinden 7 kullanıcı hikâyesi, 25 kabul kriteri
ve 30 otomatik test (pozitif / negatif / alternatif akış).

```
taiga-testleri/
├── conftest.py              # ortak fixture'lar + izlenebilirlik raporu üretimi
├── kullanici_olustur.py     # test kullanıcılarını Taiga'da oluşturur (bir kez)
├── pytest.ini
├── requirements.txt
├── docs/senaryolar.md       # hikâyeler, kabul kriterleri, Given-When-Then tabloları (rapora koyulacak)
└── tests/
    ├── test_us1_giris.py
    ├── test_us2_hikaye_ekleme.py
    ├── test_us3_durum_guncelleme.py
    ├── test_us4_sprint.py
    ├── test_us5_gorev.py
    ├── test_us6_paydas_yetkileri.py
    └── test_us7_ozel_proje.py
```

## 1. Taiga'yı çalıştırın (bir kez)

taiga-docker klasöründe:

```bash
docker compose up -d
```

Tarayıcıda `http://localhost:9000` açılıyorsa hazır. Admin kullanıcınız yoksa:

```bash
docker compose -f docker-compose.yml -f docker-compose-inits.yml run --rm taiga-manage createsuperuser
```

## 2. Test kullanıcılarını oluşturun (bir kez)

`kullanici_olustur.py` dosyasını **taiga-docker klasörüne kopyalayın** ve orada çalıştırın.
Bu komut `gelistirici`, `paydas` ve `yabanci` kullanıcılarını `Test1234!` şifresiyle oluşturur.

Git Bash / Linux / macOS:
```bash
docker compose -f docker-compose.yml -f docker-compose-inits.yml run --rm -T taiga-manage shell < kullanici_olustur.py
```

Windows PowerShell (`<` çalışmaz, bunun yerine):
```powershell
Get-Content kullanici_olustur.py | docker compose -f docker-compose.yml -f docker-compose-inits.yml run --rm -T taiga-manage shell
```

Çıktıda `hazir: gelistirici`, `hazir: paydas`, `hazir: yabanci` görmelisiniz.

## 3. Testleri çalıştırın

taiga-testleri klasöründe:

```bash
pip install -r requirements.txt
```

Admin şifreniz `123123` değilse önce ortam değişkenini ayarlayın:

```powershell
# PowerShell
$env:TAIGA_ADMIN_USER="admin"; $env:TAIGA_ADMIN_PASS="sizin_sifreniz"
```
```bash
# Git Bash / Linux / macOS
export TAIGA_ADMIN_USER=admin TAIGA_ADMIN_PASS=sizin_sifreniz
```

Sonra:

```bash
pytest --html=rapor/test_raporu.html --self-contained-html
```

Taiga başka bir adreste çalışıyorsa `TAIGA_URL` değişkenini ayarlayın (varsayılan `http://localhost:9000`).

## Çıktılar

- `rapor/izlenebilirlik.md`: Hikâye → Kabul Kriteri → GWT Senaryosu → Test → Sonuç tablosu. Her çalıştırmada otomatik güncellenir.
- `rapor/test_raporu.html`: pytest-html raporu (ekran görüntüsü için uygun).

Testler her çalıştırmada kendi özel projesini oluşturur ve sonunda siler. Mevcut projelerinize dokunmaz.

## Sunumda tek senaryoyu canlı çalıştırmak

```bash
pytest -k test_US6_AC2_paydas_hikaye_ekleyemez -v
pytest tests/test_us6_paydas_yetkileri.py -v
```
