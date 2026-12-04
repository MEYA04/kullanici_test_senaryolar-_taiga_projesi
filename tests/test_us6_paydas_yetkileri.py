"""
US6 – Bir paydaş (stakeholder) olarak projedeki hikâyeleri görmek ve hata bildirmek
      istiyorum, ancak planı değiştirememeliyim; böylece ilerlemeyi bozmadan takip ederim.
"""
import pytest


@pytest.mark.iz("US6", "AC1", "TS-US6-01", "pozitif")
def test_US6_AC1_paydas_hikayeleri_goruntuler(paydas, proje, hikaye):
    """
    Given  projede 'stakeholder' rolünde üyeyim ve backlog'da bir hikâye vardır
    When   backlog'u listelerim
    Then   yanıt 200 döner ve hikâye listede görünür
    """
    r = paydas.get("/userstories", params={"project": proje["id"]})
    assert r.status_code == 200
    assert hikaye["id"] in [u["id"] for u in r.json()]


@pytest.mark.iz("US6", "AC2", "TS-US6-02", "negatif")
def test_US6_AC2_paydas_hikaye_ekleyemez(paydas, proje):
    """
    Given  'stakeholder' rolündeyim
    When   yeni bir hikâye eklemeye çalışırım
    Then   yanıt 403 (yetkisiz) döner
    """
    r = paydas.post("/userstories", json={"project": proje["id"], "subject": "Paydaştan"})
    assert r.status_code == 403


@pytest.mark.iz("US6", "AC3", "TS-US6-03", "negatif")
def test_US6_AC3_paydas_hikayeyi_degistiremez(admin, paydas, hikaye):
    """
    Given  'stakeholder' rolündeyim ve bir hikâye vardır
    When   hikâyenin başlığını değiştirmeye çalışırım
    Then   yanıt 403 döner ve başlık değişmez
    """
    r = paydas.patch(f"/userstories/{hikaye['id']}", json={
        "subject": "Değiştirildi", "version": hikaye["version"],
    })
    assert r.status_code == 403
    assert admin.get(f"/userstories/{hikaye['id']}").json()["subject"] == hikaye["subject"]


@pytest.mark.iz("US6", "AC3", "TS-US6-04", "negatif")
def test_US6_AC3_paydas_hikayeyi_silemez(admin, paydas, hikaye):
    """
    Given  'stakeholder' rolündeyim ve bir hikâye vardır
    When   hikâyeyi silmeye çalışırım
    Then   yanıt 403 döner ve hikâye hâlâ mevcuttur
    """
    r = paydas.delete(f"/userstories/{hikaye['id']}")
    assert r.status_code == 403
    assert admin.get(f"/userstories/{hikaye['id']}").status_code == 200


@pytest.mark.iz("US6", "AC3", "TS-US6-05", "negatif")
def test_US6_AC3_paydas_gorev_ekleyemez(paydas, proje, hikaye):
    """
    Given  'stakeholder' rolündeyim
    When   bir hikâyeye görev eklemeye çalışırım
    Then   yanıt 403 döner
    """
    r = paydas.post("/tasks", json={
        "project": proje["id"], "user_story": hikaye["id"], "subject": "Paydaş görevi",
    })
    assert r.status_code == 403


@pytest.mark.iz("US6", "AC4", "TS-US6-06", "alternatif")
def test_US6_AC4_paydas_hata_bildirebilir(paydas, proje):
    """
    Given  'stakeholder' rolündeyim (hikâye ekleyemiyorum)
    When   alternatif yol olarak 'Giriş butonu çalışmıyor' başlıklı bir hata (issue) bildiririm
    Then   yanıt 201 döner ve hata kaydı oluşur
    """
    r = paydas.post("/issues", json={
        "project": proje["id"], "subject": "Giriş butonu çalışmıyor",
    })
    assert r.status_code == 201
    assert r.json()["subject"] == "Giriş butonu çalışmıyor"
