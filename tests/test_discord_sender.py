import httpx

from senders import discord


async def test_send_suppresses_embeds():
    captured = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["json"] = request.read()
        return httpx.Response(204)

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        await discord.send({"url": "https://discord.com/api/webhooks/1/x"}, "hello", client)

    import json
    assert json.loads(captured["json"]) == {"content": "hello", "flags": 4}
