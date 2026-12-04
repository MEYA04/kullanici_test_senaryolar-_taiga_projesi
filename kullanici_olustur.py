# Taiga'da test kullanıcılarını oluşturur (gelistirici, paydas, yabanci).
# taiga-docker klasöründe şu komutla çalıştırılır (README'ye bakın):
#   docker compose -f docker-compose.yml -f docker-compose-inits.yml run --rm -T taiga-manage shell < kullanici_olustur.py
from taiga.users.models import User

SIFRE = "Test1234!"
for ad in ("gelistirici", "paydas", "yabanci"):
    u, _ = User.objects.get_or_create(
        username=ad, defaults={"email": f"{ad}@test.com", "full_name": ad.capitalize()}
    )
    u.set_password(SIFRE)
    u.is_active = True
    u.save()
    print("hazir:", ad)
