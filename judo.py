

import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

level_menu = [
    ["🟢 مبتدی", "🟡 متوسط", "🔴 حرفه‌ای"]
]

main_menu = [
    ["🥋 آموزش فنون جودو", "🎖 اطلاعات کمربندها"],
    ["💪 برنامه تمرینی", "📋 قوانین مسابقات"],
    ["🤼 آموزش خاک و نه‌وازا"]
]

technique_menu = [
    ["🤚 فنون دست"],
    ["🦵 فنون پا"],
    ["🌀 فنون لگن"],
    ["🔄 فنون فداکاری"],
    ["🤼 فنون خاک"],
    ["🔙 بازگشت به منوی اصلی"]
]
technique_categories = {

    "🤚 فنون دست": [
        "سئوی‌ناگه (Seoi Nage)",
        "ایپون سئوی‌ناگه (Ippon Seoi Nage)",
        "موروته سئوی‌ناگه (Morote Seoi Nage)",
        "اری سئوی‌ناگه (Eri Seoi Nage)",
        "سئوی‌اوتوشی (Seoi Otoshi)",
        "تای‌اوتوشی (Tai Otoshi)",
        "اوکی‌اوتوشی (Uki Otoshi)",
        "سومی‌اوتوشی (Sumi Otoshi)",
        "کاتاگوروما (Kata Guruma)",
        "سوکویی‌ناگه (Sukui Nage)",
        "ته‌گوروما (Te Guruma)",
        "اوبی‌اوتوشی (Obi Otoshi)",
        "یاما‌آراشی (Yama Arashi)",
        "کوچیکی‌تائوشی (Kuchiki Taoshi)",
        "کیبیسو‌گائشی (Kibisu Gaeshi)",
        "ریوآشی‌دوری (Ryo Ashi Dori)",
        "موروتِه‌گاری (Morote Gari)",
        "کاتا‌سئوی‌ناگه (Kata Seoi Nage)",
        "سئوی‌ناگه دو دست (Two-hand Seoi Nage)",
        "تای‌اوتوشی کلاسیک (Classic Tai Otoshi)"
    ],

    "🦵 فنون پا": [
        "اوچی‌ماتا (Uchi Mata)",
        "اوسوتو‌گاری (Osoto Gari)",
        "اوسوتو‌گوروما (Osoto Guruma)",
        "اوسوتو‌اوتوشی (Osoto Otoshi)",
        "اوچی‌گاری (Ouchi Gari)",
        "کوچی‌گاری (Kouchi Gari)",
        "کوسوتو‌گاری (Kosoto Gari)",
        "کوسوتو‌گاکه (Kosoto Gake)",
        "دِآشی‌هارای (De Ashi Harai)",
        "اوکوری‌آشی‌هارای (Okuri Ashi Harai)",
        "ساسائه‌تسوریکومی‌آشی (Sasae Tsurikomi Ashi)",
        "هیزاگوروما (Hiza Guruma)",
        "آشی‌گوروما (Ashi Guruma)",
        "هارای‌تسوریکومی‌آشی (Harai Tsurikomi Ashi)",
        "کوسوتو‌گوروما (Kosoto Guruma)",
        "اوسوتو‌گاکه (Osoto Gake)",
        "اوسوتو‌ماکیکومی (Osoto Makikomi)",
        "اوچی‌ماتا‌ساکا‌اوتوشی (Uchi Mata Sukashi)",
        "هارای‌گاکه (Harai Gake)",
        "هارای‌تای‌اوتوشی (Harai Tai Otoshi)",
        "کوچی‌گائشی (Kouchi Gaeshi)",
        "اوچی‌گائشی (Uchi Gaeshi)",
        "اوسوتو‌گائشی (Osoto Gaeshi)",
        "تسوبامه‌گائشی (Tsubame Gaeshi)",
        "اوتشی‌ماتا‌گائشی (Uchi Mata Gaeshi)",
        "آشی‌هارای (Ashi Harai)",
        "کوچی‌ماکیکومی (Kouchi Makikomi)",
        "اوسوتو‌تسوریکومی (Osoto Tsurikomi)",
        "کوسوتو‌گاری‌گائشی (Kosoto Gari Gaeshi)",
        "اوچی‌ماتا‌ماکیکومی (Uchi Mata Makikomi)"
    ],

    "🌀 فنون لگن": [
        "اوگو‌شی (O Goshi)",
        "کوشی‌گوروما (Koshi Guruma)",
        "هارای‌گوشی (Harai Goshi)",
        "تسوری‌گوشی (Tsuri Goshi)",
        "تسوری‌کومی‌گوشی (Tsurikomi Goshi)",
        "هانه‌گوشی (Hane Goshi)",
        "اوچی‌ماتا‌ماکیکومی (Uchi Mata Makikomi)",
        "او‌تسوری‌گوشی (O Tsuri Goshi)",
        "کوچی‌میکی‌کومی‌گوشی (Kuchiki Goshi)",
        "او‌گوروما (O Guruma)",
        "او‌گوشی‌ماکیکومی (O Goshi Makikomi)",
        "هارای‌ماکیکومی (Harai Makikomi)",
        "هانه‌ماکیکومی (Hane Makikomi)",
        "کوشی‌اوتوشی (Koshi Otoshi)",
        "تسوری‌گوشی‌ماکیکومی (Tsuri Goshi Makikomi)",
        "کاتا‌گوروما (Kata Guruma)",
        "هارای‌گوشی‌گائشی (Harai Goshi Gaeshi)",
        "اوچی‌ماتا‌گوشی (Uchi Mata Goshi)",
        "کوشی‌گائشی (Koshi Gaeshi)",
        "او‌گوشی‌گائشی (O Goshi Gaeshi)"
    ],

    "🔄 فنون فداکاری": [
        "توموئه‌ناگه (Tomoe Nage)",
        "سومی‌گائه (Sumi Gaeshi)",
        "اورا‌ناگه (Ura Nage)",
        "یوکو‌اوتوشی (Yoko Otoshi)",
        "تانی‌اوتوشی (Tani Otoshi)",
        "اوکی‌وازا (Uki Waza)",
        "یوکو‌گاکه (Yoko Gake)",
        "یوکو‌گوروما (Yoko Guruma)",
        "یوکو‌واکارِه (Yoko Wakare)",
        "دَکی‌واکارِه (Daki Wakare)",
        "هیکیکومی‌گائشی (Hikikomi Gaeshi)",
        "یوکو‌تاموئه‌ناگه (Yoko Tomoe Nage)",
        "کانی‌ماکیکومی (Kani Makikomi)",
        "سوکویی‌ناگه فداکاری (Sukui Nage)",
        "کاتاسو‌گائه (Kata Seoi Sutemi)"
    ],

    "🤼 فنون خاک": [
        "کسـاگاتامه (Kesa Gatame)",
        "کاتـاگاتامه (Kata Gatame)",
        "کامیشیهوگاتامه (Kami Shiho Gatame)",
        "کوزوره‌کامیشیهوگاتامه (Kuzure Kami Shiho Gatame)",
        "یوکوشیهوگاتامه (Yoko Shiho Gatame)",
        "تاتشیهوگاتامه (Tate Shiho Gatame)",
        "کوزوره‌کسـاگاتامه (Kuzure Kesa Gatame)",
        "اورشیهوگاتامه (Ura Shiho Gatame)",
        "اوسائه‌کومی (Osaekomi)",
        "کاتاها‌جیمه (Kataha Jime)",
        "هداکا‌جیمه (Hadaka Jime)",
        "گیاکو‌جوجی‌جیمه (Gyaku Juji Jime)",
        "نامی‌جوجی‌جیمه (Nami Juji Jime)",
        "اوده‌گاراتامه (Ude Garami)",
        "جوجی‌گاتامه (Juji Gatame)"
    ]

}



