"""Pure helpers for HTML escaping and command matching."""

import html

from config import CHAT_LINK, TARGET_COMMANDS


def escape(value):
    return html.escape(
        str(value or ""),
        quote=True
    )


def normalize_commands(commands):

    if isinstance(commands, str):
        commands = (commands,)

    result = set()

    for item in commands:

        command = str(item).strip().lower()

        if not command:
            continue

        command = command.lstrip("/")

        result.add(command)
        result.add("/" + command)

    return result


TARGET_COMMAND_SET = normalize_commands(
    TARGET_COMMANDS
)


def is_target_command(text):

    if not text or not text.strip():
        return False

    first_part = text.strip().split(
        maxsplit=1
    )[0]

    command = first_part.split(
        "@",
        1
    )[0].lower()

    return command in TARGET_COMMAND_SET


def get_topic_link(topic_id):

    if not topic_id:
        return None

    base_url = (
        CHAT_LINK.rstrip("/")
        .rsplit("/", 1)[0]
    )

    return f"{base_url}/{topic_id}"


def is_target_group(message, target_group_id):
    """Проверяет, что сообщение пришло из целевой группы или супергруппы."""
    from aiogram.enums import ChatType

    if message.chat.type not in (
        ChatType.GROUP,
        ChatType.SUPERGROUP
    ):
        return False

    return message.chat.id == target_group_id


def is_ignored_topic(message, allowed_topic_id):
    """Проверяет, что сообщение находится в исключённой теме."""
    return message.message_thread_id == allowed_topic_id
