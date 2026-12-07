import httpx

# 4 = SUPPRESS_EMBEDS: 타임스탬프 링크의 유튜브 썸네일 등 링크 미리보기를 끈다.
_SUPPRESS_EMBEDS = 4


async def send(config: dict, message: str, client: httpx.AsyncClient):
    res = await client.post(config["url"], json={"content": message, "flags": _SUPPRESS_EMBEDS})
    res.raise_for_status()
