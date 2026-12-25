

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
            "🥋 آموزش فنون جودو\n"
            "یکی از فنون زیر رو انتخاب کن:",
            reply_markup=ReplyKeyboardMarkup(
                technique_menu,
                resize_keyboard=True
            )
        )
elif text in technique_categories:
        context.user_data["selected_category"] = text

        await update.message.reply_text(
            f"🥋 {text}\n\n"
            "یکی از فنون زیر رو انتخاب کن:",
            reply_markup=ReplyKeyboardMarkup(
                [[technique] for technique in technique_categories[text]]
                + [["🔙 بازگشت به دسته‌بندی‌ها"]],
                resize_keyboard=True
            )
        )

    elif text == "اوچی‌ماتا":
        await update.message.reply_text(
            "🥋 اوچی‌ماتا (Uchi Mata)\n\n"
            "یکی از فنون پرتابی معروف جودو است.\n\n"
            "۱. با گرفتن یقه و آستین حریف، تعادل او را به جلو و "
            "به سمت گوشه مخالف هدایت کن.\n"
            "۲. پای تکیه‌گاه را نزدیک پای حریف قرار بده.\n"
            "۳. پای دیگر را از بین پاهای حریف بالا بیاور.\n"
            "۴. با چرخش لگن و حرکت کنترل‌شده پا، حریف را پرتاب کن.\n"
            "۵. پس از پرتاب، کنترل خودت را حفظ کن.\n\n"
            f"سطح تو: {level}\n"
            "نکته تخصصی: زمان‌بندی، تعادل و هماهنگی دست و پا "
            "در اجرای اوچی‌ماتا بسیار مهم است.\n"
            "تمرین را با مربی و تشک مناسب انجام بده."
        )

    elif text == "سئوی‌ناگه":
        await update.message.reply_text(
            "🥋 سئوی‌ناگه (Seoi Nage)\n\n"
            "یک فن پرتابی با استفاده از شانه و پشت است.\n\n"
            "۱. با گرفتن یقه و آستین، حریف را به جلو هدایت کن.\n"
            "۲. بدن خودت را بچرخان و پشتت را به حریف نزدیک کن.\n"
            "۳. زانوها را خم کن و مرکز ثقل را پایین بیاور.\n"
            "۴. با کشیدن دست‌ها و حرکت کنترل‌شده بدن، حریف را "
            "از روی شانه هدایت کن.\n"
            "۵. تعادل خودت را حفظ کن و پرتاب را کنترل کن.\n\n"
            f"سطح تو: {level}\n"
            "نکته تخصصی: ورود سریع و نزدیک بودن بدن به حریف "
            "در این فن اهمیت زیادی دارد."
        )

    elif text == "اوسوتو‌گاری":
        await update.message.reply_text(
            "🥋 اوسوتو‌گاری (Osoto Gari)\n\n"
            "این فن با درو کردن پای حریف از بیرون اجرا می‌شود.\n\n"
            "۱. با گرفتن مناسب یقه و آستین، تعادل حریف را به عقب "
            "و گوشه هدایت کن.\n"
            "۲. پای تکیه‌گاه را نزدیک حریف قرار بده.\n"
            "۳. پای دیگر را از بیرون به پشت پای حریف هدایت کن.\n"
            "۴. با حرکت هماهنگ دست‌ها و پا، پای حریف را درو کن.\n"
            "۵. پس از پرتاب، کنترل حریف را حفظ کن.\n\n"
            f"سطح تو: {level}\n"
            "نکته تخصصی: شکستن تعادل حریف قبل از اجرای حرکت "
            "نقش مهمی در موفقیت فن دارد."
        )

    elif text == "هارای‌گوشی":
        await update.message.reply_text(
            "🥋 هارای‌گوشی (Harai Goshi)\n\n"
            "یک فن پرتابی با استفاده از چرخش لگن و جاروب پا است.\n\n"
            "۱. با گرفتن یقه و آستین، حریف را به جلو هدایت کن.\n"
            "۲. بدن خودت را بچرخان و لگن را در مسیر حرکت قرار بده.\n"
            "۳. پای تکیه‌گاه را محکم روی تشک قرار بده.\n"
            "۴. پای دیگر را به شکل جاروب از جلوی پای حریف عبور بده.\n"
            "۵. با چرخش بدن و کنترل دست‌ها، پرتاب را کامل کن.\n\n"
            f"سطح تو: {level}\n"
            "نکته تخصصی: هماهنگی چرخش لگن و جاروب پا در این فن "
            "بسیار مهم است."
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
