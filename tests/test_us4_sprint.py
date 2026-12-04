"""
US4 – Bir Product Owner olarak sprint oluşturup hikâyeleri sprinte atamak istiyorum,
      böylece iki haftalık çalışmayı planlayabilirim.
"""
from datetime import date, timedelta

import pytest

BUGUN = date.today()


@pytest.mark.iz("US4", "AC1", "TS-US4-01", "pozitif")
def test_US4_AC1_gecerli_tarihlerle_sprint_olusturulur(admin, proje):
    """
    Given  PO olarak giriş yapmışım
    When   başlangıcı bugün, bitişi 14 gün sonra olan 'Sprint A' oluştururum
    Then   yanıt 201 döner ve sprint tarihleri gönderdiğim gibi kaydedilir
    """
    r = admin.post("/milestones", json={
        "project": proje["id"], "name": "Sprint A",
        "estimated_start": str(BUGUN), "estimated_finish": str(BUGUN + timedelta(days=14)),
    })
    assert r.status_code == 201
    assert r.json()["estimated_start"] == str(BUGUN)
    assert r.json()["estimated_finish"] == str(BUGUN + timedelta(days=14))


@pytest.mark.iz("US4", "AC2", "TS-US4-02", "negatif")
def test_US4_AC2_bitisi_baslangictan_once_olan_sprint_reddedilir(admin, proje):
    """
    Given  PO olarak giriş yapmışım
    When   bitiş tarihi başlangıçtan önce olan bir sprint oluşturmaya çalışırım
    Then   yanıt 400 döner ve tarih hatası mesajı gelir
    """
    r = admin.post("/milestones", json={
        "project": proje["id"], "name": "Hatalı Sprint",
        "estimated_start": str(BUGUN + timedelta(days=14)), "estimated_finish": str(BUGUN),
    })
    assert r.status_code == 400
    assert "__all__" in r.json()


@pytest.mark.iz("US4", "AC3", "TS-US4-03", "negatif")
def test_US4_AC3_ayni_isimde_ikinci_sprint_reddedilir(admin, proje, sprint):
    """
    Given  projede 'Sprint X' adında bir sprint vardır
    When   aynı adla ikinci bir sprint oluşturulmaya çalışılır
    Then   yanıt 400 döner ve 'name' alanı için hata gelir
    """
    r = admin.post("/milestones", json={
        "project": proje["id"], "name": sprint["name"],
        "estimated_start": str(BUGUN), "estimated_finish": str(BUGUN + timedelta(days=7)),
    })
    assert r.status_code == 400
    assert "name" in r.json()


@pytest.mark.iz("US4", "AC4", "TS-US4-04", "alternatif")
def test_US4_AC4_backlogdaki_hikaye_sprinte_tasinir(admin, hikaye, sprint):
    """
    Given  backlog'da sprinte atanmamış bir hikâye ve boş bir sprint vardır
    When   hikâye sprinte atanır
    Then   yanıt 200 döner ve hikâye sprintin hikâye listesinde görünür
    """
    assert hikaye["milestone"] is None
    r = admin.patch(f"/userstories/{hikaye['id']}", json={
        "milestone": sprint["id"], "version": hikaye["version"],
    })
    assert r.status_code == 200
    assert r.json()["milestone"] == sprint["id"]
    sprint_hikayeleri = admin.get(f"/milestones/{sprint['id']}").json()["user_stories"]
    assert hikaye["id"] in [u["id"] for u in sprint_hikayeleri]
