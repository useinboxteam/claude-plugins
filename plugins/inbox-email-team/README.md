# INBOX Email Team (v0.6.0)

INBOX hesabı üzerinde çalışan e-posta pazarlama ekibi. Marketing ve Cold aynı pakette, ayrı akışlardır.

## Ekip
| Ajan | Görev | Ürün |
|---|---|---|
| inbox-analyst | Hesap, liste, geçmiş sonuçlar, gönderim zamanı. Yalnızca okur | İkisi |
| email-copywriter | Konu satırı ve metin | Marketing |
| email-designer | HTML | Marketing |
| cold-writer | Cold e-posta dizisi | Cold |
| email-reviewer | Bağımsız son kontrol. Düzenleme yapmaz | İkisi |

## Komutlar
| Komut | İş |
|---|---|
| `/inbox-email-team:setup` | Kurulum ve marka dosyası |
| `/inbox-email-team:account-check` | Gönderime hazır mıyız? |
| `/inbox-email-team:marketing-campaign` | Fikirden zamanlanmış gönderime kampanya |
| `/inbox-email-team:send-plan` | Geçmişe göre gün ve saat, takvim |
| `/inbox-email-team:email-html` | HTML oluşturma ve kontrol |
| `/inbox-email-team:marketing-report` | Kampanya raporu |
| `/inbox-email-team:cold-campaign` | Cold dizi kurulumu |
| `/inbox-email-team:cold-report` | Cold sonuçları |

Komut yazmak şart değil: "Cuma için indirim maili hazırla" demek yeterlidir.

## Müşteride kurulum
1. Müşterinin INBOX hesabında gönderici, alan adı kayıtları (SPF, DKIM, DMARC) ve marketing için kişi listesi hazır olmalı.
2. Plugin müşterinin Claude'una eklenir ve USEINBOX bağlantısına müşterinin INBOX hesabıyla giriş yapılır.
3. Müşteri için bir Claude Project açılır.
4. `setup` çalıştırılır; çıkan `inbox-brand.md` Project'e eklenir.
5. Test alıcılarına ilk e-posta gönderilir; isim etiketi ile INBOX'ın eklediği abonelikten çıkma ve web versiyon bağlantıları kontrol edilir.

## Güvenlik
- INBOX'a yazan veya e-posta gönderen her araçtan önce onay istenir.
- Hatalı HTML yüklenmeden önce otomatik olarak durdurulur. Bunun için `python3` gerekir.
- Ajanlar INBOX'ta değişiklik yapmaz; değişikliği ana sohbet, onaydan sonra yapar.
- Bu iki otomatik kontrol, hook desteği olmayan Claude ortamlarında çalışmaz. Orada aynı kurallar talimat olarak geçerlidir.

## Cold hakkında
- Kampanya aktif oluşur; plugin onu kişi eklemeden hemen duraklatır. Kişiler duraklatılmışken eklenir, gönderim ayrı bir onayla başlatılır.
- Cold e-postada üyelikten ayrılma bağlantısı yoktur. Her adımda "istemezseniz yanıt verin" anlamında bir cümle bulunur.
- Hayır diyen kişi onayla hesap genelinde engellenir. Engelleme, süren dizileri durdurmaz; kişi başka aktif dizideyse panelden çıkarılır.

## Marketing gönderimi
1. `check_campaign` alıcıları sayar, gönderici ve hesabı kontrol eder; hiçbir şey oluşturmaz.
2. Kullanıcı konu, gönderici, liste, alıcı sayısı ve zamanı tek ekranda görüp onaylar.
3. `create_campaign`, 10 dakika geçerli tek kullanımlık kodla kampanyayı zamanlar.

## Bilinen sınır
- Ad dahil tüm kişisel alanlar hesaba özeldir ve `get_custom_fields` ile okunur.
- Yüklenen bülten güncellenemez; değişiklikte yeni sürüm yüklenir.
- Kişi listesi INBOX panelinden yüklenir.
