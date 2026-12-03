"""Pure formatting helper for administration moderation reports."""


def build_admin_report_text(
    topic_id,
    user_id,
    first_name,
    username,
    command_text,
    command_deleted,
    topic_names,
    escape_text,
    topic_link_builder,
):
    if user_id:
        mention = (
            f'<a href="tg://user?id={user_id}">'
            f'{escape_text(first_name)}</a>'
        )
        user_id_text = f"<code>{user_id}</code>"
    else:
        mention = escape_text(first_name)
        user_id_text = "Анонимно, от имени группы"

    username_text = (
        f" | @{escape_text(username)}"
        if username
        else ""
    )

    topic_name = escape_text(
        topic_names.get(
            topic_id,
            f"Тема {topic_id}"
            if topic_id
            else "Основной чат"
        )
    )

    topic_url = topic_link_builder(topic_id)

    if topic_url:
        topic_display = (
            f'<a href="{escape_text(topic_url)}">'
            f'{topic_name}</a>'
        )
    else:
        topic_display = topic_name

    return (
        "🚨 <b>Отчёт о нарушении правил чата</b>\n\n"
        f"👤 <b>Нарушитель:</b> "
        f"{mention}{username_text}\n"
        f"🆔 <b>ID пользователя:</b> "
        f"{user_id_text}\n"
        f"🏷 <b>Тема нарушения:</b> "
        f"{topic_display}\n"
        f"⌨️ <b>Запрещённая команда:</b> "
        f"<code>{escape_text(command_text)}</code>\n\n"
        f"🗑 <b>Удаление команды:</b> "
        f"{'Успешно' if command_deleted else 'Не удалось'}"
    )