technique_details = {}

# محتوای اختصاصی فنون دست
hand_notes = {
    "سئوی‌ناگه (Seoi Nage)": {
        "description": "یکی از فنون معروف پرتابی جودو از گروه ته‌وازا است.",
        "application": "برای ایجاد فرصت پرتاب در مبارزه ایستاده استفاده می‌شود.",
        "focus": "تعادل، هماهنگی بدن و کنترل حریف."
    },
    "ایپون سئوی‌ناگه (Ippon Seoi Nage)": {
        "description": "گونه‌ای از سئوی‌ناگه با کنترل متفاوت دست حریف است.",
        "application": "یکی از فنون شناخته‌شده برای حمله در فاصله نزدیک.",
        "focus": "کنترل ایمن دست و هماهنگی حرکتی."
    },
    "موروته سئوی‌ناگه (Morote Seoi Nage)": {
        "description": "نوعی سئوی‌ناگه با مشارکت هر دو دست در کنترل حریف.",
        "application": "ایجاد فرصت حمله در مبارزه ایستاده.",
        "focus": "هماهنگی دست‌ها، تعادل و زمان‌بندی."
    },
    "اری سئوی‌ناگه (Eri Seoi Nage)": {
        "description": "گونه‌ای از فنون سئوی‌ناگه با تأکید بر کنترل یقه.",
        "application": "استفاده از کنترل بالاتنه در مبارزه.",
        "focus": "کنترل یقه و حفظ تعادل."
    },
    "سئوی‌اوتوشی (Seoi Otoshi)": {
        "description": "فنی از خانواده سئوی‌ناگه با ویژگی‌های متمایز در اجرای پرتاب.",
        "application": "ایجاد فرصت پرتاب در شرایط مناسب مبارزه.",
        "focus": "تعادل، هماهنگی و کنترل."
    },
    "تای‌اوتوشی (Tai Otoshi)": {
        "description": "یکی از فنون شناخته‌شده گروه ته‌وازا در جودو.",
        "application": "استفاده از کنترل و زمان‌بندی برای ایجاد فرصت پرتاب.",
        "focus": "فاصله‌سنجی و تعادل."
    },
    "اوکی‌اوتوشی (Uki Otoshi)": {
        "description": "فنی از خانواده ته‌وازا با تأکید بر برهم‌زدن تعادل.",
        "application": "استفاده از حرکت و تعادل حریف در مبارزه.",
        "focus": "زمان‌بندی و کنترل."
    },
    "سومی‌اوتوشی (Sumi Otoshi)": {
        "description": "از فنون دست جودو با ویژگی هدایت تعادل حریف.",
        "application": "ایجاد فرصت حمله با استفاده از حرکت حریف.",
        "focus": "هماهنگی دست‌ها و تشخیص زمان مناسب."
    },
    "کاتاگوروما (Kata Guruma)": {
        "description": "فن شناخته‌شده‌ای از خانواده ته‌وازا.",
        "application": "یکی از فنون متنوع حمله در مبارزه ایستاده.",
        "focus": "کنترل بدن و رعایت مقررات مسابقات."
    },
    "سوکویی‌ناگه (Sukui Nage)": {
        "description": "فنی از خانواده ته‌وازا که در طبقه فنون دست قرار می‌گیرد.",
        "application": "یکی از گزینه‌های حمله در شرایط خاص مبارزه.",
        "focus": "کنترل و حفظ ایمنی هر دو ورزشکار."
    },
    "ته‌گوروما (Te Guruma)": {
        "description": "از فنون شناخته‌شده خانواده ته‌وازا.",
        "application": "در منابع آموزشی جودو به‌عنوان یک فن پرتابی معرفی می‌شود.",
        "focus": "شناخت مقررات و کنترل بدن."
    },
    "اوبی‌اوتوشی (Obi Otoshi)": {
        "description": "فنی از گروه ته‌وازا با نقش کنترل ناحیه کمربند.",
        "application": "شناخت تنوع فنون پرتابی جودو.",
        "focus": "کنترل و زمان‌بندی."
    },
    "یاما‌آراشی (Yama Arashi)": {
        "description": "یکی از فنون شناخته‌شده و تاریخی جودو.",
        "application": "در آموزش تاریخچه و تنوع فنون پرتابی بررسی می‌شود.",
        "focus": "شناخت طبقه‌بندی و اصول ایمنی."
    },
    "کوچیکی‌تائوشی (Kuchiki Taoshi)": {
        "description": "از فنون گروه ته‌وازا در جودو.",
        "application": "شناخت روش‌های متنوع ایجاد فرصت حمله.",
        "focus": "رعایت مقررات و کنترل حرکات."
    },
    "کیبیسو‌گائشی (Kibisu Gaeshi)": {
        "description": "فنی از خانواده ته‌وازا.",
        "application": "یکی از فنون شناخته‌شده در منابع آموزشی جودو.",
        "focus": "زمان‌بندی و ایمنی."
    },
    "ریوآشی‌دوری (Ryo Ashi Dori)": {
        "description": "از فنون تاریخی و شناخته‌شده جودو.",
        "application": "برای شناخت تنوع فنون در منابع جودو بررسی می‌شود.",
        "focus": "بررسی مقررات مسابقات."
    },
    "موروتِه‌گاری (Morote Gari)": {
        "description": "فنی از خانواده ته‌وازا.",
        "application": "در تاریخچه و طبقه‌بندی فنون جودو بررسی می‌شود.",
        "focus": "توجه به محدودیت‌های قوانین مسابقات."
    },
    "کاتا‌سئوی‌ناگه (Kata Seoi Nage)": {
        "description": "گونه‌ای از خانواده سئوی‌ناگه.",
        "application": "یکی از انواع حمله در مبارزه ایستاده.",
        "focus": "هماهنگی بدن و کنترل."
    },
    "سئوی‌ناگه دو دست (Two-hand Seoi Nage)": {
        "description": "عنوانی توصیفی برای گونه دو دستی سئوی‌ناگه.",
        "application": "شناخت تفاوت انواع کنترل در خانواده سئوی‌ناگه.",
        "focus": "هماهنگی دست‌ها و تعادل."
    },
    "تای‌اوتوشی کلاسیک (Classic Tai Otoshi)": {
        "description": "عنوان آموزشی برای شکل کلاسیک تای‌اوتوشی.",
        "application": "مطالعه یکی از فنون پایه و شناخته‌شده ته‌وازا.",
        "focus": "تعادل، زمان‌بندی و کنترل."
    }
}

