"""
US3 – Bir Product Owner olarak hikâyenin durumunu güncellemek istiyorum,
      böylece ekip işin hangi aşamada olduğunu takip edebilir.
"""
import pytest


@pytest.mark.iz("US3", "AC1", "TS-US3-01", "pozitif")
def test_US3_AC1_durum_new_den_in_progress_e_gecer(admin, proje, hikaye):
    """
    Given  durumu 'New' olan bir hikâye vardır (version = v)
    When   durumu 'In progress' olarak güncellenir
    Then   yanıt 200 döner, durum 'In progress' olur ve version v+1 olur
    """
    durumlar = proje["us_durumlari"]
    assert hikaye["status"] == durumlar["new"]
    r = admin.patch(f"/userstories/{hikaye['id']}", json={
        "status": durumlar["in-progress"], "version": hikaye["version"],
    })
    assert r.status_code == 200
    assert r.json()["status"] == durumlar["in-progress"]
    assert r.json()["version"] == hikaye["version"] + 1


@pytest.mark.iz("US3", "AC2", "TS-US3-02", "alternatif")
def test_US3_AC2_done_durumuna_gelen_hikaye_kapanir(admin, proje, hikaye):
    """
    Given  açık (is_closed = False) bir hikâye vardır
    When   durumu doğrudan 'Done' yapılır (ara aşamalar atlanır)
    Then   yanıt 200 döner ve hikâye kapalı (is_closed = True) olarak işaretlenir
    """
    assert hikaye["is_closed"] is False
    r = admin.patch(f"/userstories/{hikaye['id']}", json={
        "status": proje["us_durumlari"]["done"], "version": hikaye["version"],
    })
    assert r.status_code == 200
    assert r.json()["is_closed"] is True


@pytest.mark.iz("US3", "AC3", "TS-US3-03", "negatif")
def test_US3_AC3_gecersiz_durum_reddedilir(admin, hikaye):
    """
    Given  bir hikâye vardır
    When   var olmayan bir durum ID'si (999999) ile güncelleme yapılır
    Then   yanıt 400 döner ve hikâyenin durumu değişmez
    """
    r = admin.patch(f"/userstories/{hikaye['id']}", json={
        "status": 999999, "version": hikaye["version"],
    })
    assert r.status_code == 400
    assert "status" in r.json()
    guncel = admin.get(f"/userstories/{hikaye['id']}").json()
    assert guncel["status"] == hikaye["status"]


@pytest.mark.iz("US3", "AC4", "TS-US3-04", "negatif")
def test_US3_AC4_version_olmadan_guncelleme_reddedilir(admin, proje, hikaye):
    """
    Given  bir hikâye vardır
    When   'version' alanı gönderilmeden güncelleme yapılır
    Then   yanıt 400 döner (eşzamanlı düzenleme koruması)
    """
    r = admin.patch(f"/userstories/{hikaye['id']}", json={
        "status": proje["us_durumlari"]["ready"],
    })
    assert r.status_code == 400
    assert "version" in r.json()
