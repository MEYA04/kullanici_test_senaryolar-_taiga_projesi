# Kullanıcı Hikâyeleri, Kabul Kriterleri ve Test Senaryoları

**Test edilen uygulama:** Taiga (açık kaynak çevik proje yönetim aracı), taiga-docker ile yerelde çalıştırıldı.  
**Test yaklaşımı:** Kara kutu, REST API (`/api/v1`) üzerinden; pytest + requests.

## Roller ve ortak ön koşullar

| Rol | Kullanıcı | Projedeki rol | Açıklama |
|---|---|---|---|
| Proje sahibi / Product Owner | `admin` | Proje sahibi (yönetici) | Tüm yetkiler |
| Geliştirici | `gelistirici` | `back` | Hikâye, görev, sprint ekleyip düzenleyebilir |
| Paydaş | `paydas` | `stakeholder` | Görüntüler, yorum yapar, hata bildirir; plan değiştiremez |
| Dış kullanıcı | `yabanci` | Üye değil | Özel projeye erişmemeli |

**Ortak ön koşullar (her test oturumu için otomatik):** Taiga çalışıyor; yukarıdaki kullanıcılar kayıtlı; 
`admin` yeni bir **özel Scrum projesi** oluşturuyor, `gelistirici` ve `paydas` projeye üye ekleniyor. 
Hikâye ve sprint gerektiren testlerde, test başlamadan önce yeni bir hikâye/sprint oluşturuluyor (fixture). 
Oturum sonunda proje silinir, böylece testler tekrar tekrar çalıştırılabilir.

## US1

> Bir kullanıcı olarak sisteme kullanıcı adı ve şifremle giriş yapmak istiyorum, böylece yetkim olan projelere erişebilirim.

**Kabul kriterleri**

- AC1: Doğru kullanıcı adı/şifre ile giriş 200 döner ve bir auth_token verilir.
- AC2: Yanlış şifre veya kayıtlı olmayan kullanıcı ile giriş 401 döner, token verilmez.
- AC3: Kullanıcı adı/şifre boş gönderilirse 400 döner.
- AC4: Geçerli token korumalı kaynaklara erişim sağlar; geçersiz token 401 alır.

**Test senaryoları**

| Senaryo | Kriter | Tür | Given (ön koşul) | When (eylem / test verisi) | Then (beklenen sonuç) | pytest fonksiyonu |
|---|---|---|---|---|---|---|
| TS-US1-01 | AC1 | pozitif | sistemde 'admin' kullanıcısı kayıtlıdır | doğru kullanıcı adı ve şifre ile POST /auth isteği gönderilir | yanıt 200 döner ve gövdede boş olmayan bir auth_token bulunur | `test_US1_AC1_dogru_bilgilerle_giris_token_doner` |
| TS-US1-02 | AC2 | negatif | sistemde 'admin' kullanıcısı kayıtlıdır | yanlış şifre ile giriş denenir | yanıt 401 döner, hata kodu 'invalid_credentials' olur ve token verilmez | `test_US1_AC2_yanlis_sifre_ile_giris_reddedilir` |
| TS-US1-03 | AC2 | negatif | 'olmayan_kullanici' adında bir kullanıcı yoktur | bu kullanıcı adıyla giriş denenir | yanıt 401 döner | `test_US1_AC2_kayitli_olmayan_kullanici_giris_yapamaz` |
| TS-US1-04 | AC3 | negatif | giriş ekranındayım | kullanıcı adı ve şifre boş gönderilir | yanıt 400 (geçersiz istek) döner | `test_US1_AC3_bos_alanlarla_giris_reddedilir` |
| TS-US1-05 | AC4 | pozitif | admin başarıyla giriş yapıp token almıştır | bu token ile GET /users/me istenir | yanıt 200 döner ve kendi kullanıcı bilgileri gelir | `test_US1_AC4_alinan_token_ile_korumali_kaynaga_erisilir` |
| TS-US1-06 | AC4 | negatif | geçersiz bir token ('abc') vardır | bu token ile GET /users/me istenir | yanıt 401 döner | `test_US1_AC4_gecersiz_token_ile_erisim_reddedilir` |

