import httpx

from senders.base import Sender


class SlackSender(Sender):
    max_chars = 40000

    async def send(self, config: dict, message: str, client: httpx.AsyncClient):
        res = await client.post(config["url"], json={"text": message})
        res.raise_for_status()
