"""
US5 – Bir geliştirici olarak bir hikâyeye görev eklemek istiyorum,
      böylece işi küçük parçalara bölebilirim.
"""
import pytest


@pytest.mark.iz("US5", "AC1", "TS-US5-01", "pozitif")
def test_US5_AC1_gelistirici_hikayeye_gorev_ekler(gelistirici, proje, hikaye):
    """
    Given  'back' rolünde proje üyesi bir geliştiriciyim ve bir hikâye vardır
    When   hikâyeye 'Veritabanı tablosunu oluştur' görevini eklerim
    Then   yanıt 201 döner ve görev o hikâyeye bağlı olur
    """
    r = gelistirici.post("/tasks", json={
        "project": proje["id"], "user_story": hikaye["id"],
        "subject": "Veritabanı tablosunu oluştur",
    })
    assert r.status_code == 201
    assert r.json()["user_story"] == hikaye["id"]


@pytest.mark.iz("US5", "AC2", "TS-US5-02", "pozitif")
def test_US5_AC2_hikayenin_gorevleri_listelenir(gelistirici, proje, hikaye):
    """
    Given  bir hikâyeye 2 görev eklenmiştir
    When   o hikâyenin görevleri listelenir
    Then   listede tam olarak bu 2 görev bulunur
    """
    for ad in ("Görev 1", "Görev 2"):
        gelistirici.post("/tasks", json={
            "project": proje["id"], "user_story": hikaye["id"], "subject": ad,
        })
    r = gelistirici.get("/tasks", params={"user_story": hikaye["id"]})
    assert r.status_code == 200
    assert sorted(t["subject"] for t in r.json()) == ["Görev 1", "Görev 2"]


@pytest.mark.iz("US5", "AC3", "TS-US5-03", "negatif")
def test_US5_AC3_bos_baslikli_gorev_reddedilir(gelistirici, proje, hikaye):
    """
    Given  geliştirici olarak giriş yapmışım
    When   başlığı boş bir görev eklemeye çalışırım
    Then   yanıt 400 döner ve hikâyenin görev listesi boş kalır
    """
    r = gelistirici.post("/tasks", json={
        "project": proje["id"], "user_story": hikaye["id"], "subject": "",
    })
    assert r.status_code == 400
    assert gelistirici.get("/tasks", params={"user_story": hikaye["id"]}).json() == []
