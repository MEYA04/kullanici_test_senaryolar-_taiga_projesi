"""
US7 – Bir proje sahibi olarak özel projemin yalnızca üyeler tarafından görülmesini
      istiyorum, böylece proje bilgileri dışarı sızmaz.
"""
import pytest


@pytest.mark.iz("US7", "AC1", "TS-US7-01", "pozitif")
def test_US7_AC1_uye_ozel_projeyi_gorur(gelistirici, proje):
    """
    Given  özel bir proje vardır ve ben bu projenin üyesiyim
    When   projenin detayını açarım
    Then   yanıt 200 döner
    """
    assert gelistirici.get(f"/projects/{proje['id']}").status_code == 200


@pytest.mark.iz("US7", "AC2", "TS-US7-02", "negatif")
def test_US7_AC2_uye_olmayan_ozel_projeyi_goremez(yabanci, proje):
    """
    Given  özel bir proje vardır ve ben bu projenin üyesi değilim
    When   projenin detayını açmaya çalışırım
    Then   yanıt 403 döner
    """
    assert yabanci.get(f"/projects/{proje['id']}").status_code == 403


@pytest.mark.iz("US7", "AC2", "TS-US7-03", "negatif")
def test_US7_AC2_uye_olmayan_hikayeleri_goremez(yabanci, proje, hikaye):
    """
    Given  özel projede bir hikâye vardır ve ben üye değilim
    When   hikâyeyi doğrudan ID'si ile açmaya çalışırım
    Then   yanıt 403 döner
    And    projenin hikâye listesini istediğimde boş liste döner
    """
    assert yabanci.get(f"/userstories/{hikaye['id']}").status_code == 403
    r = yabanci.get("/userstories", params={"project": proje["id"]})
    assert r.status_code == 200
    assert r.json() == []
