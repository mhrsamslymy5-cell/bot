import os
from dotenv import load_dotenv

load_dotenv()

# توکن ربات - از @BotFather بگیرید
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# آیدی عددی ادمین‌ها (با کاما جدا کنید اگر چند نفر هستند) مثال: 123456789,987654321
ADMIN_IDS = [int(x.strip()) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()]

# اطلاعات کارت برای پرداخت
CARD_NUMBER = os.getenv("CARD_NUMBER", "0000-0000-0000-0000")
CARD_HOLDER = os.getenv("CARD_HOLDER", "نام صاحب حساب")

# مسیر دیتابیس - روی Railway پیشنهاد میشه از Volume استفاده کنید تا دیتا پاک نشه
DB_PATH = os.getenv("DB_PATH", "bot.db")

# نام برند/ربات که در پیام خوش‌آمدگویی نمایش داده میشه
BRAND_NAME = os.getenv("BRAND_NAME", "X4G")

# آیدی پشتیبانی (بدون @) - در دکمه «ارتباط با پشتیبانی» استفاده میشه
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "SuppX4G")

# تنظیمات سیستم رفرال (دعوت دوستان)
REFERRAL_REQUIRED_COUNT = int(os.getenv("REFERRAL_REQUIRED_COUNT", "3"))   # تعداد خرید موفق لازم
REFERRAL_REWARD_VOLUME = int(os.getenv("REFERRAL_REWARD_VOLUME", "50"))   # حجم هدیه گیمینگ (گیگ)

# عضویت اجباری در کانال قبل از استفاده از ربات (اختیاری)
# اگه REQUIRED_CHANNEL_ID رو خالی بذارید، این قابلیت غیرفعال می‌مونه و ربات مثل قبل کار می‌کنه.
# REQUIRED_CHANNEL_ID: آیدی عددی کانال (مثل -1001234567890) یا یوزرنیم کانال (مثل @mychannel) - برای چک کردن عضویت
# ربات باید حتماً ادمین کانال باشه تا بتونه عضویت افراد رو چک کنه.
REQUIRED_CHANNEL_ID = os.getenv("REQUIRED_CHANNEL_ID", "")
# REQUIRED_CHANNEL_URL: لینک کانال که زیر دکمه «عضویت در کانال» نمایش داده میشه (مثل https://t.me/mychannel)
REQUIRED_CHANNEL_URL = os.getenv("REQUIRED_CHANNEL_URL", "")

# فعال/غیرفعال بودن قابلیت تست رایگان
TRIAL_ENABLED = os.getenv("TRIAL_ENABLED", "true").strip().lower() in ("1", "true", "yes", "on")

# ---------- تعرفه‌های پیش‌فرض (پلکانی بر اساس حجم) ----------
# حجم‌های استاندارد: 1، 3، 5، 7، 10 گیگ و بعد پله‌های ده‌تایی تا 100 گیگ و در آخر 200 گیگ
_VOLUME_TIERS = [1, 3, 5, 7, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200]
_DISCOUNT_THRESHOLD_GB = 20  # بالای این حجم، قیمت هر گیگ تخفیف می‌خوره


def _build_tiered_plans(volumes, price_per_gb, discount_price_per_gb, threshold=_DISCOUNT_THRESHOLD_GB):
    """برای هر حجم، قیمت رو بر اساس نرخ هر گیگ (با تخفیف برای حجم‌های بالا) حساب می‌کنه."""
    plans = []
    for v in volumes:
        rate = price_per_gb if v <= threshold else discount_price_per_gb
        plans.append((v, v * rate))
    return plans


# تعرفه‌های پیش‌فرض سرویس گیمینگ - هر گیگ 10,000 تومان، بالای 20 گیگ هر گیگ 8,000 تومان (تخفیف حجمی)
# فقط در اولین اجرا (وقتی دیتابیس خالیه) استفاده میشه؛ بعد از اون از دیتابیس خونده میشه و توی خود ربات قابل تغییره.
DEFAULT_GAMING_PLANS = _build_tiered_plans(_VOLUME_TIERS, price_per_gb=10000, discount_price_per_gb=8000)

# تعرفه‌های پیش‌فرض سرویس مولتی لوکیشن (وبگردی) - هر گیگ 5,000 تومان، بالای 20 گیگ هر گیگ 4,000 تومان (تخفیف حجمی)
# فقط در اولین اجرا استفاده میشه. لیبل هر پلن به‌صورت خودکار "X گیگ" ساخته میشه.
DEFAULT_MULTI_PLANS = [
    (f"{v} گیگ", price) for v, price in _build_tiered_plans(_VOLUME_TIERS, price_per_gb=5000, discount_price_per_gb=4000)
]
