# watchdog.py
from scraper import fetch_page, parse_flipkart_product
from storage import init_db, get_state, save_state
from notifier import send_whatsapp

from apscheduler.schedulers.blocking import BlockingScheduler
from datetime import datetime

# 🔗 Flipkart Product URL
PRODUCT_URL = "https://www.flipkart.com/apple-iphone-16-black-128-gb/p/itmb07d67f995271?pid=MOBH4DQFG8NKFRDY&lid=LSTMOBH4DQFG8NKFRDYDCOWTO&otracker=clp_banner_1_20.bannerX3.BANNER_mobile-phones-store_KXBCT70R99X6&fm=neo%2Fmerchandising&iid=M_3594d2c5-448a-4124-afad-715664e7cdee_20.KXBCT70R99X6&ppt=pp&ppn=pp&ssid=pe94jslqvk0000001766057027072"

# 🎯 Target price (₹)
TARGET_PRICE = 1700045678  # adjust if needed


def run_watchdog():
    print(f"\n⏰ Checking at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    html = fetch_page(PRODUCT_URL)
    data = parse_flipkart_product(html)

    title = data.get("title", "Unknown product")
    price = data.get("price")
    available = data.get("available")

    prev = get_state(PRODUCT_URL)

    # FIRST RUN → allow alert (no blocking)
    if prev is None:
        save_state(PRODUCT_URL, title, price or 0, available)
        prev = {"price": None, "available": None}

    triggered = False
    reasons = []

    # 🔻 PRICE DROP
    if price is not None and prev["price"] is not None:
        if price < prev["price"]:
            triggered = True
            reasons.append(f"Price dropped from ₹{prev['price']} → ₹{price}")

    # 🎯 TARGET PRICE CHECK
    if price is not None and price <= TARGET_PRICE:
        triggered = True
        reasons.append(f"Price is below target (₹{price} ≤ ₹{TARGET_PRICE})")

    # 📦 AVAILABILITY CHANGE
    if available and not prev["available"]:
        triggered = True
        reasons.append("Product became available")

    # SAVE CURRENT STATE
    save_state(PRODUCT_URL, title, price or 0, available)

    # SEND ALERT
    if triggered:
        message = (
            "🛎️ Web Watchdog Alert!\n\n"
            f"📦 Product: {title}\n"
            f"🔗 URL: {PRODUCT_URL}\n"
            f"💰 Price: ₹{price if price else 'N/A'}\n"
            f"📦 Available: {'Yes' if available else 'No'}\n\n"
            "📌 Reasons:\n" + "\n".join(f"- {r}" for r in reasons)
        )
        send_whatsapp(message)
        print("✅ Alert sent")
    else:
        print("ℹ️ No trigger")


# ▶️ ENTRY POINT
if __name__ == "__main__":
    init_db()

    # ✅ 1️⃣ RUN IMMEDIATELY (FIRST RUN)
    run_watchdog()

    # ✅ 2️⃣ RUN EVERY 10 MINUTES
    scheduler = BlockingScheduler()
    scheduler.add_job(run_watchdog, "interval", minutes=10)

    print("🚀 Watchdog running every 10 minutes")
    print("Press CTRL + C to stop")

    scheduler.start()