# محتوای اختصاصی فنون پا
foot_notes = {
    "اوچی‌ماتا (Uchi Mata)": {
        "description": "یکی از فنون شناخته‌شده آشی‌وازا در جودو است.",
        "application": "برای ایجاد فرصت پرتاب در مبارزه ایستاده استفاده می‌شود.",
        "focus": "تعادل، زمان‌بندی و هماهنگی حرکتی."
    },
    "اوسوتو‌گاری (Osoto Gari)": {
        "description": "از فنون پایه و مهم خانواده آشی‌وازا است.",
        "application": "در مبارزه ایستاده برای برهم‌زدن تعادل حریف بررسی می‌شود.",
        "focus": "کنترل، زمان‌بندی و وضعیت بدن."
    },
    "اوسوتو‌گوروما (Osoto Guruma)": {
        "description": "فنی از خانواده فنون پای جودو است.",
        "application": "برای شناخت تنوع فنون پرتابی پا مطالعه می‌شود.",
        "focus": "تعادل و هماهنگی بدن."
    },
    "اوسوتو‌اوتوشی (Osoto Otoshi)": {
        "description": "یکی از فنون شناخته‌شده خانواده آشی‌وازا است.",
        "application": "در مبارزه ایستاده کاربرد آموزشی دارد.",
        "focus": "کنترل و زمان‌بندی."
    },
    "اوچی‌گاری (Ouchi Gari)": {
        "description": "از فنون پرکاربرد خانواده آشی‌وازا است.",
        "application": "برای شناخت روش‌های ایجاد فرصت حمله بررسی می‌شود.",
        "focus": "تعادل و هماهنگی حرکتی."
    },
    "کوچی‌گاری (Kouchi Gari)": {
        "description": "فنی از خانواده آشی‌وازا و مرتبط با حملات پای جودو است.",
        "application": "در ترکیب‌های آموزشی جودو بررسی می‌شود.",
        "focus": "تشخیص زمان مناسب و کنترل."
    },
    "کوسوتو‌گاری (Kosoto Gari)": {
        "description": "یکی از فنون شناخته‌شده پای جودو است.",
        "application": "در مبارزه ایستاده و ترکیب فنون بررسی می‌شود.",
        "focus": "تعادل و زمان‌بندی."
    },
    "کوسوتو‌گاکه (Kosoto Gake)": {
        "description": "از فنون خانواده آشی‌وازا است.",
        "application": "برای شناخت تنوع فنون پای جودو آموزش داده می‌شود.",
        "focus": "کنترل و رعایت ایمنی."
    },
    "دِآشی‌هارای (De Ashi Harai)": {
        "description": "فنی از گروه آشی‌وازا با اهمیت زمان‌بندی.",
        "application": "در آموزش جابه‌جایی و حمله در مبارزه ایستاده بررسی می‌شود.",
        "focus": "زمان‌بندی و تشخیص حرکت حریف."
    },
    "اوکوری‌آشی‌هارای (Okuri Ashi Harai)": {
        "description": "یکی از فنون شناخته‌شده جاروب پا در جودو است.",
        "application": "در تمرین هماهنگی حرکت و تعادل کاربرد آموزشی دارد.",
        "focus": "هماهنگی و زمان‌بندی."
    },
    "ساسائه‌تسوریکومی‌آشی (Sasae Tsurikomi Ashi)": {
        "description": "از فنون آشی‌وازا با نقش مهم کنترل تعادل است.",
        "application": "برای شناخت اصول تعادل در مبارزه ایستاده بررسی می‌شود.",
        "focus": "کنترل و هماهنگی."
    },
    "هیزاگوروما (Hiza Guruma)": {
        "description": "یکی از فنون کلاسیک خانواده آشی‌وازا است.",
        "application": "در آموزش اصول تعادل و حرکت بررسی می‌شود.",
        "focus": "زمان‌بندی و کنترل."
    },
    "آشی‌گوروما (Ashi Guruma)": {
        "description": "فنی شناخته‌شده از خانواده فنون پا است.",
        "application": "برای شناخت فنون چرخشی جودو مطالعه می‌شود.",
        "focus": "تعادل و هماهنگی بدن."
    },
    "هارای‌تسوریکومی‌آشی (Harai Tsurikomi Ashi)": {
        "description": "از فنون جاروب پای جودو است.",
        "application": "در تمرین فنون ایستاده و کنترل تعادل بررسی می‌شود.",
        "focus": "زمان‌بندی و هماهنگی."
    },
    "کوسوتو‌گوروما (Kosoto Guruma)": {
        "description": "از فنون خانواده آشی‌وازا محسوب می‌شود.",
        "application": "در شناخت تنوع فنون پا مطالعه می‌شود.",
        "focus": "کنترل و تعادل."
    },
    "اوسوتو‌گاکه (Osoto Gake)": {
        "description": "یکی از فنون شناخته‌شده خانواده آشی‌وازا است.",
        "application": "در آموزش مبارزه ایستاده بررسی می‌شود.",
        "focus": "زمان‌بندی و کنترل."
    },
    "اوسوتو‌ماکیکومی (Osoto Makikomi)": {
        "description": "فنی از خانواده ماکیکومی در جودو است.",
        "application": "برای شناخت تنوع فنون پرتابی مطالعه می‌شود.",
        "focus": "کنترل بدن و رعایت ایمنی."
    },
    "اوچی‌ماتا‌ساکا‌اوتوشی (Uchi Mata Sukashi)": {
        "description": "فنی مرتبط با واکنش و خنثی‌سازی حمله اوچی‌ماتا است.",
        "application": "در آموزش دفاع و واکنش در جودو بررسی می‌شود.",
        "focus": "تشخیص حرکت و حفظ تعادل."
    },
    "هارای‌گاکه (Harai Gake)": {
        "description": "از فنون شناخته‌شده خانواده آشی‌وازا است.",
        "application": "در شناخت فنون پرتابی و ترکیب‌ها بررسی می‌شود.",
        "focus": "هماهنگی و زمان‌بندی."
    },
    "هارای‌تای‌اوتوشی (Harai Tai Otoshi)": {
        "description": "عنوانی ترکیبی در خانواده فنون پرتابی جودو است.",
        "application": "برای بررسی ارتباط فنون مختلف مطالعه می‌شود.",
        "focus": "شناخت دقیق طبقه‌بندی فن."
    },
    "کوچی‌گائشی (Kouchi Gaeshi)": {
        "description": "فنی از خانواده واکنش‌ها و ضدحمله‌های جودو است.",
        "application": "در آموزش شناخت موقعیت‌های ضدحمله بررسی می‌شود.",
        "focus": "تشخیص زمان و کنترل."
    },
    "اوچی‌گائشی (Uchi Gaeshi)": {
        "description": "عنوانی برای یک واکنش متقابل در فنون جودو است.",
        "application": "در مطالعه ضدحمله‌ها بررسی می‌شود.",
        "focus": "زمان‌بندی و تعادل."
    },
    "اوسوتو‌گائشی (Osoto Gaeshi)": {
        "description": "از فنون واکنشی و ضدحمله‌ای جودو است.",
        "application": "برای شناخت دفاع و ضدحمله مطالعه می‌شود.",
        "focus": "کنترل و تشخیص موقعیت."
    },
    "تسوبامه‌گائشی (Tsubame Gaeshi)": {
        "description": "یکی از فنون شناخته‌شده واکنشی جودو است.",
        "application": "در آموزش دفاع و ضدحمله بررسی می‌شود.",
        "focus": "زمان‌بندی و هماهنگی."
    },
    "اوتشی‌ماتا‌گائشی (Uchi Mata Gaeshi)": {
        "description": "فنی از خانواده ضدحمله‌های جودو است.",
        "application": "برای شناخت واکنش به حملات ایستاده مطالعه می‌شود.",
        "focus": "تعادل و تشخیص حرکت."
    },
    "آشی‌هارای (Ashi Harai)": {
        "description": "عنوانی عمومی برای فنون جاروب پا است.",
        "application": "در شناخت اصول فنون پای جودو بررسی می‌شود.",
        "focus": "زمان‌بندی و هماهنگی."
    },
    "کوچی‌ماکیکومی (Kouchi Makikomi)": {
        "description": "عنوانی ترکیبی در خانواده فنون جودو است.",
        "application": "برای شناخت تنوع فنون ترکیبی مطالعه می‌شود.",
        "focus": "کنترل و ایمنی."
    },
    "اوسوتو‌تسوریکومی (Osoto Tsurikomi)": {
        "description": "عنوانی ترکیبی مرتبط با خانواده اوسوتو است.",
        "application": "در بررسی تنوع فنون ایستاده مطالعه می‌شود.",
        "focus": "شناخت طبقه‌بندی و هماهنگی."
    },
    "کوسوتو‌گاری‌گائشی (Kosoto Gari Gaeshi)": {
        "description": "عنوانی مرتبط با واکنش و ضدحمله در خانواده کوسوتو است.",
        "application": "برای شناخت موقعیت‌های دفاعی و ضدحمله بررسی می‌شود.",
        "focus": "تعادل و زمان‌بندی."
    },
    "اوچی‌ماتا‌ماکیکومی (Uchi Mata Makikomi)": {
        "description": "گونه‌ای از خانواده فنون ماکیکومی مرتبط با اوچی‌ماتا است.",
        "application": "در شناخت انواع فنون پرتابی جودو بررسی می‌شود.",
        "focus": "کنترل بدن و ایمنی."
    }
}

