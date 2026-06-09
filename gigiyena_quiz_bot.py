"""
========================================================
  GIGIYENA FANIDAN QUIZ BOT — TO'LIQ KOD (1 FAYL)
  O'rnatish: pip install python-telegram-bot
  Ishga tushurish: python gigiyena_quiz_bot.py
========================================================
"""

import random
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ============================================================
#  1. BOT TOKENI — @BotFather dan olingan tokenni shu yerga yozing
# ============================================================
BOT_TOKEN = "8937415258:AAHRWgQQhGLFGJryp-RMVvdy4bXnvJuwjlE"   # <-- o'zgartiring!

# ============================================================
#  2. SAVOLLAR — hamma savol shu yerda (146 ta, takrorlarsiz)
# ============================================================
QUESTIONS = [
    {"question": "Bolalar organizmiga tashqi muhit ta’sirini o‘rganish usullarini ko‘rsating?", "answer": "Tabbiy eksprement"},
    {"question": "Fiziometrik usul yordamida aniklaydigan ko‘rsatkichlardan biri?", "answer": "Upkani tiriklik sigimini aniklash"},
    {"question": "Fiziometrik usul yordamida qaysi ko‘rsatkichlar aniqlanadi?", "answer": "Upkani tiriklik sigimini aniklash,  mushak kuchi"},
    {"question": "Gigiyenaning tekshirish usullarida biri bulib qaysi usul kiradi?", "answer": "Laborator tekshirish usuli"},
    {"question": "Gigiyenaning tekshirish usullaridan birini kursating?", "answer": "Tajriba usuli"},
    {"question": "Gigiyenaning tekshirish usullarigaн бири?", "answer": "Sanitariya tekshirish usullari"},
    {"question": "Katta yoshdagilar mehnat qobiliyatiga ko‘ra necha guruhga bo‘linadilar?", "answer": "5ta"},
    {"question": "Kursatilgan qaysi biri gigiyenaning tekshirish usullariga kiradi?", "answer": "Statistik usul"},
    {"question": "Kursatilgan vazifalardan qaysisi mehnat gigiyenasining vazifasiga kiradi?", "answer": "Ishlab chiqarish xonalarini muhitini tekshirish."},
    {"question": "Kursatilganlardan biri gigiyenaning tekshirish usullariga kiradi?", "answer": "Fiziologik kuzatishlar usuli"},
    {"question": "Atmosfera havosidan sinama olishda shamol yo‘nalishining qaysi tomoniga nisbatan joy tanlanadi?", "answer": "shamol esish tomonidan"},
    {"question": "Barometrik bosimni o‘zgarishini yozib boruvchi asbobning nomini ayting?", "answer": "Barograf"},
    {"question": "Havo harorat dinamikasini yozuvchi asbob?", "answer": "Termograf"},
    {"question": "Havoning fizikaviy xususiyatlarini belgilovchi omillarni ko‘rsating?", "answer": "Havo harorati, namligi, havoning harakat tezligi, bosim va elektrlanganlik holati"},
    {"question": "Havoning harakat tezligini aniqlash uchun qaysi asbob qo’llaniladi?", "answer": "nemometr, termoanimometr, katotermometr"},
    {"question": "Havoning namligini qaysi asbobda o`lchash mumkin?", "answer": "Gigrometr"},
    {"question": "Havoning nisbiy namligini dinamikada yozuvchi asbob?", "answer": "Gigrograf"},
    {"question": "Kasalxona xonasida optimal nisbiy namlik normasini toping?", "answer": "40-60%"},
    {"question": "Katatermometr shunday asbobki uning yоrdamida o’lchanadi....?", "answer": "Xonadagi  kichik havo harakati tezligini"},
    {"question": "Kichik iqlim ko’rsatgichlaridan biri?", "answer": "Namlik"},
    {"question": "Maksimal termometrning tuzilishi qanday?", "answer": "Simobli"},
    {"question": "Meteosezgirlik nima degani?", "answer": "Ob-xavoning o`zgarishiga organizmning javob ta’sirlanishi"},
    {"question": "Mikroorganizmlar ishlab chiqarishning zarali va xavfli omillarning qaysi guruxiga kiradi?", "answer": "Biologic"},
    {"question": "nimani o‘rganadi?", "answer": "Sog‘liqni saqlashning bir bo‘lagi bo‘lib, sanitar gigiyenik va epide- miyaga qarshi chora-tadbirlarni ishlab chiqishni va amaliyotda qo‘llanilishini qamrab olgan"},
    {"question": "Nisbiy namlik qaysi asbob yordamida aniqlanadi?", "answer": "Gigrometr"},
    {"question": "Nisbiy namlik qaysi darajadan so’ng oshgan hisoblanadi?", "answer": "60%"},
    {"question": "Normal kiyimdagi odam uchun yashash xonalarida kanday havoning harorati qaysi chegarada komfort hisoblanadi?", "answer": "18-20 0C"},
    {"question": "Palatada havo harakati tezligini qaysi asbobda o`lchash mumkin?", "answer": "Katatermometr"},
    {"question": "Palatalar havosining nisbiy namligini o‘lchaydigan va yozib boradigan asbobga nima deyiladi?", "answer": "Gigrograf."},
    {"question": "Palatalar uchun eng muvofiq nisbiy namlikning gigiyenik normasi qanday?", "answer": "40-60%"},
    {"question": "Psixrometriya usulidan nima maqsadda foydalanish mumkin?", "answer": "psalyut  namlikni aniqlash uchun"},
    {"question": "Quyidagi vazifalardan qaysi biri kommunal gigiyenaning vazifasiga kiradi?", "answer": "Gigiyenada sanitar tavsifiy usul qanday maqsadda qo‘llaniladi va nima asosida bajariladi:_____ A.Maqsadi – organizmga salbiy ta’sir etuvchi omillarni aniqlash bo‘lib, asbob-uskunalar, so‘rov, vizual kuzatish asosida bajariladi"},
    {"question": "Quyidagi vazifalardan qaysi biri mehnat gigiyenasining vazifasiga kiradi?", "answer": "ishlab chiqarish xonalarini muhitini tekshirish"},
    {"question": "Quyidagilardan qaysi biri gigiyenaning tekshirish usullariga kiradi?", "answer": "Sanitariya tekshirish usullari"},
    {"question": "Quyosh spektirining qanday qismi antiraxitik va bakteriotsid ta'sirga ega?", "answer": "ultrabinafsha nurlar"},
    {"question": "Rumblar bo’yicha shamolning qaytalanishini grafik ifodasiga nima deyiladi?", "answer": "Shamol guli"},
    {"question": "sanitar tavsiflash dalolatnomasi qanday asosiy qism- lardan iborat?", "answer": "Pasport qismi, asosiy qismi, asbob-uskunalar bilan tekshirish natija- lari, xulosa, kamchiliklarni bartaraf qilish bo‘yicha tavsiyalar"},
    {"question": "Sanitariya amaliyotida CO2 ni aniqlash usuli nimaga asoslangan?", "answer": "CO2 ta’sirida reaktivlarning rangini o‘zgarishiga"},
    {"question": "Shamollar gulining gigienik ahamiyati qandaн?", "answer": "Hududlarda ob’ektlarni joylashtirishda hisobga olinadi"},
    {"question": "Ta`sir etish joyiga qarab ventilyatsiya turlari?", "answer": "umumiy, mahalliy"},
    {"question": "Turar joy binolari uchun eng muvofiq nisbiy namlikning gigiyenik normasi qanday?", "answer": "40-60%"},
    {"question": "Xavoning fizikaviy xususiyatlariga gigienadagi qaysi omillar ko’rsatilgan?", "answer": "Havo harorati, namligi, havoning harakat tezligi, bosim va elektirik holati"},
    {"question": "Dastlabki tibbiy ko‘rikdan kim o‘tishi kerak?", "answer": "zararli va havfli sharoitli ishga kiruvchi hamma shaxslar"},
    {"question": "Alimentar kasalliklar qanday turlarga bo‘linadi?", "answer": "Juda to‘yib ovqatlanish, yetarlicha bo'lmagan ovqatlanish va ovqatdan zaharlanish"},
    {"question": "Ideal tana vaznini hisoblashda qaysi ko‘rsatkichdan foydalanib bo‘lmaydi?", "answer": "Jismoniy faollik koeffisienti"},
    {"question": "Insonning oqsillarga bo‘lgan ehtiyoji qaysi omillarga bog‘liq emas?", "answer": "Mikroiqlim"},
    {"question": "Kishining oqsillarga bo‘lgan ehtiyoji qaysi omillarga bog‘liq emas?", "answer": "Kichik iqlim"},
    {"question": "Kunlik rasionda yog‘lar qancha foiz energetik qiymatni tashkil etishi kerak?", "answer": "25-30%"},
    {"question": "Kunlik ratsionda oqsillar qancha foiz energetik qiymatni tashkil etishi kerak?", "answer": "11-13%"},
    {"question": "Odamnng oqsillarga bo‘lgan ehtiyoji qaysi omillarga bog‘liq emas?", "answer": "Ob-havo holati"},
    {"question": "Oqilona ovqatlanishda ozuqa organizmga qanday ta'sir ko‘rsatadi?", "answer": "Spesifik"},
    {"question": "Oqsil yetishmovchiligida bolalarda qanday kasallik rivojlanadi?", "answer": "limentar marazm"},
    {"question": "Organizmda PP vitamini taqchilligida qaysi belgilar kuzatiladi?", "answer": "Demensiya, dermatit, diareya"},
    {"question": "Organizmda “S” gipovitaminozni qanday aniqlash mumkin?", "answer": "Siydikda “S” vitaminini aniqlash bilan, Nesterov apparati bilan"},
    {"question": "Organizmning fiziologik ehtiyoji nimalarga bog‘liq bo'ladi?", "answer": "Jinsga, yoshga, bajariladigan ishning turiga"},
    {"question": "Organizmning oqsillarga bo‘lgan ehtiyoji qaysi omillarga bog‘liq emas?", "answer": "Yorug’likka"},
    {"question": "Ovqat ratsionidagi oqsillar odam organizmida qanday vazifani bajarmaydi?", "answer": "mortizatsiya"},
    {"question": "Ozuqa mahsulotlarini qanday saqlash usuli vitaminlarni eng kam darajada parchalanishini ta'minlaydi?", "answer": "Muzlatish"},
    {"question": "Qaysi asbobdan sutning yog‘liligini aniqlashda foydalaniladi?", "answer": "Butirometrlar"},
    {"question": "Qaysi mineral moddalar jinsni hisobga olmagan holda me'yorlashtiriladi?", "answer": "Fosfor, ftor, yod"},
    {"question": "Qaysi pribordan sutning zichligini aniqlashda foydalaniladi?", "answer": "Laktodensimetr"},
    {"question": "Qaysi uglevod tufayli sut ichilganidan so‘ng ichakda sut kislotasi shakllanadi?", "answer": "Laktoza"},
    {"question": "Quyidagi belgilardan qaysi biri B guruhi vitamini yetishmovchiligiga xos?", "answer": "ngulyar stomatit"},
    {"question": "Quyidagi belgilardan qaysi biri tiamin yetishmovchiligiga xos?", "answer": "Uyqusizlik va mushak og‘rig‘i"},
    {"question": "Quyidagi belgilardan qaysi biri С vitamini yetishmovchiligiga xos?", "answer": "Milklarning bo‘shab qonab turishi"},
    {"question": "Sut qaysi mineral moddalar manbai hisoblanadi?", "answer": "Kalsiy"},
    {"question": "A vitaminga bo‘lgan ehtiyoj qaysi oziq mahsulotlari hisobidan qondiriladi?", "answer": "hayvon va baliq jigari, parranda tuxumi"},
    {"question": "Ideal tana vaznini qaysi formula bo‘yicha hisoblab bo‘lmaydi?", "answer": "Shprung"},
    {"question": "Keksa yoshdagilar rasionida qaysi ingradientlar miqdorini kamaytirish lozim?", "answer": "Oqsil, glyukoza, yog‘"},
    {"question": "Ovqatlanishda kunlik ratsionning energetik qiymatining taqsimlanishi nimaga bog‘liq bo‘ladi?", "answer": "kun davomida mehnat og‘irligi yoki keskinligi o‘zgarishiga"},
    {"question": "Ozuqaviy o‘simliklar tolasiga bo‘lgan ehtiyoj qaysi oziq mahsulotlari hisobidan qondiriladi?", "answer": "Sabzavotlar, ho‘l meva"},
    {"question": "Qaysi formula bo‘yicha ideal tana vaznini hisoblab bo‘lmaydi?", "answer": "Nisbiy namlik formulasi"},
    {"question": "Tana vaznini qaysi formula bo‘yicha hisoblab bo‘lmaydi?", "answer": "Ren’o formulasi"},
    {"question": "Yod mikroelementi qaysi gormon tarkibiga kiradi?", "answer": "Tiroksin"},
    {"question": "Bolaning tik holatda bo‘yi nima yordamida o‘lchanadi?", "answer": "Rostomer"},
    {"question": "Davlat Standarti 950-2011 bo‘yicha ichimlik suvining loyqaligi?", "answer": "1,5 mg/l dan oshmasligi kerak"},
    {"question": "Ekotizimda suvning yuqori darajadagi oksidlanuvchanligi nimadan dalolat beradi?", "answer": "Suvda organik moddalarning ko’pligidan"},
    {"question": "Ichimlik suvining sifatini normalashda qaysi ko’rsatkichlar guruhidan foydalaniladi?", "answer": "Organoleptik, fizikaviy, kimyoviy, bakteriologik"},
    {"question": "Suv ta'minoti manbalari necha sinfga bo‘linadi?", "answer": "3 sinfga"},
    {"question": "Suvdagi mikroorganizmlar- sanitar ko’rsatkichlar hisoblanadi?", "answer": "Koli titr va mikroblar soni"},
    {"question": "Suvdan sinama olishda qanday shartlarga rioya qilinishi zarur?", "answer": "sinama olish vaqti va joyi tasodifiy elementlardan xoli bo‘lishi zarur"},
    {"question": "Suvni yumshatish usuli qanday?", "answer": "Fizikaviy usul"},
    {"question": "Suvning baktereologik tahlili qancha vaqtdan so‘ng boshlanishi kerak?", "answer": "namuna olingach ikki soatdan so‘ng"},
    {"question": "Suvning gigiyenik ahamiyati?", "answer": "Uy-joy, badan, kiyim-boshlarni toza tutish"},
    {"question": "Suvning gigiyenik ahamiyatiga qo’dagilarni qaysilari kiradi?", "answer": "Badanni toza tutish, kiyim bosh, turar joylarni toza saqlash, ovqat tayyorlash, sog’lomlashtiruvchi va chiniqtiruvchi omil"},
    {"question": "Suvning kimyoviy zararsizlantirish usullaridan biri?", "answer": "Xlorlash"},
    {"question": "Suvning organoleptik xossalariga kiradi?", "answer": "Hidi, ta’mi (begona ta’mi), rangdorligi, loyqaligi"},
    {"question": "Suvning ta’mi va hidini kim aniqlaydi?", "answer": "Degustatorlar"},
    {"question": "Harakat qiluvchi elementlari himoyalanmagan harakatlanuvchi mashina va mexanizmlar zarali va xavfli omillarning qaysi guruxiga kiradi?", "answer": "fizikaviy"},
    {"question": "Go‘sht mahsulotlari qaysi mineral moddalar manbai hisoblanadi?", "answer": "Temir, fosfor, magniy"},
    {"question": "Katta yoshdagi odamda asosiy almashinuv o‘rtacha necha Kkalga teng?", "answer": "1000-1200 kkal"},
    {"question": "Katta yoshdagilar uchun temirning kunlik dozasi qanday?", "answer": "15 - 17 mg"},
    {"question": "Kkal necha kDjga teng?", "answer": "4,186"},
    {"question": "Kunlik rasion kaloriyasiga nisbatan uglevodlar necha foizni tashkil etadi?", "answer": "56"},
    {"question": "Kunlik rasionda oqsillar qancha foiz energetik qiymatni tashkil etishi kerak?", "answer": "11-13%"},
    {"question": "Organizmdagi energiya sarfining necha foizi oqsillar hisobiga tuldiriladi?", "answer": "13%"},
    {"question": "Organizmdagi energiya sarfining necha foizi uglevodlar hisobiga tuldiriladi?", "answer": "56%"},
    {"question": "Organizmdagi energiya sarfining necha foizi yog’lar hisobiga toldiriladi?", "answer": "30%"},
    {"question": "Ovqatning o‘ziga xos dinamik ta'sirini nima aniqlab beradi?", "answer": "asosiy almashinuv qiymati"},
    {"question": "Qaysi mahsulotda kalsiy miqdori ko‘p?", "answer": "pishloq"},
    {"question": "Qaysi vitamin saqlash va kulinar ishlov berishga nisbatan chidamli?", "answer": "Retinol"},
    {"question": "Qaysi vitamin saqlash va kulinar ishlov berishga nisbatan chidamsiz?", "answer": "S vitamin"},
    {"question": "Temir moddasining asosiy mahsulotlarni ko‘rsating?", "answer": "go‘sht mahsulotlari"},
    {"question": "Temir moddasining asosiy tashuvchilari bo‘lgan asosiy mahsulotlarni ko‘rsating?", "answer": "Go‘sht va go‘sht mahsulotlari"},
    {"question": "To’la qiymatli oqsillar nima?", "answer": "aminokislotalarning barcha to’plamini tutuvchi oqsillar"},
    {"question": "To’la qiymatli oqsillar tutuvchi mahsulot-manbalar - bu?", "answer": "go’sht, tuxum, baliq, sut"},
    {"question": "Bolalar jismoniy rivojlanganligini antropometrik o‘rganish usuli qaysi tekshiruv usuli guruxiga kiradi?", "answer": "Smatoskopiya"},
    {"question": "Chang bilan bog‘liq ishlab chiqarish korxonasi ishchilarining davriy tibbiy ko’rigi qanday muddatlarda amalga oshiriladi?", "answer": "6 oyda bir marta"},
    {"question": "Changni gigienik baholashda qaysi fizikaviy xossalari muhim ahamiyatga ega?", "answer": "Dispersligi (zarralar kattaligi)"},
    {"question": "Alfa nurlanishdan saqlanish uchun qaysi ekranlardan foydalaniladi?", "answer": "ekran kerak emas"},
    {"question": "Odam organizmining qaysi tizimi elektromagnit nurlanish ta'siriga juda sezuvchan?", "answer": "Suyak ko'migi"},
    {"question": "Radioaktivlik qaysi yili kashf qilingan?", "answer": "1896 "},
    {"question": "Yоpiq nurlanish manbai nima?", "answer": "radioaktiv modda ishlatish jarayonida tashqi muhitga tushmaydigan moddalar manbai"},
    {"question": "Axoli salomatlik holatini va tashqi muxit sifatini kuzatuvchi Davlat tizimi deb nimaga aytiladi?", "answer": "sotsial-gigienik monitoring"},
    {"question": "Inson faoliyati natijasida tabiatga ta'sir etuvchi omillar deb nimaga aytiladi?", "answer": "ntropogen"},
    {"question": "Moskvada birinchi shahar sanitariya stansiyasini kim tashkil qilgan?", "answer": "F.F. Erisman"},
    {"question": "Tashqi muhit omillariga nimalar kiradi?", "answer": "Tuproq , suv , havo"},
    {"question": "Tashqi muhit omillariga quyidagilar kiradi?", "answer": "suv , havo"},
    {"question": "Tashqi muhit omillaridan biri?", "answer": "Tuproq"},
    {"question": "Umumiy va kasb kasalliklarini kamaytirish va oldini olishga qaratilgan chora-tadbirlarni ishlab chiqish gigiyenaning qaysi bo‘limiga tegishli?", "answer": "mehnat gigiyenasi"},
    {"question": "Atmosfera havosini ifloslantiruvchi qanday manbalardan tuproq ifloslanishi mumkin?", "answer": "vtotransportdan"},
    {"question": "Atmosfera havosini muhofazasiga qaratilgan texnologik chora tadbirlarga nimalar kiradi?", "answer": "jarayonni germitizatsiyalash va olovli qizdirishni elektrga almashtirish"},
    {"question": "Atrof muhitni ifloslaydigan manbalar?", "answer": "zavodlar, fabrikalar, transport"},
    {"question": "Avtotransportga nisbatan tashkillashtirilgan chora tadbirga nimalar kiradi?", "answer": "ko‘cha haroakatini tashkil etish va boshqarish"},
    {"question": "Davlat sanitariya nazorati qismlaridan biri o’z ichiga oladi?", "answer": "ogohlantiruvchi nazorati"},
    {"question": "Davlat sanitariya nazorati qismlaridan biri?", "answer": "joriy sanitariya nazorati"},
    {"question": "Davlat sanitariya nazorati qanday qismlardan iborat?", "answer": "ogohlantiruvchi va joriy sanitariya nazoratlari"},
    {"question": "Ilmiy-texnika taraqqiyotining muxim ahamiyatga ega boʼlgan negativ oqibatlarini koʼrsating?", "answer": "trof muxitning ifloslanishi"},
    {"question": "Inson yashash muhiti ko`rsatkichlari?", "answer": "Sanitary gigienik, ijtimoiy-demografik, infrastruktura ko`rsatkichlari"},
    {"question": "Ishlab chiqarish korxonalari qaerlarga joylashtiriladi?", "answer": "ishlab chiqarish zonasida"},
    {"question": "Ishlab chiqarish zonasi nima uchun mo'ljallangan?", "answer": "ishlab chiqarish va u bilan bog’liq bo'lgan muassasalarni joylashtirish uchun"},
    {"question": "Ma’muriy va jinoiy javobgarlik to‘g‘risidagi instruksiya qanday qonuniy materiallar asosida ishlab chiqilgan?", "answer": "O‘zRning “Aholining sanitariya epidemiologik osoyishtaligi to‘g‘risida”gi qonun."},
    {"question": "Mukammal sanitar tekshiruvining dalolatnomasi qanday qismlardan iborat?", "answer": "pasport qism, asosiy, xulosa, tavsiya"},
    {"question": "O‘zbekiston Respublikasi Konstitutsiyasi qaysi yilda tasdiqlangan?", "answer": "8 dekabr, 1992 yil"},
    {"question": "O‘zRning “Aholining sanitariya-epidemiologik osoyishtaligi to‘g‘risida”gi qonuni nechta moddadan iborat?", "answer": "42 modda"},
    {"question": "O‘zRning “Aholining sanitariya-epidemiologik osoyishtaligi to‘g‘risida”gi qonunining nechinchi moddasida qonunning maqsadi belgilangan?", "answer": "1 modda"},
    {"question": "O‘zRning “Aholining sanitariya-epidemiologik osoyishtaligi to‘g‘risida”gi qonunining nechinchi moddasida Aholining sanitariya-epidemiologik osoyishtaligi sohasidagi davlat siyosatining asosiy yo‘nalishlari belgilangan?", "answer": "4 modda"},
    {"question": "O‘zRning “Aholining sanitariya-epidemiologik osoyishtaligi to‘g‘risida”gi qonunining nechinchi moddasida ayrim qonun hujjatlari o‘z kuchini yo‘qotgan deb belgilangan?", "answer": "40 modda"},
    {"question": "Qaysi hujjatlar asos bo‘luvchi hisoblanadi?", "answer": "O‘zbekiston respublikasining Konstitutsiyasi, QM va Q, San Q va M"},
    {"question": "Qaysi hujjatlarдan biri umum davlat me’yoriy hujjatlari tarkibiga kiradi?", "answer": "Qurilish Me’yorlari va Qoydalari,"},
    {"question": "Qaysi yilda O‘zRning “Aholining sanitariya-epidemiologik osoyishtaligi to‘g‘risida”gi qonuni qabul qilingan?", "answer": "15 iyul, 2015 yil"},
    {"question": "Quydagi qaysi hujjatlar umum davlat me’yoriy hujjatlari tarkibiga kiradi?", "answer": "Sanitar Me’yor va Qoidalar"},
    {"question": "Ruxsat etilgan miqdor (REM)ni epidemiologik asoslash o‘z ichiga nimalarni oladi?", "answer": "atmosfera havosini ifloslanish darajasini va aholi salomatlik holatini baholash"},
    {"question": "Umum davlat me’yoriy hujjatlari tarkibiga qaysi hujjatlar kiradi?", "answer": "Qurulish Me’yor  va qoydalari va Sanitar Me’yor  va Qoydalar"},
    {"question": "Umumiy mukammal sanitar tekshiruvining dalolatnomasi qismlardan biri?", "answer": "sosiy qisim"},
    {"question": "Zamonaviy “smog” tushunchasini to`g`ri tasniflang?", "answer": "toksik tuman"},
]

