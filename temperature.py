
HOT_THRESHOLD = 60.0


def get_temperature(mock_temperature=25.0):
    """
    قراءة درجة الحرارة في وضع المحاكاة.
    """
    return float(mock_temperature)


def is_hot(temperature):
    """
    تحديد هل الطعام ساخن وخطر أم لا.
    """
    return temperature >= HOT_THRESHOLD


def evaluate_temperature(temperature):
    """
    تقييم درجة الحرارة وإرجاع النتيجة.
    """
    temperature = float(temperature)

    return {
        "temperature": temperature,
        "is_hot": is_hot(temperature),
        "status": "hot" if is_hot(temperature) else "safe"
    }
