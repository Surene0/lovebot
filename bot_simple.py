import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, CallbackContext
import asyncio
import random

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Твой токен (замени на свой!)
BOT_TOKEN = "ВАШ_ТОКЕН_ЗДЕСЬ"

# БОЛЬШОЙ список фраз
PHRASES = [
    "🇷🇺 Русский: Я тебя люблю",
    "🇺🇸 English: I love you",
    "🇪🇸 Español: Te amo",
    "🇫🇷 Français: Je t'aime",
    "🇩🇪 Deutsch: Ich liebe dich",
    "🇮🇹 Italiano: Ti amo",
    "🇨🇳 中文: 我爱你",
    "🇯🇵 日本語: 愛してる",
    "🇰🇷 한국어: 사랑해",
    "🇵🇹 Português: Eu te amo",
    "🇳🇱 Nederlands: Ik hou van je",
    "🇵🇱 Polski: Kocham cię",
    "🇺🇦 Українська: Я тебе кохаю",
    "🇧🇾 Беларуская: Я цябе кахаю",
    "🇨🇿 Čeština: Miluji tě",
    "🇸🇰 Slovenčina: Ľúbim ťa",
    "🇭🇷 Hrvatski: Volim te",
    "🇷🇸 Srpski: Волим те",
    "🇧🇬 Български: Обичам те",
    "🇬🇷 Ελληνικά: Σ'αγαπώ",
    "🇹🇷 Türkçe: Seni seviyorum",
    "🇦🇪 العربية: أحبك",
    "🇮🇱 עברית: אני אוהב אותך",
    "🇮🇳 हिन्दी: मैं तुमसे प्यार करता हूँ",
    "🇹🇭 ไทย: ฉันรักคุณ",
    "🇻🇳 Tiếng Việt: Anh yêu em",
    "🇮🇩 Bahasa Indonesia: Aku cinta kamu",
    "🇵🇭 Filipino: Mahal kita",
    "🇲🇾 Bahasa Melayu: Saya sayang awak",
    "🇫🇮 Suomi: Minä rakastan sinua",
    "🇸🇪 Svenska: Jag älskar dig",
    "🇳🇴 Norsk: Jeg elsker deg",
    "🇩🇰 Dansk: Jeg elsker dig",
    "🇮🇸 Íslenska: Ég elska þig",
    "🇭🇺 Magyar: Szeretlek",
    "🇷🇴 Română: Te iubesc",
    "🇱🇹 Lietuvių: Aš tave myliu",
    "🇱🇻 Latviešu: Es tevi mīlu",
    "🇪🇪 Eesti: Ma armastan sind",
    "🇦🇱 Shqip: Të dua",
    "🇦🇲 Հայերեն: Ես քեզ սիրում եմ",
    "🇬🇪 ქართული: მე შენ მიყვარხარ",
    "🇦🇿 Azərbaycanca: Səni sevirəm",
    "🇰🇿 Қазақша: Мен сені сүйемін",
    "🇺🇿 O'zbekcha: Men seni sevaman",
    "🇲🇳 Монгол: Би чамд хайртай",
    "🇱🇰 සිංහල: මම ඔයාට ආදරෙයි",
    "🇳🇵 नेपाली: म तिमीलाई माया गर्छु",
    "🇧🇩 বাংলা: আমি তোমায় ভালোবাসি",
    "🇵🇰 اردو: مجھے تم سے محبت ہے",
    "🇮🇷 فارسی: دوستت دارم",
    "🇪🇬 العربية (مصر): بحبك",
    "🇲🇦 العربية (المغرب): نتيما نبحبو فيك",
    "🇹🇳 العربية (تونس): نحبك",
    "🇸🇦 العربية (السعودية): أحبك",
    "🇸🇾 العربية (سوريا): بحبك",
    "🇮🇶 العربية (العراق): احبج",
    "🇯🇴 العربية (الأردن): بحبك",
    "🇱🇧 العربية (لبنان): بحبك",
    "🇵🇸 العربية (فلسطين): بحبك",
    "🇾🇪 العربية (اليمن): احبك",
    "🇴🇲 العربية (عمان): احبج",
    "🇶🇦 العربية (قطر): احبج",
    "🇦🇪 العربية (الإمارات): احبج",
    "🇧🇭 العربية (البحرين): احبج",
    "🇰🇼 العربية (الكويت): احبج",
    "🇹🇯 Тоҷикӣ: Ман туро дӯст медорам",
    "🇰🇬 Кыргызча: Мен сени сүйөм",
    "🇹🇲 Türkmençe: Men seni söýýärin",
    "🇲🇩 Română (Moldova): Те иубеск",
    "🇲🇪 Crnogorski: Volim te",
    "🇲🇰 Македонски: Те сакам",
    "🇸🇮 Slovenščina: Ljubim te",
    "🇧🇦 Bosanski: Volim te",
    "🇲🇹 Malti: Inħobbok",
    "🇮🇪 Gaeilge: Is breá liom tú",
    "🏴󠁧󠁢󠁷󠁬󠁳󠁿 Cymraeg: Rwy'n dy garu di",
    "🏴󠁧󠁢󠁳󠁣󠁴󠁿 Gàidhlig: Tha gaol agam ort",
    "🇨🇦 Français (Québec): Je t'aime",
    "🇧🇷 Português (Brasil): Eu te amo",
    "🇦🇷 Español (Argentina): Te amo",
    "🇨🇴 Español (Colombia): Te amo",
    "🇲🇽 Español (México): Te amo",
    "🇵🇪 Quechua: Kuyayki",
    "🇧🇴 Aymara: Munsmawa",
    "🇬🇹 K'iche': Nin saq nim la",
    "🇿🇦 Zulu: Ngiyakuthanda",
    "🇿🇦 Xhosa: Ndiyakuthanda",
    "🇰🇪 Swahili: Nakupenda",
    "🇳🇬 Yoruba: Mo nifẹ rẹ",
    "🇳🇬 Igbo: A hụrụ m gị n'anya",
    "🇪🇹 Amharic: እወድሃለሁ",
    "🇸🇳 Wolof: Dama la la",
    "🇲🇬 Malagasy: Tiako ianao",
    "🇷🇼 Kinyarwanda: Ndagukunda",
    "🇧🇮 Kirundi: Ndagukunda",
    "🇸🇸 Dinka: Ɣɛn ɛ kɔc thɛɛr",
    "🇸🇴 Soomaali: Waan ku jeclahay",
    "🇪🇷 Tigrinya: ኣፍቅረካ እየ",
    "🇩🇿 Tamazight: Ḥemmleɣ-k",
    "🇲🇷 Hassaniya: Ana bahibbik",
    "🇹🇿 Sukuma: Ninkukunda",
    "🇺🇬 Luganda: Nkwagala",
    "🇨🇩 Lingala: Nalingi yo",
    "🇨🇲 Fulfulde: Mi yiddi ma",
    "🇬🇭 Twi: Medo wo",
    "🇸🇩 Arabic (Sudan): بحبك",
    "🇱🇾 Arabic (Libya): نحبك",
    "🇲🇷 Arabic (Mauritania): نحبك",
    "🇩🇯 Arabic (Djibouti): نحبك",
    "🇸🇸 Arabic (South Sudan): نحبك",
    "🇰🇲 Comorian: Nipvandza nawe",
    "🇸🇨 Creole (Seychelles): Mon kontan ou",
    "🇲🇺 Creole (Mauritius): Mo kontan toi",
    "🇭🇹 Creole (Haiti): Mwen renmen ou",
    "🇯🇲 Patois: Mi love yuh",
    "🇹🇹 Creole (Trinidad): Ah love yuh",
    "🇧🇧 Bajan: I luv yuh",
    "🇸🇷 Sranan Tongo: Mi lobi yu",
    "🇬🇾 Creole (Guyana): Me love yuh",
    "🇫🇯 Fijian: Au domoni iko",
    "🇼🇸 Samoan: Ou te alofa ia te oe",
    "🇹🇴 Tongan: 'Oku ou 'ofa 'ia koe",
    "🇵🇬 Tok Pisin: Mi laikim yu",
    "🇵🇭 Cebuano: Gihigugma ko ikaw",
    "🇵🇭 Ilocano: Ay-ayaten ka",
    "🇵🇭 Waray: Hinihigugma ko ikaw",
    "🇵🇭 Kapampangan: Kaluguran daka",
    "🇮🇩 Javanese: Aku tresna sampeyan",
    "🇮🇩 Sundanese: Abdi bogoh ka anjeun",
    "🇮🇩 Balinese: Tiang tresna ajak ragane",
    "🇮🇳 Tamil: நான் உன்னை காதலிக்கிறேன்",
    "🇮🇳 Telugu: నేను నిన్ను ప్రేమిస్తున్నాను",
    "🇮🇳 Kannada: ನಾನು ನಿನ್ನನ್ನು ಪ್ರೀತಿಸುತ್ತೇನೆ",
    "🇮🇳 Malayalam: ഞാൻ നിന്നെ സ്നേഹിക്കുന്നു",
    "🇮🇳 Gujarati: હું તને પ્રેમ કરું છું",
    "🇮🇳 Marathi: मी तुझ्यावर प्रेम करतो",
    "🇮🇳 Punjabi: ਮੈਂ ਤੁਹਾਨੂੰ ਪਿਆਰ ਕਰਦਾ ਹਾਂ",
    "🇮🇳 Odia: ମୁଁ ତୁମକୁ ଭଲପାଏ",
    "🇮🇳 Assamese: মই তোমাক ভাল পাওঁ",
    "🇮🇳 Kashmiri: मे छुय तोहय गॅसि",
    "🇮🇳 Sindhi: مان توکان پيار ٿو ڪريان",
    "🇮🇳 Konkani: हांव तुजेर प्रीत करता",
    "🇮🇳 Maithili: हम तोहरा सँ प्रेम करैत छी",
    "🇧🇹 Dzongkha: ང་ཁྱེད་རང་ལ་དགའ་པོ་ཡོད།",
    "🇲🇲 Burmese: မင်းကိုချစ်တယ်",
    "🇰🇭 Khmer: ខ្ញុំស្រឡាញ់អ្នក",
    "🇱🇦 Lao: ຂ້ອຍຮັກເຈົ້າ",
    "🇧🇳 Malay (Brunei): Saya cinta padamu",
    "🇹🇱 Tetum: Hau hadomi o",
    "🇵🇼 Palauan: Ng diak kere omel",
    "🇲🇭 Marshallese: I jouj mour",
    "🇫🇲 Chuukese: I efóch ni ngonuk",
    "🇵🇳 Pitcairn: I lov' ye",
    "🇳🇷 Nauruan: Añu imwen et",
    "🇹🇻 Tuvaluan: Au e fiafia ia koe",
    "🇰🇮 Kiribati: I tangiriko",
    "🇼🇫 Wallisian: Ou alofa kiate koe",
    "🇵🇫 Tahitian: Ua here au ia oe",
    "🇨🇰 Māori (Cook Is): Ka aroha au kia koe",
    "🇳🇿 Māori: Kei te aroha ahau ki a koe",
    "🇦🇺 Aboriginal: Ngayu ngunhu gudhu",
    "🏴󠁧󠁢󠁥󠁮󠁧󠁿 Old English: Ic lufie þe",
    "🇻🇦 Latin: Te amo",
    "🏛️ Ancient Greek: Σε αγαπώ",
    "⛪ Church Slavonic: Азъ люблю тѧ",
    "🇦🇷 Mapudungun: Inche ñamkuymi",
    "🇧🇴 Guarani: Rohayhu",
    "🇵🇾 Guaraní (Paraguay): Rohayhu",
    "🇧🇷 Tupi: Aîub",
    "🇲🇽 Nahuatl: Nimitztlazohtla",
    "🇬🇹 Maya: In k'aatech",
    "🇧🇿 Maya (Belize): In k'aatech",
    "🇭🇳 Lenca: As yula",
    "🇳🇨 Kanak: Nyi trè èrò",
    "🇵🇫 Marquesan: Kaoha nui",
    "🇬🇵 Creole (Guadeloupe): Mi kontan ou",
    "🇲🇶 Creole (Martinique): Mi kontan ou",
    "🇬🇩 Creole (Grenada): Ah love yuh",
    "🇻🇨 Creole (St. Lucia): Mwen enmen ou",
    "🇦🇬 Creole (Antigua): Mi love yuh",
    "🇩🇲 Creole (Dominica): Mwen enmen ou",
    "🇰🇳 Creole (St. Kitts): Ah love yuh",
    "🇱🇨 Creole (St. Lucia): Mwen enmen ou",
    "🇻🇮 Creole (US Virgin Is): Mi love yuh",
    "🇵🇷 Spanish (Puerto Rico): Te amo",
    "🇩🇴 Spanish (Dominican Rep): Te amo",
    "🇨🇺 Spanish (Cuba): Te amo",
    "🇨🇷 Spanish (Costa Rica): Te amo",
    "🇵🇦 Spanish (Panama): Te amo",
    "🇭🇳 Spanish (Honduras): Te amo",
    "🇸🇻 Spanish (El Salvador): Te amo",
    "🇳🇮 Spanish (Nicaragua): Te amo",
    "🇬🇹 Spanish (Guatemala): Te amo",
    "🇧🇿 Spanish (Belize): Te amo",
    "🇧🇴 Spanish (Bolivia): Te amo",
    "🇵🇪 Spanish (Peru): Te amo",
    "🇪🇨 Spanish (Ecuador): Te amo",
    "🇨🇱 Spanish (Chile): Te amo",
    "🇦🇷 Spanish (Argentina): Te amo",
    "🇺🇾 Spanish (Uruguay): Te amo",
    "🇵🇾 Spanish (Paraguay): Te amo",
    "🇻🇪 Spanish (Venezuela): Te amo",
    "🇨🇴 Spanish (Colombia): Te amo",
    "🇵🇦 Kuna: An nued",
    "🇧🇿 Garifuna: Lidoun",
    "🇳🇮 Miskito: Yang prica sin",
    "🇨🇷 Bribri: Tö kichá",
    "🇵🇦 Emberá: Porede",
    "🇪🇨 Quechua (Ecuador): Kuyayki",
    "🇧🇴 Quechua (Bolivia): Kuyayki",
    "🇵🇪 Quechua (Peru): Kuyayki",
    "🇦🇷 Quechua (Argentina): Kuyayki",
    "🇨🇱 Mapuche: Inche ñamkuymi",
    "🇦🇷 Guaraní (Argentina): Rohayhu",
    "🇧🇷 Guaraní (Brazil): Rohayhu",
    "🇵🇾 Guaraní (Paraguay): Rohayhu",
    "🇧🇴 Aymara (Bolivia): Munsmawa",
    "🇵🇪 Aymara (Peru): Munsmawa",
    "🇨🇱 Aymara (Chile): Munsmawa",
    "🇦🇷 Aymara (Argentina): Munsmawa",
    "🇧🇴 Quechua (Bolivia): Kuyayki",
    "🇪🇨 Shuar: Wakan katsek",
    "🇵🇪 Shipibo: Ibo xobo",
    "🇧🇷 Tupi (Brazil): Aîub",
    "🇵🇾 Ava Guaraní: Rohayhu",
    "🇦🇷 Tehuelche: Ya qadaw qam",
    "🇨🇱 Rapa Nui: Ko ai au i a koe",
    "🇫🇯 Rotuman: Le fạeag 'es se",
    "🇼🇸 Gagana Samoa: Ou te alofa ia te oe",
    "🇹🇴 Lea faka-Tonga: 'Oku ou 'ofa 'ia koe",
    "🇨🇰 Māori Kūki 'Āirani: Ka aroha au kia koe",
    "🇹🇻 Gana Tuvalu: Au e fiafia ia koe",
    "🇫🇲 Chuukese: I efóch ni ngonuk",
    "🇵🇼 Palauan: Ng diak kere omel",
    "🇲🇭 Kajin M̧ajeļ: I jouj mour",
    "🇳🇷 Dorerin Naoero: Añu imwen et",
    "🇰🇮 Taetae ni Kiribati: I tangiriko",
    "🇼🇫 Fakauvea: Ou alofa kiate koe",
    "🇵🇫 Reo Tahiti: Ua here au ia oe",
    "🇳🇨 Drubea: Nyi trè èrò",
    "🇳🇨 Nengone: E kuni hna e",
    "🇳🇨 Paicî: Kââ nôô mwââ",
    "🇳🇨 Ajië: Kââ nôô mwââ",
    "🇻🇺 Bislama: Mi lavem yu",
    "🇸🇧 Pijin: Mi lavem iu",
    "🇵🇬 Tok Pisin (PNG): Mi laikim yu",
    "🇮🇩 Bahasa Indonesia: Aku cinta kamu",
    "🇹🇱 Tetun: Hau hadomi o",
    "🇵🇭 Filipino: Mahal kita",
    "🇲🇾 Bahasa Malaysia: Saya sayang awak",
    "🇸🇬 Bahasa Melayu (Singapura): Saya sayang awak",
    "🇧🇳 Bahasa Melayu (Brunei): Saya cinta padamu",
    "🇹🇭 ภาษาไทย: ฉันรักคุณ",
    "🇱🇦 ພາສາລາວ: ຂ້ອຍຮັກເຈົ້າ",
    "🇰🇭 ភាសាខ្មែរ: ខ្ញុំស្រឡាញ់អ្នក",
    "🇲🇲 မြန်မာစာ: မင်းကိုချစ်တယ်",
    "🇧🇩 বাংলা ভাষা: আমি তোমায় ভালোবাসি",
    "🇮🇳 हिंदी: मैं तुमसे प्यार करता हूँ",
    "🇵🇰 اردو: مجھے تم سے محبت ہے",
    "🇮🇷 فارسی: دوستت دارم",
    "🇦🇫 دری: زه تا سره مینه لرم",
    "🇹🇯 Тоҷикӣ: Ман туро дӯст медорам",
    "🇺🇿 O'zbekcha: Men seni sevaman",
    "🇰🇿 Қазақ тілі: Мен сені сүйемін",
    "🇰🇬 Кыргыз тили: Мен сени сүйөм",
    "🇹🇲 Türkmen dili: Men seni söýýärin",
    "🇦🇿 Azərbaycan dili: Səni sevirəm",
    "🇬🇪 ქართული ენა: მე შენ მიყვარხარ",
    "🇦🇲 Հայերեն լեզու: Ես քեզ սիրում եմ",
]

