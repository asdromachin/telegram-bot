import asyncio
import logging
import os
from telegram import Bot

# تنظیمات لاگ برای مشاهده بهتر در GitHub Actions
logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

MESSAGE = """درود 👋

بونوس تکمیل ثبت‌نام
با تکمیل ثبت‌نام در صرافی ورسلند، 50 تتر هدیه دریافت می کنید.

https://panel.versland.io/register?refCode=1592070

بونوس اولین واریز به کیف پول استاندارد
با اولین واریز حداقل 10 تتری به کیف پول تعهدی استاندارد ، 10 تتر هدیه دریافت می کنید.

و همینطور هدیه های متنوع که از همه صرافی ها یه سر و گردن بالاتره
"""

# Chat ID شما
TARGET_CHAT_ID = -1002670424462

async def send_promo_message():
    # خواندن توکن از GitHub Secrets (بسیار مهم)
    token = os.environ.get("BOT_TOKEN")
    
    if not token:
        logging.error("خطا: BOT_TOKEN یافت نشد! حتماً در GitHub Secrets مقدار BOT_TOKEN را تنظیم کنید.")
        return

    # ایجاد شیء Bot با توکن خوانده شده از محیط
    bot = Bot(token=token)
    
    try:
        logging.info("در حال ارسال پیام به چت آیدی: %s", TARGET_CHAT_ID)
        # استفاده از context manager برای مدیریت صحیح اتصال
        async with bot:
            await bot.send_message(
                chat_id=TARGET_CHAT_ID,
                text=MESSAGE,
                disable_web_page_preview=True
            )
        logging.info("پیام با موفقیت ارسال شد.")
    except Exception as e:
        logging.error(f"خطا در ارسال پیام: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(send_promo_message())
    except KeyboardInterrupt:
        logging.info("عملیات توسط کاربر متوقف شد.")
    except Exception as e:
        logging.error(f"خطای غیرمنتظره: {e}")
