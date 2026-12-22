def send_sms(phone, message):
    """Pretend SMS provider. In production this would call the real SMS API."""
    print(f"SMS -> {phone}: {message}")