# Словарь для хранения состояния пользователей
user_states = {}


async def start(update: Update, context: CallbackContext):
    """Команда /start"""
    await update.message.reply_text(
        "❤️ Привет! Я Бот Любви\n"
        "Я знаю 'Я тебя люблю' на 250+ языках!\n\n"
        "/on - включить (каждые 3 часа)\n"
        "/off - выключить\n"
        "/now - получить фразу сейчас\n"
        "/stats - статистика"
    )


async def turn_on(update: Update, context: CallbackContext):
    """Включить бота"""
    chat_id = update.effective_chat.id
    user_states[chat_id] = True

    await update.message.reply_text(
        "✅ Бот включен!\n"
        "Каждые 3 часа буду присылать 'Я тебя люблю' на новом языке.\n"
        f"Всего языков: {len(PHRASES)}"
    )

    # Запускаем отправку сообщений
    asyncio.create_task(send_messages(update, context))


async def turn_off(update: Update, context: CallbackContext):
    """Выключить бота"""
    chat_id = update.effective_chat.id
    user_states[chat_id] = False
    await update.message.reply_text("❌ Бот выключен")


async def send_now(update: Update, context: CallbackContext):
    """Отправить фразу сейчас"""
    phrase = random.choice(PHRASES)
    await update.message.reply_text(phrase)


