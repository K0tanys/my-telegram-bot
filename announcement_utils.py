"""Pure helpers for announcement cooldowns and message classification."""

REDIS_TIMER_PREFIX = "gamefloid:announcement_timer:"

def redis_timer_key(user_id, topic_id):
    return f"{REDIS_TIMER_PREFIX}{user_id}:{topic_id}"


def format_remaining(seconds):
    seconds = max(0, int(seconds))
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def is_announcement_message(message):
    """
    Учитывает текст, подписи и пользовательские медиа.
    Сервисные сообщения и пустые сообщения не считаются объявлениями.
    """
    if message.text or message.caption:
        return True

    media_fields = (
        "photo",
        "video",
        "animation",
        "document",
        "audio",
        "voice",
        "video_note",
        "sticker",
        "contact",
        "location",
        "venue",
        "poll",
        "dice",
        "paid_media",
    )
    return any(getattr(message, field, None) for field in media_fields)
