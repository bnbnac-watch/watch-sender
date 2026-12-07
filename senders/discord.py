import re

import httpx

from senders.base import Sender

# 4 = SUPPRESS_EMBEDS: 타임스탬프 링크의 유튜브 썸네일 등 링크 미리보기를 끈다.
_SUPPRESS_EMBEDS = 4

_CHAPTER_LINE = re.compile(r"^(\d+)\.\s+(.+)$")
_BULLET_LINE = re.compile(r"^(\s*)[-*]\s+")


def to_discord_markdown(message: str) -> str:
    # Discord는 줄 시작의 `N.`·`-`를 목록으로 합쳐 렌더링해, 챕터 아래 불릿이 번호(2, 3, 4…)로 바뀌고
    # 챕터가 바뀌어도 번호가 이어진다. 챕터는 볼드, 불릿은 목록 문법이 아닌 `•` 문자로 바꿔 합쳐지지 않게 한다.
    lines = []
    for line in message.split("\n"):
        chapter = _CHAPTER_LINE.match(line)
        if chapter:
            title = chapter.group(2).replace("**", "")
            lines.append(f"**{chapter.group(1)}. {title}**")
        else:
            lines.append(_BULLET_LINE.sub(r"\1• ", line))
    return "\n".join(lines)


class DiscordSender(Sender):
    max_chars = 2000

    def format_message(self, message: str) -> str:
        return to_discord_markdown(message)

    async def send(self, config: dict, message: str, client: httpx.AsyncClient):
        res = await client.post(config["url"], json={"content": message, "flags": _SUPPRESS_EMBEDS})
        res.raise_for_status()
