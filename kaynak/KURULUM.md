# Payidar Events — kurulum ve bakım

Site statik (GitHub Pages). Sayfalar `kaynak/build.py` ile üretilir; metinler `kaynak/icerik.py`, formlar ve menü `kaynak/parcalar.py` içindedir.

```
python3 kaynak/build.py        # tüm sayfaları, sitemap.xml ve robots.txt'yi yeniden üretir
```

## 1. Formlar, referans blogu ve ekip girişi (Supabase, ücretsiz)

Supabase kurulmadan da site çalışır: formlar talebi WhatsApp'ta hazır mesaj olarak açar. Kurulunca talepler veritabanına kaydedilir, ekip paneli ve referans blogu açılır.

1. supabase.com'da ücretsiz hesap açın, **New project** (bölge: Frankfurt / eu-central-1).
2. **SQL Editor → New query**: `kaynak/supabase-kurulum.sql` dosyasının tamamını yapıştırıp **Run**.
3. **Authentication → Sign In / Providers → Email**: "Allow new users to sign up" **kapalı** olsun (hesapları yalnızca siz açarsınız).
4. **Authentication → URL Configuration**: Site URL `https://payidarevent.com.tr`, Redirect URLs'e `https://payidarevent.com.tr/events/giris/` ekleyin.
5. **Authentication → Users → Add user**: kendinizi ve ekip arkadaşlarınızı ekleyin (e-posta + şifre).
6. SQL dosyasının en altındaki `update ... rol = 'admin'` satırını kendi e-postanızla çalıştırın.
7. **Project Settings → API**: `Project URL` ve `anon public` anahtarını `assets/js/config.js` içindeki `supabaseUrl` ve `supabaseAnonKey` alanlarına yazın.

Roller:
- **admin**: paylaşımı doğrudan yayınlar, onay bekleyenleri yönetir, tüm form taleplerini görür ve durumlarını günceller (yeni → arandı → teklif verildi → kazanıldı / kaybedildi), CSV alır.
- **editor**: çalışma paylaşır; paylaşım admin onayından sonra yayınlanır.

Panel adresi: `https://payidarevent.com.tr/events/giris/` (arama motorlarına kapalı).

## 2. Google Analytics 4 ve Google Ads

1. GA4 mülkü ve Google Ads hesabı açın.
2. `assets/js/config.js` → `ga4Id` (G-…) ve `adsId` (AW-…) alanlarını doldurun.
3. Google Ads → Hedefler → Dönüşümler'de üç dönüşüm oluşturun: **Form gönderimi**, **WhatsApp tıklaması**, **Telefon tıklaması**. Her birinin etiketini (label) `adsDonusum` içine yazın.
4. Etiketler, ziyaretçi çerez onayı verdikten sonra çerez yazar (Consent Mode v2).
5. GA4'te `generate_lead`, `click_whatsapp`, `click_to_call` olaylarını "Önemli etkinlik" olarak işaretleyin.
6. Reklam bağlantılarına `utm_source/utm_medium/utm_campaign` ekleyin; formlar bu bilgiyi ve `gclid`'i talebe kaydeder.

## 3. Google Search Console ve İşletme Profili

1. Search Console'da `payidarevent.com.tr` alan adını doğrulayın (METUnic DNS'e TXT kaydı).
2. **Site haritaları** → `sitemap.xml` gönderin.
3. Google İşletme Profili'nde web sitesi alanına `https://payidarevent.com.tr/events/` yazın.

## 4. Görseller

- Hizmet kutuları için görseli `assets/img/hizmet/<sayfa-adi>.webp` (ya da .jpg) olarak koyup `python3 kaynak/build.py` çalıştırın; çizim yer tutucusu otomatik olarak görselle değişir. Sayfa adları `kaynak/icerik.py` içindeki `slug` alanlarıdır.
- Sosyal medya paylaşım görseli: `assets/img/og-events.jpg` (1200×630).
- Logo gelince: `assets/img/favicon.svg` ve menüdeki "P" işareti (`parcalar.py` → `mark`) değiştirilir.

## 5. Yayın öncesi kontrol

- KVKK metni bir taslaktır; hukuki danışmanınızla gözden geçirin.
- Fiyat yazılmadı; teklifler formdan gelir.
