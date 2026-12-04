# İzlenebilirlik Tablosu

Çalıştırma: 01.12.2026 09:00  
Hedef: http://localhost:9000

| Kullanıcı Hikâyesi | Kabul Kriteri | GWT Senaryosu | Tür | Otomatik Test | Sonuç |
|---|---|---|---|---|---|
| US1 | AC1 | TS-US1-01 | pozitif | `test_US1_AC1_dogru_bilgilerle_giris_token_doner` | GEÇTİ |
| US1 | AC2 | TS-US1-02 | negatif | `test_US1_AC2_yanlis_sifre_ile_giris_reddedilir` | GEÇTİ |
| US1 | AC2 | TS-US1-03 | negatif | `test_US1_AC2_kayitli_olmayan_kullanici_giris_yapamaz` | GEÇTİ |
| US1 | AC3 | TS-US1-04 | negatif | `test_US1_AC3_bos_alanlarla_giris_reddedilir` | GEÇTİ |
| US1 | AC4 | TS-US1-05 | pozitif | `test_US1_AC4_alinan_token_ile_korumali_kaynaga_erisilir` | GEÇTİ |
| US1 | AC4 | TS-US1-06 | negatif | `test_US1_AC4_gecersiz_token_ile_erisim_reddedilir` | GEÇTİ |
| US2 | AC1 | TS-US2-01 | pozitif | `test_US2_AC1_baslikli_hikaye_olusturulur` | GEÇTİ |
| US2 | AC2 | TS-US2-02 | pozitif | `test_US2_AC2_eklenen_hikaye_backlogda_listelenir` | GEÇTİ |
| US2 | AC3 | TS-US2-03 | negatif | `test_US2_AC3_bos_baslikli_hikaye_reddedilir` | GEÇTİ |
| US2 | AC4 | TS-US2-04 | negatif | `test_US2_AC4_giris_yapmadan_hikaye_eklenemez` | GEÇTİ |
| US3 | AC1 | TS-US3-01 | pozitif | `test_US3_AC1_durum_new_den_in_progress_e_gecer` | GEÇTİ |
| US3 | AC2 | TS-US3-02 | alternatif | `test_US3_AC2_done_durumuna_gelen_hikaye_kapanir` | GEÇTİ |
| US3 | AC3 | TS-US3-03 | negatif | `test_US3_AC3_gecersiz_durum_reddedilir` | GEÇTİ |
| US3 | AC4 | TS-US3-04 | negatif | `test_US3_AC4_version_olmadan_guncelleme_reddedilir` | GEÇTİ |
| US4 | AC1 | TS-US4-01 | pozitif | `test_US4_AC1_gecerli_tarihlerle_sprint_olusturulur` | GEÇTİ |
| US4 | AC2 | TS-US4-02 | negatif | `test_US4_AC2_bitisi_baslangictan_once_olan_sprint_reddedilir` | GEÇTİ |
| US4 | AC3 | TS-US4-03 | negatif | `test_US4_AC3_ayni_isimde_ikinci_sprint_reddedilir` | GEÇTİ |
| US4 | AC4 | TS-US4-04 | alternatif | `test_US4_AC4_backlogdaki_hikaye_sprinte_tasinir` | GEÇTİ |
| US5 | AC1 | TS-US5-01 | pozitif | `test_US5_AC1_gelistirici_hikayeye_gorev_ekler` | GEÇTİ |
| US5 | AC2 | TS-US5-02 | pozitif | `test_US5_AC2_hikayenin_gorevleri_listelenir` | GEÇTİ |
| US5 | AC3 | TS-US5-03 | negatif | `test_US5_AC3_bos_baslikli_gorev_reddedilir` | GEÇTİ |
| US6 | AC1 | TS-US6-01 | pozitif | `test_US6_AC1_paydas_hikayeleri_goruntuler` | GEÇTİ |
| US6 | AC2 | TS-US6-02 | negatif | `test_US6_AC2_paydas_hikaye_ekleyemez` | GEÇTİ |
| US6 | AC3 | TS-US6-03 | negatif | `test_US6_AC3_paydas_hikayeyi_degistiremez` | GEÇTİ |
| US6 | AC3 | TS-US6-04 | negatif | `test_US6_AC3_paydas_hikayeyi_silemez` | GEÇTİ |
| US6 | AC3 | TS-US6-05 | negatif | `test_US6_AC3_paydas_gorev_ekleyemez` | GEÇTİ |
| US6 | AC4 | TS-US6-06 | alternatif | `test_US6_AC4_paydas_hata_bildirebilir` | GEÇTİ |
| US7 | AC1 | TS-US7-01 | pozitif | `test_US7_AC1_uye_ozel_projeyi_gorur` | GEÇTİ |
| US7 | AC2 | TS-US7-02 | negatif | `test_US7_AC2_uye_olmayan_ozel_projeyi_goremez` | GEÇTİ |
| US7 | AC2 | TS-US7-03 | negatif | `test_US7_AC2_uye_olmayan_hikayeleri_goremez` | GEÇTİ |

**Toplam:** 30 test, 30 geçti, 0 geçmedi.
