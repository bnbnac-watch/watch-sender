import pytest

from senders.base import Sender
from senders.discord import DiscordSender


class _PlainSender(Sender):
    max_chars = 10

    async def send(self, config, message, client):
        pass


def test_sender_is_abstract():
    with pytest.raises(TypeError):
        Sender()


def test_prepare_returns_single_chunk_when_no_limit():
    class Unlimited(_PlainSender):
        max_chars = None

    assert Unlimited().prepare("a" * 100) == ["a" * 100]


def test_prepare_splits_at_line_boundaries_by_max_chars():
    assert _PlainSender().prepare("aaaa\nbbbb\ncccc\n") == ["aaaa\nbbbb\n", "cccc\n"]


def test_discord_prepare_formats_before_splitting_so_chunks_stay_within_limit():
    # 챕터 볼드(+4자)가 분할 뒤에 적용되면 2000자를 넘는 청크가 생긴다
    message = "".join(f"{i}. 챕터 {'가' * 90}\n" for i in range(1, 41))

    chunks = DiscordSender().prepare(message)

    assert len(chunks) > 1
    assert all(len(chunk) <= DiscordSender.max_chars for chunk in chunks)
    assert chunks[0].startswith("**1. 챕터")
