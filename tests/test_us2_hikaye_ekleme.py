"""
US2 – Bir Product Owner olarak backlog'a kullanıcı hikâyesi eklemek istiyorum,
      böylece ekip yapılacak işleri görebilir.
"""
import pytest


def backlog(client, proje):
    r = client.get("/userstories", params={"project": proje["id"]})
    assert r.status_code == 200
    return r.json()


@pytest.mark.iz("US2", "AC1", "TS-US2-01", "pozitif")
def test_US2_AC1_baslikli_hikaye_olusturulur(admin, proje):
    """
    Given  PO olarak giriş yapmışım ve projem açık
    When   'Kullanıcı şifresini sıfırlayabilmeli' başlıklı hikâye eklerim
    Then   yanıt 201 döner, hikâyeye bir ref numarası atanır ve durumu 'New' olur
    """
    r = admin.post("/userstories", json={
        "project": proje["id"], "subject": "Kullanıcı şifresini sıfırlayabilmeli",
    })
    assert r.status_code == 201
    us = r.json()
    assert us["subject"] == "Kullanıcı şifresini sıfırlayabilmeli"
    assert us["ref"] > 0
    assert us["status"] == proje["us_durumlari"]["new"]


@pytest.mark.iz("US2", "AC2", "TS-US2-02", "pozitif")
def test_US2_AC2_eklenen_hikaye_backlogda_listelenir(admin, proje):
    """
    Given  backlog'da N hikâye vardır
    When   yeni bir hikâye eklenir
    Then   backlog listesinde N+1 hikâye bulunur ve yeni hikâye listededir
    """
    once = len(backlog(admin, proje))
    yeni = admin.post("/userstories", json={
        "project": proje["id"], "subject": "Listede görünmeli",
    }).json()
    liste = backlog(admin, proje)
    assert len(liste) == once + 1
    assert yeni["id"] in [u["id"] for u in liste]


@pytest.mark.iz("US2", "AC3", "TS-US2-03", "negatif")
def test_US2_AC3_bos_baslikli_hikaye_reddedilir(admin, proje):
    """
    Given  PO olarak giriş yapmışım
    When   başlığı boş bir hikâye eklemeye çalışırım
    Then   yanıt 400 döner, 'subject' alanı için hata gelir ve backlog değişmez
    """
    once = len(backlog(admin, proje))
    r = admin.post("/userstories", json={"project": proje["id"], "subject": ""})
    assert r.status_code == 400
    assert "subject" in r.json()
    assert len(backlog(admin, proje)) == once


@pytest.mark.iz("US2", "AC4", "TS-US2-04", "negatif")
def test_US2_AC4_giris_yapmadan_hikaye_eklenemez(anonim, proje):
    """
    Given  giriş yapmamış (token'sız) bir ziyaretçiyim
    When   hikâye eklemeye çalışırım
    Then   yanıt 401 döner
    """
    r = anonim.post("/userstories", json={"project": proje["id"], "subject": "Yetkisiz"})
    assert r.status_code == 401