# توضیحات پایه متناسب با هر دسته برای سایر فنون
category_notes = {
    "🦵 فنون پا": {
        "description": "این فن در خانواده فنون آشی‌وازا (Ashi-waza) قرار دارد.",
        "application": "در مبارزه ایستاده برای ایجاد فرصت حمله و برهم‌زدن تعادل بررسی می‌شود.",
        "focus": "شناخت تعادل، زمان‌بندی و هماهنگی حرکتی."
    },
    "🌀 فنون لگن": {
        "description": "این فن در خانواده کوشی‌وازا (Koshi-waza) قرار دارد.",
        "application": "در مبارزه ایستاده و در چارچوب فنون مبتنی بر کنترل لگن بررسی می‌شود.",
        "focus": "تعادل، هماهنگی بدن و کنترل ایمن."
    },
    "🔄 فنون فداکاری": {
        "description": "این فن در خانواده سوتِمی‌وازا (Sutemi-waza) قرار دارد.",
        "application": "از فنون تخصصی جودو در شرایط خاص مبارزه است.",
        "focus": "شناخت خطرات، کنترل بدن و یادگیری زیر نظر مربی."
    },
    "🤼 فنون خاک": {
        "description": "این فن در خانواده نه‌وازا (Ne-waza) قرار دارد.",
        "application": "در مبارزه خاک و کنترل موقعیت بررسی می‌شود.",
        "focus": "کنترل، رعایت قوانین و ایمنی حریف."
    }
}

