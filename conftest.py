"""
Taiga kabul testleri için ortak ayarlar (fixture'lar) ve izlenebilirlik raporu.

Ayarlar ortam değişkenleriyle değiştirilebilir:
    TAIGA_URL          (varsayılan: http://localhost:9000)
    TAIGA_ADMIN_USER   (varsayılan: admin)
    TAIGA_ADMIN_PASS   (varsayılan: 123123)
    TEST_USER_PASS     (varsayılan: Test1234!)  -> gelistirici, paydas, yabanci kullanıcılarının şifresi
"""
import html
import inspect
import os
import time
from datetime import datetime
from pathlib import Path

import pytest
import requests

TAIGA_URL = os.getenv("TAIGA_URL", "http://localhost:9000").rstrip("/")
API = f"{TAIGA_URL}/api/v1"
ADMIN_USER = os.getenv("TAIGA_ADMIN_USER", "admin")
ADMIN_PASS = os.getenv("TAIGA_ADMIN_PASS", "123123")
TEST_USER_PASS = os.getenv("TEST_USER_PASS", "Test1234!")

# kullanıcı adı -> (e-posta, projedeki rol slug'ı)
TEST_KULLANICILARI = {
    "gelistirici": ("gelistirici@test.com", "back"),
    "paydas": ("paydas@test.com", "stakeholder"),
    "yabanci": ("yabanci@test.com", None),  # projeye üye yapılmaz
}


# --------------------------------------------------------------------------
# Yardımcı API istemcisi
# --------------------------------------------------------------------------
class TaigaClient:
    """Bir kullanıcı adına Taiga REST API'sine istek atan küçük istemci."""

    def __init__(self, token=None):
        self.session = requests.Session()
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"

    def get(self, path, **kw):
        return self.session.get(API + path, timeout=15, **kw)

    def post(self, path, **kw):
        return self.session.post(API + path, timeout=15, **kw)

    def patch(self, path, **kw):
        return self.session.patch(API + path, timeout=15, **kw)

    def delete(self, path, **kw):
        return self.session.delete(API + path, timeout=15, **kw)


def giris_yap(username, password):
    """POST /auth ile giriş yapar, Response döner."""
    return requests.post(
        f"{API}/auth",
        json={"type": "normal", "username": username, "password": password},
        timeout=15,
    )


def token_al(username, password):
    r = giris_yap(username, password)
    if r.status_code != 200:
        pytest.exit(
            f"'{username}' ile giriş yapılamadı ({r.status_code}): {r.text[:200]}\n"
            "Taiga çalışıyor mu? Test kullanıcıları oluşturuldu mu? (README'ye bakın)",
            returncode=2,
        )
    return r.json()["auth_token"]


# --------------------------------------------------------------------------
# Fixture'lar
# --------------------------------------------------------------------------
@pytest.fixture(scope="session")
def admin():
    """Proje sahibi / Product Owner rolündeki kullanıcı (admin)."""
    return TaigaClient(token_al(ADMIN_USER, ADMIN_PASS))


@pytest.fixture(scope="session")
def gelistirici():
    return TaigaClient(token_al("gelistirici", TEST_USER_PASS))


@pytest.fixture(scope="session")
def paydas():
    return TaigaClient(token_al("paydas", TEST_USER_PASS))


@pytest.fixture(scope="session")
def yabanci():
    return TaigaClient(token_al("yabanci", TEST_USER_PASS))


@pytest.fixture(scope="session")
def anonim():
    """Token'sız (giriş yapmamış) istemci."""
    return TaigaClient()


@pytest.fixture(scope="session")
def proje(admin):
    """
    Test oturumu için yeni bir ÖZEL Scrum projesi oluşturur, gelistirici ve paydas
    kullanıcılarını üye yapar; testler bitince projeyi siler.
    """
    ad = f"Test Projesi {datetime.now():%Y%m%d-%H%M%S}"
    r = admin.post("/projects", json={
        "name": ad,
        "description": "pytest kabul testleri için otomatik oluşturuldu",
        "creation_template": 1,  # Scrum şablonu
        "is_private": True,
    })
    assert r.status_code == 201, f"Proje oluşturulamadı: {r.text}"
    p = r.json()

    roller = {rol["slug"]: rol["id"] for rol in p["roles"]}
    for kullanici, (eposta, rol) in TEST_KULLANICILARI.items():
        if rol is None:
            continue
        m = admin.post("/memberships", json={
            "project": p["id"], "role": roller[rol], "username": eposta,
        })
        assert m.status_code == 201, f"{kullanici} üye yapılamadı: {m.text}"

    p["us_durumlari"] = {s["slug"]: s["id"] for s in p["us_statuses"]}
    yield p
    admin.delete(f"/projects/{p['id']}")


@pytest.fixture
def hikaye(admin, proje):
    """Her test için backlog'da yeni bir kullanıcı hikâyesi oluşturur."""
    r = admin.post("/userstories", json={
        "project": proje["id"], "subject": f"Hazır hikâye {time.time_ns()}",
    })
    assert r.status_code == 201, r.text
    return r.json()


@pytest.fixture
def sprint(admin, proje):
    from datetime import date, timedelta
    bugun = date.today()
    r = admin.post("/milestones", json={
        "project": proje["id"], "name": f"Sprint {time.time_ns()}",
        "estimated_start": str(bugun), "estimated_finish": str(bugun + timedelta(days=14)),
    })
    assert r.status_code == 201, r.text
    return r.json()


