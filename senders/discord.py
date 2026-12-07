import httpx

import formatters
from senders.base import Sender

# 4 = SUPPRESS_EMBEDS: 타임스탬프 링크의 유튜브 썸네일 등 링크 미리보기를 끈다.
_SUPPRESS_EMBEDS = 4


class DiscordSender(Sender):
    max_chars = 2000

    def format_message(self, message: str) -> str:
        return formatters.to_discord_markdown(message)

    async def send(self, config: dict, message: str, client: httpx.AsyncClient):
        res = await client.post(config["url"], json={"content": message, "flags": _SUPPRESS_EMBEDS})
        res.raise_for_status()
