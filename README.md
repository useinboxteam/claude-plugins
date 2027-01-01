# INBOX Claude Plugins

INBOX (useinbox.com) için Claude plugin'leri.

| Plugin | Ne yapar |
|---|---|
| [inbox-email-team](plugins/inbox-email-team) | INBOX üzerinde çalışan e-posta pazarlama ekibi |

## Kurulum

1. Claude'da **Customize > Plugins** sayfasını açın.
2. **Add > Add marketplace** seçin ve bu deponun adresini girin.
3. **inbox-email-team** plugin'ini ekleyin.
4. Plugin'in **Connectors** sekmesinden USEINBOX'ı ekleyip kendi INBOX hesabınızla giriş yapın.
5. Masaüstü uygulamasında, Cowork'te `/inbox-email-team:setup` çalıştırın.

Ajanlar ve otomatik güvenlik kontrolleri yalnızca Cowork'te ve Claude Code'da çalışır.

## Yeni sürüm yayınlama (INBOX ekibi)

1. Değişikliği `plugins/inbox-email-team` içinde yapın.
2. `plugins/inbox-email-team/.claude-plugin/plugin.json` içindeki `version` değerini artırın.
3. `claude plugin validate .` çalıştırın.
4. Varsayılan dala gönderin.

Bu depoya müşteri verisi, marka dosyası, token veya şifre koymayın.