# --------------------------------------------------------------------------
# İzlenebilirlik raporu
#   @pytest.mark.iz("US2", "AC1", "TS-US2-01", "pozitif") ile işaretlenen testler
#   test bitince rapor/izlenebilirlik.md dosyasına yazılır.
# --------------------------------------------------------------------------
_SONUCLAR = []


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "iz(hikaye, kriter, senaryo, tur): izlenebilirlik bilgisi"
    )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rapor = outcome.get_result()
    isaret = item.get_closest_marker("iz")
    if isaret is None:
        return
    # setup hatası ya da test gövdesinin sonucu
    if rapor.when == "call" or (rapor.when == "setup" and rapor.outcome != "passed"):
        hikaye, kriter, senaryo, tur = isaret.args
        _SONUCLAR.append({
            "hikaye": hikaye, "kriter": kriter, "senaryo": senaryo, "tur": tur,
            "test": item.name,
            "gwt": inspect.cleandoc(item.function.__doc__ or ""),
            "hikaye_metni": " ".join((item.module.__doc__ or "").split()),
            "sure": f"{rapor.duration:.2f} sn",
            "hata": str(rapor.longrepr)[-600:] if rapor.failed else "",
            "sonuc": {"passed": "GEÇTİ", "failed": "KALDI", "skipped": "ATLANDI"}[rapor.outcome],
        })


def pytest_sessionfinish(session, exitstatus):
    if not _SONUCLAR:
        return
    klasor = Path(session.config.rootpath) / "rapor"
    klasor.mkdir(exist_ok=True)
    satirlar = [
        f"# İzlenebilirlik Tablosu\n\nÇalıştırma: {datetime.now():%d.%m.%Y %H:%M}  \n"
        f"Hedef: {TAIGA_URL}\n",
        "| Kullanıcı Hikâyesi | Kabul Kriteri | GWT Senaryosu | Tür | Otomatik Test | Sonuç |",
        "|---|---|---|---|---|---|",
    ]
    for s in sorted(_SONUCLAR, key=lambda x: x["senaryo"]):
        satirlar.append(
            f"| {s['hikaye']} | {s['kriter']} | {s['senaryo']} | {s['tur']} "
            f"| `{s['test']}` | {s['sonuc']} |"
        )

    gecen = sum(s["sonuc"] == "GEÇTİ" for s in _SONUCLAR)
    satirlar.append(f"\n**Toplam:** {len(_SONUCLAR)} test, {gecen} geçti, "
                    f"{len(_SONUCLAR) - gecen} geçmedi.\n")
    (klasor / "izlenebilirlik.md").write_text("\n".join(satirlar), encoding="utf-8")
    _html_rapor_yaz(klasor / "sonuc_raporu.html", gecen)


def _html_rapor_yaz(yol, gecen):
    """JavaScript içermeyen, her tarayıcıda açılan sonuç raporu."""
    e = html.escape
    toplam = len(_SONUCLAR)
    renk = {"GEÇTİ": "#1a7f37", "KALDI": "#cf222e", "ATLANDI": "#9a6700"}
    satirlar, son_hikaye = [], None
    for s in sorted(_SONUCLAR, key=lambda x: x["senaryo"]):
        if s["hikaye"] != son_hikaye:
            son_hikaye = s["hikaye"]
            satirlar.append(f'<tr class="baslik"><td colspan="7">{e(s["hikaye_metni"])}</td></tr>')
        hata = f'<pre class="hata">{e(s["hata"])}</pre>' if s["hata"] else ""
        satirlar.append(
            f'<tr><td>{e(s["hikaye"])}</td><td>{e(s["kriter"])}</td><td>{e(s["senaryo"])}</td>'
            f'<td>{e(s["tur"])}</td><td><pre>{e(s["gwt"])}</pre>{hata}</td>'
            f'<td><code>{e(s["test"])}</code><br><small>{e(s["sure"])}</small></td>'
            f'<td style="color:{renk[s["sonuc"]]};font-weight:bold">{s["sonuc"]}</td></tr>'
        )
    sayfa = f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><title>Taiga Test Sonuç Raporu</title>
<style>
body{{font-family:Segoe UI,Arial,sans-serif;margin:24px;color:#1f2328}}
h1{{margin:0 0 4px}} .ozet{{margin:12px 0 20px;font-size:18px}}
table{{border-collapse:collapse;width:100%;font-size:13px}}
th,td{{border:1px solid #d0d7de;padding:6px 8px;vertical-align:top;text-align:left}}
th{{background:#f6f8fa}} tr.baslik td{{background:#eef4ff;font-weight:600}}
pre{{margin:0;white-space:pre-wrap;font-family:Consolas,monospace;font-size:12px}}
pre.hata{{color:#cf222e;margin-top:6px}}
</style></head><body>
<h1>Taiga Kabul Testleri – Sonuç ve İzlenebilirlik Raporu</h1>
<div>Çalıştırma: {datetime.now():%d.%m.%Y %H:%M} · Hedef: {e(TAIGA_URL)}</div>
<div class="ozet">Toplam <b>{toplam}</b> test · <span style="color:#1a7f37"><b>{gecen} geçti</b></span>
 · <span style="color:#cf222e"><b>{toplam - gecen} geçmedi</b></span></div>
<table><tr><th>Hikâye</th><th>Kabul Kriteri</th><th>Senaryo</th><th>Tür</th>
<th>Given-When-Then</th><th>Otomatik Test</th><th>Sonuç</th></tr>
{''.join(satirlar)}
</table></body></html>"""
    yol.write_text(sayfa, encoding="utf-8")