# ساخت اطلاعات برای تمام فنون

technique_details = {}

for category, techniques in technique_categories.items():
    for technique in techniques:
        if technique in hand_notes:
            note = hand_notes[technique]
        elif technique in foot_notes:
            note = foot_notes[technique]
        else:
            note = category_notes.get(category, {
                "description": "این فن یکی از موضوعات آموزشی جودو است.",
                "application": "برای شناخت بهتر فنون جودو مطالعه می‌شود.",
                "focus": "شناخت اصول فنی و ایمنی."
            })

        technique_details[technique] = {
            "category": category,
            "description": note["description"],
            "application": note["application"],
            "focus": note["focus"],
            "safety": (
                "⚠️ آموزش عملی باید با نظارت مربی واجد صلاحیت، "
                "روی تشک استاندارد و با رعایت اصول ایمنی انجام شود."
            )
        }


      

level_names = {
    "🟢 مبتدی": "مبتدی",
    "🟡 متوسط": "متوسط",
    "🔴 حرفه‌ای": "حرفه‌ای"
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()

    await update.message.reply_text(
        "سلام قهرمان! 🥋\n"
        "به دستیار تخصصی جودو خوش اومدی!\n\n"
        "اول سطح جودوی خودت رو انتخاب کن:",
        reply_markup=ReplyKeyboardMarkup(
            level_menu,
            resize_keyboard=True
        )
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🥋 به دستیار جودو خوش اومدی!\n"
        "برای شروع /start رو بزن.\n"
        "می‌تونی از منوی ربات آموزش فنون، کمربندها، "
        "برنامه تمرینی، قوانین و نه‌وازا رو ببینی."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text in level_names:
        context.user_data["level"] = level_names[text]

        await update.message.reply_text(
            f"عالیه قهرمان! 💪\n"
            f"سطح انتخابی تو: {level_names[text]}\n\n"
            "حالا یکی از بخش‌های زیر رو انتخاب کن:",
            reply_markup=ReplyKeyboardMarkup(
                main_menu,
                resize_keyboard=True
            )
        )
        return

    if "level" not in context.user_data:
        await update.message.reply_text(
            "اول سطح جودوی خودت رو انتخاب کن:",
            reply_markup=ReplyKeyboardMarkup(
                level_menu,
                resize_keyboard=True
            )
        )
        return

    level = context.user_data["level"]

    if text == "🥋 آموزش فنون جودو":
        await update.message.reply_text(
            "🥋 دسته‌بندی فنون جودو\nیکی از دسته‌ها رو انتخاب کن:",
            reply_markup=ReplyKeyboardMarkup(
                technique_menu,
                resize_keyboard=True
            )
        )

    elif text in technique_categories:
        context.user_data["selected_category"] = text

        await update.message.reply_text(
            f"🥋 {text}\n\nیکی از فنون زیر رو انتخاب کن:",
            reply_markup=ReplyKeyboardMarkup(
                [[technique] for technique in technique_categories[text]]
                + [["🔙 بازگشت به دسته‌بندی‌ها"]],
                resize_keyboard=True
            )
        )

    elif text == "🔙 بازگشت به دسته‌بندی‌ها":
        await update.message.reply_text(
            "🥋 دسته‌بندی فنون جودو:",
            reply_markup=ReplyKeyboardMarkup(
                technique_menu,
                resize_keyboard=True
            )
        )


elif text in technique_details:
    details = technique_details[text]

    await update.message.reply_text(
        f"🥋 {text}\n\n"
        f"📚 دسته‌بندی: {details['category']}\n\n"
        f"📝 معرفی فن:\n"
        f"{details['description']}\n\n"
        f"🎯 کاربرد ورزشی:\n"
        f"{details['application']}\n\n"
        f"💡 نکات آموزشی:\n"
        f"{details['focus']}\n\n"
        f"{details['safety']}"
    )




    elif text == "🎖 اطلاعات کمربندها":
        await update.message.reply_text(
            "🎖 اطلاعات کمربندهای جودو\n\n"
            "⚪ سفید: شروع یادگیری جودو\n"
            "🟡 زرد: آشنایی با اصول اولیه\n"
            "🟠 نارنجی: پیشرفت در فنون پایه\n"
            "🟢 سبز: افزایش مهارت و کنترل\n"
            "🔵 آبی: تسلط بیشتر بر فنون\n"
            "🟤 قهوه‌ای: سطح پیشرفته و آمادگی برای دان\n"
            "⚫ مشکی: ورود به درجات دان\n\n"
            "توجه: ترتیب و شرایط ارتقای کمربند ممکن است "
            "با مقررات فدراسیون هر کشور متفاوت باشد."
        )

    elif text == "💪 برنامه تمرینی":
        if level == "مبتدی":
            plan = (
                "۱. گرم کردن: ۱۰ دقیقه\n"
                "۲. تمرین اوچی‌کومی: ۱۰ دقیقه\n"
                "۳. تمرین حرکات پایه: ۱۰ دقیقه\n"
                "۴. تمرین تعادل و جابه‌جایی: ۱۰ دقیقه\n"
                "۵. سرد کردن و کشش: ۵ دقیقه"
            )
        elif level == "متوسط":
            plan = (
                "۱. گرم کردن تخصصی: ۱۰ دقیقه\n"
                "۲. اوچی‌کومی: ۱۵ دقیقه\n"
                "۳. تمرین ترکیب فنون: ۱۵ دقیقه\n"
                "۴. راندوری کنترل‌شده: ۱۵ دقیقه\n"
                "۵. سرد کردن: ۵ دقیقه"
            )
        else:
            plan = (
                "۱. گرم کردن تخصصی: ۱۵ دقیقه\n"
                "۲. اوچی‌کومی سرعتی و قدرتی: ۱۵ دقیقه\n"
                "۳. تمرین ترکیب و ضدحمله: ۲۰ دقیقه\n"
                "۴. راندوری هدفمند: ۲۰ دقیقه\n"
                "۵. تمرین تخصصی نه‌وازا: ۱۵ دقیقه\n"
                "۶. سرد کردن: ۱۰ دقیقه"
            )

        await update.message.reply_text(
            f"💪 برنامه تمرینی جودو\n"
            f"سطح انتخابی: {level}\n\n"
            f"{plan}\n\n"
            "این برنامه نمونه است؛ شدت تمرین را با نظر مربی "
            "و متناسب با آمادگی بدنی خودت تنظیم کن."
        )

    elif text == "📋 قوانین مسابقات":
        await update.message.reply_text(
            "📋 قوانین مهم مسابقات جودو\n\n"
            "🥇 ایپون: امتیاز کامل و پایان مسابقه\n"
            "🥈 وازاری: امتیاز مهم در مسابقه\n"
            "⚠️ شیدو: اخطار به دلیل تخلف\n"
            "🤼 مسابقه می‌تواند در حالت ایستاده یا خاک ادامه پیدا کند.\n"
            "⏱ زمان مسابقه طبق مقررات رده سنی و مسابقات تعیین می‌شود.\n\n"
            "قوانین دقیق ممکن است با مقررات روز فدراسیون جهانی "
            "جودو تغییر کند."
        )

    elif text == "🤼 آموزش خاک و نه‌وازا":
        await update.message.reply_text(
            "🤼 آموزش نه‌وازا (Ne-waza)\n\n"
            "نه‌وازا به فنون جودو در حالت خاک گفته می‌شود.\n\n"
            "بخش‌های اصلی:\n"
            "۱. اوسائه‌کومی: فنون نگه‌داشتن حریف\n"
            "۲. شیمه‌وازا: فنون خفه‌کردن قانونی\n"
            "۳. کانستسو‌وازا: فنون قفل مفصل قانونی\n"
            "۴. گارد و عبور از گارد\n"
            "۵. فرار از نگه‌داشتن\n\n"
            "تمرین قفل مفصل و خفه‌کردن فقط زیر نظر مربی "
            "و با رعایت ایمنی انجام شود."
        )

    elif text == "🔙 بازگشت به منوی اصلی":
        await update.message.reply_text(
            "به منوی اصلی برگشتی قهرمان! 🥋",
            reply_markup=ReplyKeyboardMarkup(
                main_menu,
                resize_keyboard=True
            )
        )

    else:
        await update.message.reply_text(
            "یکی از گزینه‌های منو رو انتخاب کن قهرمان! 🥋",
            reply_markup=ReplyKeyboardMarkup(
                main_menu,
                resize_keyboard=True
            )
        )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("ربات روشن شد!")

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", "10000")),
        url_path="telegram",
        webhook_url=os.environ["RENDER_EXTERNAL_URL"] + "/telegram"
    )


if __name__ == "__main__":
    main()
