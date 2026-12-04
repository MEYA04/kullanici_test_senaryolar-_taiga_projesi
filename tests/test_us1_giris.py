"""
US1 – Bir kullanıcı olarak sisteme kullanıcı adı ve şifremle giriş yapmak istiyorum,
      böylece yetkim olan projelere erişebilirim.
"""
import pytest

from conftest import ADMIN_PASS, ADMIN_USER, TaigaClient, giris_yap


@pytest.mark.iz("US1", "AC1", "TS-US1-01", "pozitif")
def test_US1_AC1_dogru_bilgilerle_giris_token_doner():
    """
    Given  sistemde 'admin' kullanıcısı kayıtlıdır
    When   doğru kullanıcı adı ve şifre ile POST /auth isteği gönderilir
    Then   yanıt 200 döner ve gövdede boş olmayan bir auth_token bulunur
    """
    r = giris_yap(ADMIN_USER, ADMIN_PASS)
    assert r.status_code == 200
    govde = r.json()
    assert govde["username"] == ADMIN_USER
    assert govde.get("auth_token")


@pytest.mark.iz("US1", "AC2", "TS-US1-02", "negatif")
def test_US1_AC2_yanlis_sifre_ile_giris_reddedilir():
    """
    Given  sistemde 'admin' kullanıcısı kayıtlıdır
    When   yanlış şifre ile giriş denenir
    Then   yanıt 401 döner, hata kodu 'invalid_credentials' olur ve token verilmez
    """
    r = giris_yap(ADMIN_USER, "yanlis-sifre-123")
    assert r.status_code == 401
    assert r.json()["code"] == "invalid_credentials"
    assert "auth_token" not in r.json()


@pytest.mark.iz("US1", "AC2", "TS-US1-03", "negatif")
def test_US1_AC2_kayitli_olmayan_kullanici_giris_yapamaz():
    """
    Given  'olmayan_kullanici' adında bir kullanıcı yoktur
    When   bu kullanıcı adıyla giriş denenir
    Then   yanıt 401 döner
    """
    r = giris_yap("olmayan_kullanici_xyz", "herhangi")
    assert r.status_code == 401


@pytest.mark.iz("US1", "AC3", "TS-US1-04", "negatif")
def test_US1_AC3_bos_alanlarla_giris_reddedilir():
    """
    Given  giriş ekranındayım
    When   kullanıcı adı ve şifre boş gönderilir
    Then   yanıt 400 (geçersiz istek) döner
    """
    r = giris_yap("", "")
    assert r.status_code == 400


@pytest.mark.iz("US1", "AC4", "TS-US1-05", "pozitif")
def test_US1_AC4_alinan_token_ile_korumali_kaynaga_erisilir():
    """
    Given  admin başarıyla giriş yapıp token almıştır
    When   bu token ile GET /users/me istenir
    Then   yanıt 200 döner ve kendi kullanıcı bilgileri gelir
    """
    token = giris_yap(ADMIN_USER, ADMIN_PASS).json()["auth_token"]
    r = TaigaClient(token).get("/users/me")
    assert r.status_code == 200
    assert r.json()["username"] == ADMIN_USER


@pytest.mark.iz("US1", "AC4", "TS-US1-06", "negatif")
def test_US1_AC4_gecersiz_token_ile_erisim_reddedilir():
    """
    Given  geçersiz bir token ('abc') vardır
    When   bu token ile GET /users/me istenir
    Then   yanıt 401 döner
    """
    r = TaigaClient("abc").get("/users/me")
    assert r.status_code == 401