# ============================================================
#  3. BOT LOGIKASI
# ============================================================
logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# Har bir foydalanuvchining joriy sessiyasi
user_sessions: dict = {}


def make_options(correct_answer: str, all_questions: list, count: int = 4) -> tuple:
    """To'g'ri javob + tasodifiy noto'g'ri javoblardan variantlar yasaydi."""
    wrong_pool = [
        q["answer"] for q in all_questions
        if q["answer"].strip().lower() != correct_answer.strip().lower()
    ]
    wrong = random.sample(wrong_pool, min(count - 1, len(wrong_pool)))
    options = wrong + [correct_answer]
    random.shuffle(options)
    correct_idx = options.index(correct_answer)
    return options, correct_idx


# ---- /start ----
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎯 10 ta savol",  callback_data="quiz_10")],
        [InlineKeyboardButton("🎯 20 ta savol",  callback_data="quiz_20")],
        [InlineKeyboardButton("🎯 50 ta savol",  callback_data="quiz_50")],
        [InlineKeyboardButton("🏆 Barcha 146 ta", callback_data="quiz_all")],
    ]
    await update.message.reply_text(
        "👨‍⚕️ *Gigiyena fanidan Quiz Bot*\n\n"
        "Nechta savoldan test topshirmoqchisiz?",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


# ---- Test boshlash tugmasi ----
async def cb_start_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    count_map = {"quiz_10": 10, "quiz_20": 20, "quiz_50": 50, "quiz_all": len(QUESTIONS)}
    n = count_map.get(query.data, 10)
    selected = random.sample(QUESTIONS, min(n, len(QUESTIONS)))

    user_sessions[query.from_user.id] = {
        "questions": selected,
        "index":     0,
        "score":     0,
        "current":   None,
    }
    await _send_question(query.message, query.from_user.id)


# ---- Savolni yuborish ----
async def _send_question(message, user_id: int):
    s = user_sessions[user_id]
    idx   = s["index"]
    total = len(s["questions"])
    q     = s["questions"][idx]

    options, correct_idx = make_options(q["answer"], QUESTIONS)
    s["current"] = {"options": options, "correct_idx": correct_idx}

    labels = ["🅐", "🅑", "🅒", "🅓"]
    buttons = [
        [InlineKeyboardButton(f"{labels[i]}  {opt}", callback_data=f"ans_{i}")]
        for i, opt in enumerate(options)
    ]

    await message.reply_text(
        f"📋 *{idx + 1}/{total}*\n\n{q['question']}",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(buttons),
    )


# ---- Javobni tekshirish ----
async def cb_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    if user_id not in user_sessions:
        await query.message.reply_text("⚠️ Test topilmadi. /start bosing.")
        return

    s       = user_sessions[user_id]
    chosen  = int(query.data.split("_")[1])
    current = s["current"]

    if chosen == current["correct_idx"]:
        s["score"] += 1
        feedback = "✅ *To'g'ri!*"
    else:
        right = current["options"][current["correct_idx"]]
        feedback = f"❌ *Noto'g'ri!*\n✔️ To'g'ri javob: _{right}_"

    s["index"] += 1

    if s["index"] >= len(s["questions"]):
        # Test tugadi
        score = s["score"]
        total = len(s["questions"])
        pct   = round(score / total * 100)
        if pct >= 86:
            grade = "🏆 A'lo"
        elif pct >= 71:
            grade = "👍 Yaxshi"
        elif pct >= 56:
            grade = "😐 Qoniqarli"
        else:
            grade = "❗ Qoniqarsiz"

        await query.message.reply_text(
            f"{feedback}\n\n"
            f"━━━━━━━━━━━━━━━━\n"
            f"🏁 *Test yakunlandi!*\n\n"
            f"📊 Natija: *{score}/{total}* ({pct}%)\n"
            f"Baho: {grade}\n\n"
            f"Qayta urinish uchun /start bosing.",
            parse_mode="Markdown",
        )
        del user_sessions[user_id]
    else:
        await query.message.reply_text(feedback, parse_mode="Markdown")
        await _send_question(query.message, user_id)


# ---- /score ----
async def cmd_score(update: Update, context: ContextTypes.DEFAULT_TYPE):
    s = user_sessions.get(update.effective_user.id)
    if s:
        await update.message.reply_text(
            f"📊 Hozirgi natija: *{s['score']}/{s['index']}* ta to'g'ri",
            parse_mode="Markdown",
        )
    else:
        await update.message.reply_text("Faol test yo'q. /start bosing.")


# ---- /yordam ----
async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 *Buyruqlar:*\n"
        "/start — yangi test boshlash\n"
        "/score — joriy natijani ko'rish\n"
        "/yordam — yordam\n\n"
        "Har bir savolda 4 ta variant beriladi.\n"
        "To'g'ri javobni tanlang!",
        parse_mode="Markdown",
    )


# ============================================================
#  4. BOTNI ISHGA TUSHURISH
# ============================================================
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start",   cmd_start))
    app.add_handler(CommandHandler("score",   cmd_score))
    app.add_handler(CommandHandler("yordam",  cmd_help))
    app.add_handler(CallbackQueryHandler(cb_start_quiz, pattern="^quiz_"))
    app.add_handler(CallbackQueryHandler(cb_answer,     pattern="^ans_"))

    print("✅ Bot ishga tushdi! Toxtatish uchun Ctrl+C bosing.")
    app.run_polling()


if __name__ == "__main__":
    main()
