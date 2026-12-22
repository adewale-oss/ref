from notify.gateway import send_sms


def notify_orders(orders):
    sent = 0
    for order in orders:
        if order["status"] == "shipped" and not order["notified"]:
            phone = order["phone"]
            if phone.startswith("0"):
                phone = "+234" + phone[1:]
            message = f"Hi {order['customer']}, order {order['id']} has shipped. Track it with {order['tracking']}."
            send_sms(phone, message)
            order["notified"] = True
            sent += 1
    return sent