## US2

> Bir Product Owner olarak backlog'a kullanıcı hikâyesi eklemek istiyorum, böylece ekip yapılacak işleri görebilir.

**Kabul kriterleri**

- AC1: Başlığı olan hikâye 201 ile oluşturulur, ref numarası alır, durumu 'New' olur.
- AC2: Eklenen hikâye backlog listesinde görünür (liste 1 artar).
- AC3: Başlık boşsa 400 döner, 'subject' hatası verilir, backlog değişmez.
- AC4: Giriş yapmamış kullanıcı hikâye ekleyemez (401).

**Test senaryoları**

| Senaryo | Kriter | Tür | Given (ön koşul) | When (eylem / test verisi) | Then (beklenen sonuç) | pytest fonksiyonu |
|---|---|---|---|---|---|---|
| TS-US2-01 | AC1 | pozitif | PO olarak giriş yapmışım ve projem açık | 'Kullanıcı şifresini sıfırlayabilmeli' başlıklı hikâye eklerim | yanıt 201 döner, hikâyeye bir ref numarası atanır ve durumu 'New' olur | `test_US2_AC1_baslikli_hikaye_olusturulur` |
| TS-US2-02 | AC2 | pozitif | backlog'da N hikâye vardır | yeni bir hikâye eklenir | backlog listesinde N+1 hikâye bulunur ve yeni hikâye listededir | `test_US2_AC2_eklenen_hikaye_backlogda_listelenir` |
| TS-US2-03 | AC3 | negatif | PO olarak giriş yapmışım | başlığı boş bir hikâye eklemeye çalışırım | yanıt 400 döner, 'subject' alanı için hata gelir ve backlog değişmez | `test_US2_AC3_bos_baslikli_hikaye_reddedilir` |
| TS-US2-04 | AC4 | negatif | giriş yapmamış (token'sız) bir ziyaretçiyim | hikâye eklemeye çalışırım | yanıt 401 döner | `test_US2_AC4_giris_yapmadan_hikaye_eklenemez` |

## US3

> Bir Product Owner olarak hikâyenin durumunu güncellemek istiyorum, böylece ekip işin hangi aşamada olduğunu takip edebilir.

**Kabul kriterleri**

- AC1: Durum 'New' → 'In progress' güncellenir (200), version 1 artar.
- AC2: 'Done' durumuna alınan hikâye kapalı (is_closed=True) olur.
- AC3: Var olmayan durum ID'si 400 ile reddedilir, durum değişmez.
- AC4: 'version' gönderilmeyen güncelleme 400 ile reddedilir.

**Test senaryoları**

| Senaryo | Kriter | Tür | Given (ön koşul) | When (eylem / test verisi) | Then (beklenen sonuç) | pytest fonksiyonu |
|---|---|---|---|---|---|---|
| TS-US3-01 | AC1 | pozitif | durumu 'New' olan bir hikâye vardır (version = v) | durumu 'In progress' olarak güncellenir | yanıt 200 döner, durum 'In progress' olur ve version v+1 olur | `test_US3_AC1_durum_new_den_in_progress_e_gecer` |
| TS-US3-02 | AC2 | alternatif | açık (is_closed = False) bir hikâye vardır | durumu doğrudan 'Done' yapılır (ara aşamalar atlanır) | yanıt 200 döner ve hikâye kapalı (is_closed = True) olarak işaretlenir | `test_US3_AC2_done_durumuna_gelen_hikaye_kapanir` |
| TS-US3-03 | AC3 | negatif | bir hikâye vardır | var olmayan bir durum ID'si (999999) ile güncelleme yapılır | yanıt 400 döner ve hikâyenin durumu değişmez | `test_US3_AC3_gecersiz_durum_reddedilir` |
| TS-US3-04 | AC4 | negatif | bir hikâye vardır | 'version' alanı gönderilmeden güncelleme yapılır | yanıt 400 döner (eşzamanlı düzenleme koruması) | `test_US3_AC4_version_olmadan_guncelleme_reddedilir` |

## US4

> Bir Product Owner olarak sprint oluşturup hikâyeleri sprinte atamak istiyorum, böylece iki haftalık çalışmayı planlayabilirim.

**Kabul kriterleri**

- AC1: Başlangıç < bitiş olan sprint 201 ile oluşturulur, tarihler doğru kaydedilir.
- AC2: Bitiş tarihi başlangıçtan önceyse 400 döner.
- AC3: Aynı projede aynı isimli ikinci sprint 400 ile reddedilir.
- AC4: Backlog'daki hikâye sprinte atanabilir ve sprintin listesinde görünür.

**Test senaryoları**

| Senaryo | Kriter | Tür | Given (ön koşul) | When (eylem / test verisi) | Then (beklenen sonuç) | pytest fonksiyonu |
|---|---|---|---|---|---|---|
| TS-US4-01 | AC1 | pozitif | PO olarak giriş yapmışım | başlangıcı bugün, bitişi 14 gün sonra olan 'Sprint A' oluştururum | yanıt 201 döner ve sprint tarihleri gönderdiğim gibi kaydedilir | `test_US4_AC1_gecerli_tarihlerle_sprint_olusturulur` |
| TS-US4-02 | AC2 | negatif | PO olarak giriş yapmışım | bitiş tarihi başlangıçtan önce olan bir sprint oluşturmaya çalışırım | yanıt 400 döner ve tarih hatası mesajı gelir | `test_US4_AC2_bitisi_baslangictan_once_olan_sprint_reddedilir` |
| TS-US4-03 | AC3 | negatif | projede 'Sprint X' adında bir sprint vardır | aynı adla ikinci bir sprint oluşturulmaya çalışılır | yanıt 400 döner ve 'name' alanı için hata gelir | `test_US4_AC3_ayni_isimde_ikinci_sprint_reddedilir` |
| TS-US4-04 | AC4 | alternatif | backlog'da sprinte atanmamış bir hikâye ve boş bir sprint vardır | hikâye sprinte atanır | yanıt 200 döner ve hikâye sprintin hikâye listesinde görünür | `test_US4_AC4_backlogdaki_hikaye_sprinte_tasinir` |

## US5

> Bir geliştirici olarak bir hikâyeye görev eklemek istiyorum, böylece işi küçük parçalara bölebilirim.

**Kabul kriterleri**

- AC1: Geliştirici bir hikâyeye görev ekleyebilir (201), görev hikâyeye bağlanır.
- AC2: Hikâyenin görevleri listelendiğinde eklenen görevler eksiksiz gelir.
- AC3: Başlığı boş görev 400 ile reddedilir.

**Test senaryoları**

| Senaryo | Kriter | Tür | Given (ön koşul) | When (eylem / test verisi) | Then (beklenen sonuç) | pytest fonksiyonu |
|---|---|---|---|---|---|---|
| TS-US5-01 | AC1 | pozitif | 'back' rolünde proje üyesi bir geliştiriciyim ve bir hikâye vardır | hikâyeye 'Veritabanı tablosunu oluştur' görevini eklerim | yanıt 201 döner ve görev o hikâyeye bağlı olur | `test_US5_AC1_gelistirici_hikayeye_gorev_ekler` |
| TS-US5-02 | AC2 | pozitif | bir hikâyeye 2 görev eklenmiştir | o hikâyenin görevleri listelenir | listede tam olarak bu 2 görev bulunur | `test_US5_AC2_hikayenin_gorevleri_listelenir` |
| TS-US5-03 | AC3 | negatif | geliştirici olarak giriş yapmışım | başlığı boş bir görev eklemeye çalışırım | yanıt 400 döner ve hikâyenin görev listesi boş kalır | `test_US5_AC3_bos_baslikli_gorev_reddedilir` |

## US6

> Bir paydaş (stakeholder) olarak projedeki hikâyeleri görmek ve hata bildirmek istiyorum, ancak planı değiştirememeliyim; böylece ilerlemeyi bozmadan takip ederim.

**Kabul kriterleri**

- AC1: Paydaş backlog'daki hikâyeleri görüntüleyebilir (200).
- AC2: Paydaş hikâye ekleyemez (403).
- AC3: Paydaş hikâyeyi değiştiremez, silemez, görev ekleyemez (403) ve veri değişmez.
- AC4: Paydaş hata (issue) bildirebilir (201).

**Test senaryoları**

| Senaryo | Kriter | Tür | Given (ön koşul) | When (eylem / test verisi) | Then (beklenen sonuç) | pytest fonksiyonu |
|---|---|---|---|---|---|---|
| TS-US6-01 | AC1 | pozitif | projede 'stakeholder' rolünde üyeyim ve backlog'da bir hikâye vardır | backlog'u listelerim | yanıt 200 döner ve hikâye listede görünür | `test_US6_AC1_paydas_hikayeleri_goruntuler` |
| TS-US6-02 | AC2 | negatif | 'stakeholder' rolündeyim | yeni bir hikâye eklemeye çalışırım | yanıt 403 (yetkisiz) döner | `test_US6_AC2_paydas_hikaye_ekleyemez` |
| TS-US6-03 | AC3 | negatif | 'stakeholder' rolündeyim ve bir hikâye vardır | hikâyenin başlığını değiştirmeye çalışırım | yanıt 403 döner ve başlık değişmez | `test_US6_AC3_paydas_hikayeyi_degistiremez` |
| TS-US6-04 | AC3 | negatif | 'stakeholder' rolündeyim ve bir hikâye vardır | hikâyeyi silmeye çalışırım | yanıt 403 döner ve hikâye hâlâ mevcuttur | `test_US6_AC3_paydas_hikayeyi_silemez` |
| TS-US6-05 | AC3 | negatif | 'stakeholder' rolündeyim | bir hikâyeye görev eklemeye çalışırım | yanıt 403 döner | `test_US6_AC3_paydas_gorev_ekleyemez` |
| TS-US6-06 | AC4 | alternatif | 'stakeholder' rolündeyim (hikâye ekleyemiyorum) | alternatif yol olarak 'Giriş butonu çalışmıyor' başlıklı bir hata (issue) bildiririm | yanıt 201 döner ve hata kaydı oluşur | `test_US6_AC4_paydas_hata_bildirebilir` |

## US7

> Bir proje sahibi olarak özel projemin yalnızca üyeler tarafından görülmesini istiyorum, böylece proje bilgileri dışarı sızmaz.

**Kabul kriterleri**

- AC1: Proje üyesi özel projeyi görüntüleyebilir (200).
- AC2: Üye olmayan kullanıcı özel projeyi ve hikâyelerini göremez (403 / boş liste).

**Test senaryoları**

| Senaryo | Kriter | Tür | Given (ön koşul) | When (eylem / test verisi) | Then (beklenen sonuç) | pytest fonksiyonu |
|---|---|---|---|---|---|---|
| TS-US7-01 | AC1 | pozitif | özel bir proje vardır ve ben bu projenin üyesiyim | projenin detayını açarım | yanıt 200 döner | `test_US7_AC1_uye_ozel_projeyi_gorur` |
| TS-US7-02 | AC2 | negatif | özel bir proje vardır ve ben bu projenin üyesi değilim | projenin detayını açmaya çalışırım | yanıt 403 döner | `test_US7_AC2_uye_olmayan_ozel_projeyi_goremez` |
| TS-US7-03 | AC2 | negatif | özel projede bir hikâye vardır ve ben üye değilim | hikâyeyi doğrudan ID'si ile açmaya çalışırım | yanıt 403 döner; ve projenin hikâye listesini istediğimde boş liste döner | `test_US7_AC2_uye_olmayan_hikayeleri_goremez` |
