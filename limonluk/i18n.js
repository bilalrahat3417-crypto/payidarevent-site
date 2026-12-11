/* Payidar Limonluk — dil seçimi (Türkçe ana dil · English · العربية)
   Sayfadaki Türkçe metinler anahtar olarak kullanılır; seçilen dilde karşılığı varsa o gösterilir.
   Arapça seçilince sayfa sağdan sola (RTL) döner ve Arapça yazı tipleri yüklenir. Seçim tarayıcıda hatırlanır. */
(function () {
  var SEL = 'h1,h2,h3,h4,p,li,figcaption,.kicker,.links a,.btn,.chips span,.tags span,.plate b,.plate span,.row span,.row b,.ticker .trow span,.notice,.hero-note,.legal span,.tag b,.tag span,.steps .pill,.badge-round b,.fact span';
  var KEY = 'payidar-dil';

  // [English, العربية]
  var T = {
    "© 2026 Payidar Limonluk · Görseller temsilidir.": ["© 2026 Payidar Limonluk · Images are for illustration.", "© 2026 Payidar Limonluk · الصور للتوضيح فقط."],
        "Her gün 10:00–22:00": ["Every day 10:00–22:00", "يوميًا 10:00–22:00"],
    "Hikâyemiz": ["Our story", "قصتنا"],
    "Lezzetler": ["Treats", "الحلويات"],
    "Mekân": ["The place", "المكان"],
    "Ziyaret": ["Visit", "زورونا"],
    "Limonata": ["Lemonade", "الليموناضة"],
    "Menüyü aç": ["Open menu", "افتح القائمة"],
    "Şanlıurfa · Çok yakında": ["Şanlıurfa · Opening soon", "شانلي أورفا · قريبًا"],
    "<i></i>Şanlıurfa'da çok yakında<i></i>": ["<i></i>Opening soon in Şanlıurfa<i></i>", "<i></i>قريبًا في شانلي أورفا<i></i>"],
    "Limon ve tatlı evi": ["A house of lemons and sweets", "بيت الليمون والحلويات"],
    "Kendine özgü bir mekânda <em class=\"s\">tatlı</em> bir mola.": ["A <em class=\"s\">sweet</em> break in a place like no other.", "استراحة <em class=\"s\">حلوة</em> في مكان لا يشبه غيره."],
    "Kireç beyazı duvarlar, kobalt mavisi kapılar, sarı ferforje sandalyeler ve buz gibi limonata. Akdeniz avlusunun ferahlığı Urfa'nın misafirperverliğiyle buluşuyor.": ["Lime-washed walls, cobalt blue doors, yellow wrought-iron chairs and ice-cold lemonade. The freshness of a Mediterranean courtyard meets the hospitality of Urfa.", "جدران مطلية بالجير، وأبواب بلون الأزرق الكوبالتي، وكراسٍ صفراء من الحديد المشغول، وليموناضة مثلّجة. نضارة الفناء المتوسطي تلتقي بكرم ضيافة أورفا."],
    "Cheesecake'ler, sufleler, özel kahveler ve buz gibi limonata. Baştan sona kendi tasarımımızla hazırlanmış bir mekânda, Urfa misafirperverliğiyle.": ["Cheesecakes, soufflés, specialty coffees and ice-cold lemonade, served with Urfa hospitality in a place we designed from scratch.", "تشيز كيك وسوفليه وقهوة مختصة وليموناضة مثلّجة، مع كرم ضيافة أورفا في مكان صمّمناه بالكامل بأنفسنا."],
    "El boyaması damalar, limonlu duvar kâğıtları, çiçekli fincanlar ve buz gibi limonata. Payidar Limonluk; neşesi, rengi ve özeniyle Şanlıurfa'nın yeni tatlı durağı.": ["Hand-painted checks, lemon wallpapers, floral teacups and ice-cold lemonade. With its joy, colour and care, Payidar Limonluk is Şanlıurfa's new sweet stop.", "مربعات مرسومة باليد، وورق جدران بالليمون، وفناجين مزهّرة، وليموناضة مثلّجة. بايدار ليمونلوك، ببهجته وألوانه وعنايته، هو المحطة الحلوة الجديدة في شانلي أورفا."],
    "Kireç beyazı duvarlar, boyalı ahşap pencereler, el boyaması damalar ve buz gibi limonata. Payidar Limonluk; Akdeniz'in ferahlığını neşeli desenlerle buluşturan Şanlıurfa'nın yeni tatlı durağı.": ["Lime-washed walls, painted wooden windows, hand-painted checks and ice-cold lemonade. Payidar Limonluk brings Mediterranean freshness together with joyful patterns — Şanlıurfa's new sweet stop.", "جدران مطلية بالجير، ونوافذ خشبية ملوّنة، ومربعات مرسومة باليد، وليموناضة مثلّجة. بايدار ليمونلوك يجمع نضارة المتوسط بالنقوش المبهجة، ليكون المحطة الحلوة الجديدة في شانلي أورفا."],
    "Menüyü keşfet →": ["Explore the menu →", "اكتشف القائمة ←"],
    "Mekânı gezin": ["Tour the place", "تجوّل في المكان"],
    "Lezzetlere göz at": ["See the treats", "تصفّح الحلويات"],
    "Konsept görsel": ["Concept visual", "صورة تصوّرية"],
    "<em class=\"s\">Limondan</em> ilham alan bir mekân.": ["A place inspired by <em class=\"s\">lemons.</em>", "مكان مستوحى من <em class=\"s\">الليمون.</em>"],
    "Desen desen, renk renk bir <em class=\"s\">limon</em> evi.": ["A <em class=\"s\">lemon</em> house full of patterns and colour.", "بيت <em class=\"s\">ليمون</em> مليء بالنقوش والألوان."],
    "Akdeniz avlusunda <em class=\"s\">desen desen</em> bir limon evi.": ["A lemon house <em class=\"s\">full of patterns</em> in a Mediterranean courtyard.", "بيت ليمون <em class=\"s\">مليء بالنقوش</em> في فناء متوسطي."],
    "Amalfi'nin limon bahçelerinden ilham aldık: el boyaması majolika çiniler, kireç sıvalı duvarlar, kobalt mavisi ahşap kapılar ve dallarda sararan limonlar. Payidar Limonluk, şehrin ortasında nefes alacağınız; her ziyarette aynı özeni, aynı lezzeti bulacağınız bir mola noktası.": ["We were inspired by the lemon groves of Amalfi: hand-painted majolica tiles, lime-plastered walls, cobalt blue wooden doors and lemons ripening on the branch. Payidar Limonluk is a place to breathe in the heart of the city — with the same care and the same taste on every visit.", "استلهمنا من بساتين الليمون في أمالفي: بلاط الماجوليكا المرسوم باليد، والجدران المطلية بالجير، والأبواب الخشبية الزرقاء، والليمون الذي ينضج على الأغصان. بايدار ليمونلوك مكان تتنفّس فيه وسط المدينة، وتجد فيه العناية نفسها والمذاق نفسه في كل زيارة."],
    "Akdeniz'in limon bahçelerinden ilham aldık ve mekânımızı baştan sona kendimiz tasarladık. Payidar Limonluk, şehrin ortasında nefes alacağınız; her ziyarette aynı özeni, aynı lezzeti bulacağınız bir mola noktası.": ["We took our inspiration from Mediterranean lemon gardens and designed our place entirely ourselves. Payidar Limonluk is a stop in the middle of the city where you can catch your breath and find the same care and the same taste on every visit.", "استلهمنا من بساتين الليمون المتوسطية وصمّمنا مكاننا بالكامل بأنفسنا. بايدار ليمونلوك محطة في قلب المدينة تلتقط فيها أنفاسك وتجد العناية نفسها والطعم نفسه في كل زيارة."],
    "Limonun ferahlığını el boyaması damalarla, çiçekli porselenlerle ve neşeli renklerle buluşturduk. Payidar Limonluk'ta her tabak, her fincan ve her dilim aynı özenle hazırlanıyor; her ziyarette aynı lezzeti, aynı sıcaklığı bulacaksınız.": ["We paired the freshness of lemons with hand-painted checks, floral porcelain and joyful colours. At Payidar Limonluk every plate, every cup and every slice is prepared with the same care — the same taste and warmth on every visit.", "جمعنا نضارة الليمون بالمربعات المرسومة باليد والخزف المزهّر والألوان المبهجة. في بايدار ليمونلوك يُحضَّر كل طبق وكل فنجان وكل قطعة بالعناية نفسها، لتجد المذاق نفسه والدفء نفسه في كل زيارة."],
    "Amalfi'nin limon bahçelerinden ve el boyaması porselenlerin neşesinden ilham aldık: kireç sıvalı duvarlar, boyalı ahşap pencereler, majolika çiniler, dama desenli demlikler ve çiçekli fincanlar. Payidar Limonluk'ta her tabak ve her dilim aynı özenle hazırlanıyor.": ["We were inspired by the lemon groves of Amalfi and the joy of hand-painted porcelain: lime-plastered walls, painted wooden windows, majolica tiles, checked teapots and floral teacups. At Payidar Limonluk every plate and every slice is prepared with the same care.", "استلهمنا من بساتين الليمون في أمالفي ومن بهجة الخزف المرسوم باليد: جدران مطلية بالجير، ونوافذ خشبية ملوّنة، وبلاط الماجوليكا، وأباريق شاي بالمربعات، وفناجين مزهّرة. في بايدار ليمونلوك يُحضَّر كل طبق وكل قطعة بالعناية نفسها."],
    "Seçkin lezzetler": ["Select treats", "حلويات مختارة"],
    "Her ürün aynı standartta ve aynı sunumla masanızda.": ["Every item reaches your table to the same standard and presentation.", "يصل كل صنف إلى طاولتك بالمعيار نفسه والتقديم نفسه."],
    "Çocuk oyun alanı ve mescit": ["Kids' play area and prayer room", "منطقة ألعاب للأطفال ومصلى"],
    "Çocuklara özel oyun alanı ve mescidiyle ailece rahat bir mola.": ["A relaxed family break with a dedicated play area for children and a prayer room.", "استراحة عائلية مريحة مع منطقة ألعاب خاصة بالأطفال ومصلى."],
    "Sıcak ağırlama": ["Warm welcome", "ضيافة دافئة"],
    "Urfa misafirperverliği, kurumsal bir özenle.": ["Urfa hospitality, delivered with professional care.", "كرم ضيافة أورفا، بعناية احترافية."],
    "Renkli sofralar": ["Colourful tables", "موائد ملوّنة"],
    "Dama desenli porselenler, çiçekli fincanlar, limonlu masalar.": ["Checked porcelain, floral teacups, lemon-dressed tables.", "خزف بالمربعات، وفناجين مزهّرة، وموائد مزيّنة بالليمون."],
    "Bugün ne <em class=\"s\">tatlansak?</em>": ["What <em class=\"s\">sweet</em> shall we have today?", "ماذا <em class=\"s\">نتحلّى</em> اليوم؟"],
    "Cheesecake'lerden suflelere, makaronlardan buz gibi içeceklere; her biri özenle seçilmiş 23 lezzet.": ["From cheesecakes to soufflés, from macarons to ice-cold drinks — 23 carefully selected treats.", "من التشيز كيك إلى السوفليه، ومن الماكرون إلى المشروبات المثلّجة: ٢٣ صنفًا مختارًا بعناية."],
    "Cheesecake'lerden suflelere, Türk kahvesinden özel kahvelere, makaronlardan buz gibi içeceklere; her biri özenle seçilmiş 43 lezzet.": ["From cheesecakes to soufflés, from Turkish coffee to specialty coffees, from macarons to ice-cold drinks — 43 carefully selected treats.", "من التشيز كيك إلى السوفليه، ومن القهوة التركية إلى القهوة المميزة، ومن الماكرون إلى المشروبات المثلّجة؛ ٤٣ صنفًا مختارًا بعناية."],
    "Türk Kahveleri": ["Turkish Coffees", "القهوة التركية"],
    "Sıcak Kahveler": ["Hot Coffees", "القهوة الساخنة"],
    "Özel Kahveler": ["Specialty Coffees", "القهوة المميزة"],
    "4 çeşit": ["4 kinds", "٤ أصناف"],
    "6 çeşit": ["6 kinds", "٦ أصناف"],
    "Cheesecake'ler": ["Cheesecakes", "تشيز كيك"],
    "Pastalar": ["Cakes", "الكيك"],
    "Sufleler": ["Soufflés", "السوفليه"],
    "Makaron, Donut &amp; Berliner": ["Macarons, Donuts &amp; Berliners", "ماكرون ودونات وبرلينر"],
    "İçecekler": ["Drinks", "المشروبات"],
    "2 çeşit": ["2 kinds", "صنفان"],
    "3 çeşit": ["3 kinds", "٣ أصناف"],
    "5 çeşit": ["5 kinds", "٥ أصناف"],
    "10 çeşit": ["10 kinds", "١٠ أصناف"],
    "<a class=\"btn btn-wood wood\" href=\"menu/\">Tüm menüyü gör →</a>": ["<a class=\"btn btn-wood wood\" href=\"menu/\">See the full menu →</a>", "<a class=\"btn btn-wood wood\" href=\"menu/\">عرض القائمة كاملة ←</a>"],
    "<a class=\"btn btn-green\" href=\"menu/\">Tüm menüyü gör →</a>": ["<a class=\"btn btn-green\" href=\"menu/\">See the full menu →</a>", "<a class=\"btn btn-green\" href=\"menu/\">عرض القائمة كاملة ←</a>"],
    "<a class=\"btn btn-line\" href=\"menu/\">Tüm menüyü gör →</a>": ["<a class=\"btn btn-line\" href=\"menu/\">See the full menu →</a>", "<a class=\"btn btn-line\" href=\"menu/\">عرض القائمة كاملة ←</a>"],
    "<a class=\"btn btn-ink\" href=\"menu/\">Tüm menüyü gör →</a>": ["<a class=\"btn btn-ink\" href=\"menu/\">See the full menu →</a>", "<a class=\"btn btn-ink\" href=\"menu/\">عرض القائمة كاملة ←</a>"],
    "Tüm menüyü gör →": ["See the full menu →", "عرض القائمة كاملة ←"],
    "İmzamız": ["Our signature", "توقيعنا"],
    "Bir bardak <em class=\"s\">limonata,</em> bir avuç serinlik.": ["A glass of <em class=\"s\">lemonade,</em> a handful of cool.", "كأس من <em class=\"s\">الليموناضة،</em> وحفنة من الانتعاش."],
    "Limonluk'un imzası: buz gibi servis edilen, limonun ferahlığını bardağa taşıyan limonata. Yanında bir dilim cheesecake ile günün en güzel molası.": ["Limonluk's signature: lemonade served ice-cold, carrying the freshness of lemons into the glass. With a slice of cheesecake, it is the best break of the day.", "توقيع ليمونلوك: ليموناضة تُقدَّم مثلّجة وتحمل نضارة الليمون إلى الكأس. ومع قطعة من التشيز كيك، تصبح أجمل استراحة في اليوم."],
    "Buz gibi servis": ["Served ice-cold", "تُقدَّم مثلّجة"],
    "Limon dilimiyle": ["With a lemon slice", "مع شريحة ليمون"],
    "Cam bardakta": ["In a glass", "في كأس زجاجي"],
    "Kapıdan girdiğiniz an <em class=\"s\">Akdeniz.</em>": ["The <em class=\"s\">Mediterranean</em> the moment you step in.", "<em class=\"s\">المتوسط</em> منذ لحظة دخولك."],
    "Kobalt mavisi tezgâh, el boyaması çiniler, hasır avizeler, sarı Thonet sandalyeler ve duvarda limon desenli tabaklar.": ["A cobalt blue counter, hand-painted tiles, rattan pendants, yellow Thonet chairs and lemon plates on the wall.", "منضدة زرقاء كوبالتية، وبلاط مرسوم باليد، وثريات من الخيزران، وكراسي ثونيت صفراء، وأطباق مزيّنة بالليمون على الجدار."],
    "İç mekân": ["Interior", "الداخل"],
    "Teras": ["Terrace", "الشرفة"],
    "Duvarımız": ["Our wall", "جدارنا"],
    "Girişimiz": ["Our entrance", "مدخلنا"],
    "Görseller konsept çalışmadır; açılışla birlikte mekânın gerçek fotoğraflarıyla güncellenecektir.": ["These are concept visuals; they will be replaced with real photos of the place at opening.", "هذه صور تصوّرية، وستُستبدل بصور حقيقية للمكان عند الافتتاح."],
    "Masada deneyim": ["At your table", "على طاولتك"],
    "Dokun, çevir, <em class=\"s\">seç.</em>": ["Tap, turn, <em class=\"s\">choose.</em>", "المس، أدِر، <em class=\"s\">اختر.</em>"],
    "Masadaki QR kodu okutun; her lezzeti beyaz zeminde 360° çevirerek inceleyin.": ["Scan the QR code on your table and turn every treat 360° on a white background.", "امسح رمز QR على طاولتك، وتأمّل كل صنف بتدويره ٣٦٠° على خلفية بيضاء."],
    "QR kodu okutun": ["Scan the QR code", "امسح رمز QR"],
    "Telefonunuzun kamerasıyla masadaki kodu okutun, menü anında açılsın.": ["Scan the code on your table with your phone camera and the menu opens instantly.", "امسح الرمز الموجود على طاولتك بكاميرا هاتفك لتفتح القائمة فورًا."],
    "Ürünü 360° çevirin": ["Turn it 360°", "أدِر الصنف ٣٦٠°"],
    "Ürüne dokunun; bir tur dönsün, sonra parmağınızla dilediğiniz açıdan bakın.": ["Tap a treat: it spins once, then turn it with your finger to see any angle.", "المس الصنف ليدور دورة كاملة، ثم أدِره بإصبعك لتراه من أي زاوية."],
    "Gönül rahatlığıyla seçin": ["Choose with confidence", "اختر بثقة"],
    "Açıklama, gramaj ve alerjen bilgisi her ürünün altında.": ["Description, weight and allergen information under every item.", "الوصف والوزن ومعلومات مسبّبات الحساسية أسفل كل صنف."],
    "Sizi <em class=\"s\">bekliyoruz.</em>": ["We look forward to <em class=\"s\">seeing you.</em>", "<em class=\"s\">بانتظاركم.</em>"],
    "Masanız <em class=\"s\" style=\"color:var(--red)\">hazır.</em>": ["Your table is <em class=\"s\" style=\"color:var(--red)\">ready.</em>", "طاولتك <em class=\"s\" style=\"color:var(--red)\">جاهزة.</em>"],
    "Şanlıurfa'da, her gün 10:00–22:00 arası açığız.": ["In Şanlıurfa, open every day from 10:00 to 22:00.", "في شانلي أورفا، مفتوح يوميًا من 10:00 إلى 22:00."],
    "Şehir": ["City", "المدينة"],
    "Şanlıurfa": ["Şanlıurfa", "شانلي أورفا"],
    "Adres": ["Address", "العنوان"],
    "Çalışma saatleri": ["Opening hours", "ساعات العمل"],
    "Açılışla birlikte duyurulacak": ["To be announced at opening", "يُعلن عند الافتتاح"],
    "Organizasyonlar": ["Events", "المناسبات"],
    "<a href=\"/\">Payidar Events →</a>": ["<a href=\"/\">Payidar Events →</a>", "<a href=\"/\">Payidar Events ←</a>"],
    "Masanız hazır": ["Your table is ready", "طاولتك جاهزة"],
    "Bir limonata ısmarlayın": ["Treat yourself to a lemonade", "اطلب كأس ليموناضة"],
    "Şanlıurfa": ["Şanlıurfa", "شانلي أورفا"],
    "Bir limonata, bir dilim <em class=\"s\">mutluluk.</em>": ["A lemonade, a slice of <em class=\"s\">happiness.</em>", "ليموناضة، وقطعة من <em class=\"s\">السعادة.</em>"],
    "Menümüzü şimdiden inceleyin; açılışta ilk limonatayı birlikte içelim.": ["Browse our menu now — let's share the first lemonade at the opening.", "تصفّح قائمتنا الآن، ولنشرب أول ليموناضة معًا في الافتتاح."],
    "Payidar Events'e geç": ["Go to Payidar Events", "انتقل إلى Payidar Events"],
    "Tatlı, kahve, limonata ve sohbet. Şanlıurfa.": ["Sweets, coffee, lemonade and conversation. Şanlıurfa.", "حلويات وقهوة وليموناضة وأحاديث. شانلي أورفا."],
    "<a href=\"#hikaye\">Hikâyemiz</a>": ["<a href=\"#hikaye\">Our story</a>", "<a href=\"#hikaye\">قصتنا</a>"],
    "<a href=\"#lezzetler\">Lezzetler</a>": ["<a href=\"#lezzetler\">Treats</a>", "<a href=\"#lezzetler\">الحلويات</a>"],
    "<a href=\"#mekan\">Mekân</a>": ["<a href=\"#mekan\">The place</a>", "<a href=\"#mekan\">المكان</a>"],
    "<a href=\"#imza\">Limonata</a>": ["<a href=\"#imza\">Lemonade</a>", "<a href=\"#imza\">الليموناضة</a>"],
    "<a href=\"menu/\">Menü</a>": ["<a href=\"menu/\">Menu</a>", "<a href=\"menu/\">القائمة</a>"],
    "<a href=\"/\">Ana kapı</a>": ["<a href=\"/\">Main entrance</a>", "<a href=\"/\">المدخل الرئيسي</a>"],
    "<a href=\"/\">Payidar Events</a>": ["<a href=\"/\">Payidar Events</a>", "<a href=\"/\">Payidar Events</a>"],
        "Her gün 10:00–22:00": ["Every day 10:00–22:00", "يوميًا 10:00–22:00"],
    "Cheesecake": ["Cheesecake", "تشيز كيك"],
    "Sufle": ["Soufflé", "سوفليه"],
    "Makaron": ["Macarons", "ماكرون"],
    "Donut": ["Donuts", "دونات"],
    "Berliner": ["Berliners", "برلينر"],
    "Portakal suyu": ["Orange juice", "عصير البرتقال"],
    "Nar suyu": ["Pomegranate juice", "عصير الرمان"],
    "Tiramisu": ["Tiramisu", "تيراميسو"],
    "Profiterol": ["Profiteroles", "بروفيترول"],
    "Limonluk": ["Limonluk", "Limonluk"],
    "Payidar": ["Payidar", "Payidar"]
  };
  // görsel açıklamaları (alt / aria-label)
  var A = {
    "Mermer bistro masada çiçekli ve damalı fincanlarda köpüklü Türk kahveleri": ["Frothy Turkish coffees in floral and checked cups on a marble bistro table", "قهوة تركية برغوة كثيفة في فناجين مزهرة ومربّعة على طاولة رخامية"],
    "Mermer bistro masada desenli fincanlarda cappuccino, latte ve espresso": ["Cappuccino, latte and espresso in patterned cups on a marble bistro table", "كابتشينو ولاتيه وإسبريسو في فناجين مزخرفة على طاولة رخامية"],
    "Mermer bistro masada çift cidarlı cam bardaklarda katmanlı özel kahveler": ["Layered specialty coffees in double-walled glasses on a marble bistro table", "قهوة مميزة متعددة الطبقات في أكواب زجاجية مزدوجة الجدار على طاولة رخامية"],
    "Sayfa içi": ["On this page", "في هذه الصفحة"],
    "Kobalt mavisi cepheli, sarı çizgili tenteli, önünde sarı ferforje sandalyeler olan limon kafesi": ["A lemon café with a cobalt blue front, a yellow striped awning and yellow wrought-iron chairs outside", "مقهى ليمون بواجهة زرقاء كوبالتية ومظلة مخططة بالأصفر وكراسٍ صفراء من الحديد المشغول"],
    "Kireç sıvalı duvarda limon girlandıyla süslü kemerli kobalt kapı": ["An arched cobalt door decorated with a lemon garland on a lime-plastered wall", "باب مقوّس أزرق كوبالتي مزيّن بإكليل ليمون على جدار مطلي بالجير"],
    "Sarı boyalı hasır oturaklı ahşap Thonet sandalye": ["A yellow-painted wooden Thonet chair with a cane seat", "كرسي ثونيت خشبي مطلي بالأصفر بمقعد من الخيزران"],
    "Mavi kenarlı tabakta San Sebastian cheesecake dilimi": ["A slice of San Sebastian cheesecake on a blue-rimmed plate", "قطعة تشيز كيك سان سيباستيان على طبق بحافة زرقاء"],
    "Mavi kenarlı tabakta katlı çikolatalı pasta dilimi": ["A slice of layered chocolate cake on a blue-rimmed plate", "قطعة كيك شوكولاتة بطبقات على طبق بحافة زرقاء"],
    "Fıstık serpilmiş sıcak çikolatalı sufle": ["A warm chocolate soufflé topped with pistachios", "سوفليه شوكولاتة ساخن مزيّن بالفستق"],
    "Pasta standında makaronlar, donutlar ve berliner": ["Macarons, donuts and a berliner on a cake stand", "ماكرون ودونات وبرلينر على حامل كيك"],
    "Mermer masada limonata, portakal suyu ve nar suyu": ["Lemonade, orange juice and pomegranate juice on a marble table", "ليموناضة وعصير برتقال وعصير رمان على طاولة رخامية"],
    "Mermer bistro masada limon dilimli ve naneli buzlu limonata": ["Iced lemonade with lemon slices and mint on a marble bistro table", "ليموناضة مثلّجة بشرائح الليمون والنعناع على طاولة رخامية"],
    "Kobalt mavisi tezgâhlı, çini duvarlı, hasır avizeli aydınlık kafe iç mekânı": ["A bright café interior with a cobalt blue counter, tiled wall and rattan pendants", "داخل مقهى مشرق بمنضدة زرقاء وجدار من البلاط وثريات من الخيزران"],
    "Mavi-beyaz çizgili tenteli, sarı sandalyeli teras": ["A terrace with a blue-and-white striped awning and yellow chairs", "شرفة بمظلة مخططة بالأزرق والأبيض وكراسٍ صفراء"],
    "Kireç sıvalı duvarda limon desenli dekoratif tabaklar": ["Decorative lemon plates on a lime-plastered wall", "أطباق مزخرفة بالليمون على جدار مطلي بالجير"],
    "Limon girlandlı kemerli kobalt kapı": ["An arched cobalt door with a lemon garland", "باب مقوّس أزرق بإكليل من الليمون"],
    "Duvarda limon desenli dekoratif tabaklar ve limon kavanozlu raf": ["Decorative lemon plates on the wall and a shelf with a jar of lemons", "أطباق مزخرفة بالليمون على الجدار ورف عليه برطمان ليمون"],
    "Mermer bistro masa ve iki sarı ferforje sandalye": ["A marble bistro table and two yellow wrought-iron chairs", "طاولة رخامية وكرسيان أصفران من الحديد المشغول"],
    "Dama desenli pasta standında limonlu pasta, limonata sürahisi, çiçekli fincanlar, limonlar ve kirazlarla kurulmuş renkli tatlı masası": ["A colourful dessert table with a lemon cake on a checked stand, a pitcher of lemonade, floral teacups, lemons and cherries", "مائدة حلويات ملوّنة عليها كيك ليمون على حامل بالمربعات، وإبريق ليموناضة، وفناجين مزهّرة، وليمون وكرز"],
    "Yeşil-beyaz dama desenli, limon kapaklı demlik": ["A green-and-white checked teapot with a lemon lid", "إبريق شاي بمربعات خضراء وبيضاء وغطاء على شكل ليمونة"],
    "Sarı-beyaz dama pasta standında limonlu pasta": ["A lemon cake on a yellow-and-white checked cake stand", "كيك ليمون على حامل بمربعات صفراء وبيضاء"],
    "Limon ve kiraz desenli altın yaldızlı porselen fincan": ["A gilded porcelain teacup painted with lemons and cherries", "فنجان خزفي مذهّب مزيّن بالليمون والكرز"],
    "Yeşil dama tabakta San Sebastian cheesecake dilimi": ["A slice of San Sebastian cheesecake on a green checked plate", "قطعة تشيز كيك سان سيباستيان على طبق بمربعات خضراء"],
    "Çiçekli porselen tabakta çikolatalı fıstıklı pasta dilimi": ["A slice of chocolate pistachio cake on a floral porcelain plate", "قطعة كيك بالشوكولاتة والفستق على طبق خزفي مزهّر"],
    "Kırmızı dama tabakta fıstıklı sıcak çikolatalı sufle": ["A warm chocolate soufflé with pistachios on a red checked plate", "سوفليه شوكولاتة ساخن بالفستق على طبق بمربعات حمراء"],
    "Mavi çiçekli pasta standında makaronlar, donutlar ve berliner": ["Macarons, donuts and a berliner on a blue floral cake stand", "ماكرون ودونات وبرلينر على حامل كيك أزرق مزهّر"],
    "Sarı dama tepside limonata, portakal suyu ve nar suyu": ["Lemonade, orange juice and pomegranate juice on a yellow checked tray", "ليموناضة وعصير برتقال وعصير رمان على صينية بمربعات صفراء"]
  };
  var META = {
    title: ["Payidar Limonluk · Şanlıurfa", "Payidar Limonluk · Şanlıurfa", "Payidar Limonluk · شانلي أورفا"],
    desc: ["Payidar Limonluk: kendine özgü tasarımıyla cheesecake, sufle, özel kahveler ve buz gibi limonata. Şanlıurfa.",
           "Payidar Limonluk: cheesecake, soufflé, macarons and ice-cold lemonade under the lemon trees. Opening soon in Şanlıurfa.",
           "بايدار ليمونلوك: تشيز كيك وسوفليه وماكرون وليموناضة مثلّجة تحت أشجار الليمون. قريبًا في شانلي أورفا."]
  };
  var IDX = { tr: -1, en: 0, ar: 1 };

  var norm = function (s) { return s.replace(/\s+/g, " ").trim(); };
  var els = [];
  (function collect() {
    var all = Array.prototype.slice.call(document.querySelectorAll(SEL)).filter(function (e) { return !e.closest("svg") && !e.closest(".lang"); });
    var set = new Set(all);
    all.forEach(function (e) {
      var p = e.parentElement;
      while (p) { if (set.has(p)) return; p = p.parentElement; }
      var k = norm(e.innerHTML);
      if (T[k]) els.push({ el: e, tr: e.innerHTML, key: k });
    });
  })();
  var attrs = [];
  Array.prototype.forEach.call(document.querySelectorAll("[alt],[aria-label]"), function (e) {
    ["alt", "aria-label"].forEach(function (a) {
      var v = e.getAttribute(a);
      if (v && A[v]) attrs.push({ el: e, a: a, tr: v });
    });
  });
  var metaDesc = document.querySelector('meta[name="description"]');

  // Arapça yazı tipleri ve sağdan sola düzen
  var css = document.createElement("style");
  css.textContent =
    "html[lang=ar]{--serif:'Noto Naskh Arabic','Fraunces Variable',Georgia,serif;--head:'Noto Naskh Arabic',serif;--body:'IBM Plex Sans Arabic',Inter,system-ui,sans-serif}" +
    "html[lang=ar] body{letter-spacing:0}" +
    "html[lang=ar] h1,html[lang=ar] h2,html[lang=ar] h3,html[lang=ar] h4{letter-spacing:0;font-weight:700;line-height:1.3}" +
    "html[lang=ar] em.s{font-style:normal;font-family:'Noto Naskh Arabic',serif}" +
    "html[lang=ar] .kicker,html[lang=ar] .eyebrow{letter-spacing:0;font-size:14px}" +
    "html[lang=ar] .brand b{letter-spacing:.2em}" +
    ".lang{display:inline-flex;align-items:center;gap:2px;padding:3px;border-radius:999px;background:rgba(255,253,247,.94);box-shadow:0 0 0 1px rgba(0,0,0,.12),0 4px 10px -6px rgba(0,0,0,.4);flex:none}" +
    ".lang button{all:unset;cursor:pointer;min-width:34px;height:30px;display:grid;place-items:center;border-radius:999px;font:600 12px/1 Inter,system-ui,sans-serif;color:#1F2A1C;letter-spacing:.04em}" +
    ".lang button[data-l=ar]{font:600 15px/1 'IBM Plex Sans Arabic','Noto Naskh Arabic',system-ui,sans-serif}" +
    ".lang button:hover{background:rgba(0,0,0,.06)}" +
    ".lang button[aria-pressed=true]{background:#F2C81B;color:#173A1C;box-shadow:inset 0 -2px 0 rgba(0,0,0,.12)}" +
    ".lang button:focus-visible{outline:2px solid #C8282E;outline-offset:2px}" +
    "@media (max-width:440px){.nav .btn{display:none}}";
  document.head.appendChild(css);
  var arFonts = false;
  function loadArabicFonts() {
    if (arFonts) return; arFonts = true;
    ["https://cdn.jsdelivr.net/npm/@fontsource/noto-naskh-arabic@5/400.css",
     "https://cdn.jsdelivr.net/npm/@fontsource/noto-naskh-arabic@5/700.css",
     "https://cdn.jsdelivr.net/npm/@fontsource/ibm-plex-sans-arabic@5/400.css",
     "https://cdn.jsdelivr.net/npm/@fontsource/ibm-plex-sans-arabic@5/600.css"].forEach(function (h) {
      var l = document.createElement("link"); l.rel = "stylesheet"; l.href = h; document.head.appendChild(l);
    });
  }

  // dil seçici
  var nav = document.querySelector("header .nav");
  var box = document.createElement("div");
  box.className = "lang"; box.setAttribute("role", "group"); box.setAttribute("aria-label", "Dil / Language / اللغة");
  box.innerHTML = '<button type="button" data-l="tr" lang="tr">TR</button><button type="button" data-l="en" lang="en">EN</button><button type="button" data-l="ar" lang="ar">عربي</button>';
  if (nav) { var cta = nav.querySelector(".btn"); nav.insertBefore(box, cta || null); }

  function apply(l) {
    var i = IDX[l]; if (i === undefined) { l = "tr"; i = -1; }
    els.forEach(function (o) { o.el.innerHTML = i < 0 ? o.tr : T[o.key][i]; });
    attrs.forEach(function (o) { o.el.setAttribute(o.a, i < 0 ? o.tr : A[o.tr][i]); });
    document.documentElement.lang = l;
    document.documentElement.dir = l === "ar" ? "rtl" : "ltr";
    document.title = META.title[i + 1];
    if (metaDesc) metaDesc.setAttribute("content", META.desc[i + 1]);
    if (l === "ar") loadArabicFonts();
    Array.prototype.forEach.call(box.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.dataset.l === l ? "true" : "false"); });
    try { localStorage.setItem(KEY, l); } catch (e) {}
  }
  box.addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) apply(b.dataset.l); });
  var saved = "tr";
  try { saved = localStorage.getItem(KEY) || "tr"; } catch (e) {}
  apply(saved);
})();
