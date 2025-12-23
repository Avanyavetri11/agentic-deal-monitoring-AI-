# register.py
from storage import init_db, register_user, add_subscription

init_db()

phone = input("Enter WhatsApp number (+91XXXXXXXXXX): ")
url = input("Enter Flipkart product URL: ")
target = int(input("Enter target price: "))

register_user(phone)
add_subscription(phone, url, target)

print("✅ Registered successfully!")