async def stats(update: Update, context: CallbackContext):
    """Статистика"""
    await update.message.reply_text(
        f"📊 Статистика:\n"
        f"Всего языков: {len(PHRASES)}\n"
        f"Интервал: 3 часа\n"
        f"Включен: {'Да' if user_states.get(update.effective_chat.id) else 'Нет'}"
    )


async def send_messages(update: Update, context: CallbackContext):
    """Цикл отправки сообщений"""
    chat_id = update.effective_chat.id
    sent_count = 0

    while user_states.get(chat_id, False):
        try:
            phrase = PHRASES[sent_count % len(PHRASES)]
            await context.bot.send_message(chat_id=chat_id, text=phrase)
            sent_count += 1
            await asyncio.sleep(10800)  # Ждем 30 секунд

        except Exception as e:
            logger.error(f"Ошибка: {e}")
            break


def main():
    """Запуск бота"""
    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()

    # Добавляем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("on", turn_on))
    application.add_handler(CommandHandler("off", turn_off))
    application.add_handler(CommandHandler("now", send_now))
    application.add_handler(CommandHandler("stats", stats))
    application.add_handler(CommandHandler("help", start))

    # Запускаем бота
    print("=" * 50)
    print(f"Бот запущен! Языков: {len(PHRASES)}")
    print("Напиши /start в Telegram")
    print("=" * 50)

    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()