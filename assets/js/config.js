/* Payidar Events — site ayarları
   Boş bırakılan alanlar devre dışı kalır; site yine çalışır. */
window.PAYIDAR = {
  marka: "Payidar Events",
  kurulus: 2018,
  telefon: "+905455647484",
  telefonGorunen: "+90 545 564 74 84",
  whatsapp: "905455647484",
  eposta: "",                       // ör. bilgi@payidarevent.com.tr (açılınca yazın)
  adres: "Doğukent, Mimar Sinan Blv. Elma Koru Altı, 63320 Karaköprü / Şanlıurfa",
  haritaLink: "https://maps.google.com/maps?cid=17706706511988420570",

  /* Google Analytics 4 ve Google Ads — hesaplar açılınca doldurun */
  ga4Id: "",                        // ör. G-XXXXXXXXXX
  adsId: "",                        // ör. AW-123456789
  adsDonusum: {                     // Google Ads > Dönüşümler > etiket (label)
    form: "",                       // form gönderimi
    whatsapp: "",                   // WhatsApp tıklaması
    telefon: ""                     // telefon tıklaması
  },

  /* Supabase — referans blogu, kullanıcı girişi ve talep kayıtları için
     Kurulum: kaynak/KURULUM.md */
  supabaseUrl: "",                  // ör. https://abcd1234.supabase.co
  supabaseAnonKey: ""               // Project Settings > API > anon public key
};
