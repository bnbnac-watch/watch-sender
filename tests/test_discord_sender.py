import httpx

from senders.discord import DiscordSender, to_discord_markdown


async def test_send_suppresses_embeds():
    captured = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["json"] = request.read()
        return httpx.Response(204)

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        await DiscordSender().send({"url": "https://discord.com/api/webhooks/1/x"}, "hello", client)

    import json
    assert json.loads(captured["json"]) == {"content": "hello", "flags": 4}


def test_to_discord_markdown_bolds_numbered_chapter_lines():
    text = "1. 망상적인 프롬프트 개념\n2. 첫 번째 사례"

    assert to_discord_markdown(text) == "**1. 망상적인 프롬프트 개념**\n**2. 첫 번째 사례**"


def test_to_discord_markdown_replaces_dash_and_star_bullets_with_dot():
    text = "- 첫째 [00:10](https://youtu.be/x?t=10)\n* 둘째\n  - 들여쓴 항목"

    assert to_discord_markdown(text) == "• 첫째 [00:10](https://youtu.be/x?t=10)\n• 둘째\n  • 들여쓴 항목"


def test_to_discord_markdown_does_not_nest_bold_in_chapter_line():
    assert to_discord_markdown("1. **강조** 챕터") == "**1. 강조 챕터**"


def test_to_discord_markdown_leaves_other_lines_untouched():
    text = "[6] 새 글 1개\n• 제목\nhttps://example.com/a-b\n-하이픈 붙은 줄\n3.14는 소수"

    assert to_discord_markdown(text) == text
