import pywhatkit as kit
from datetime import datetime


def send_whatsapp_message(phone, customer_name, order_status):

    # India code add
    phone = "+91" + str(phone)

    message = f"""
Hello {customer_name},

Your order status has been updated.

Status: {order_status}

Thank you for shopping with TechVibe ❤️
"""

    now = datetime.now()

    hour = now.hour
    minute = now.minute + 1

    try:
        kit.sendwhatmsg(
            phone,
            message,
            hour,
            minute,
            wait_time=15,
            tab_close=True,
            close_time=3
        )

        print("WhatsApp message sent")

    except Exception as e:
        print(e)