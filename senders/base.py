from abc import ABC, abstractmethod

import httpx

import formatters


class Sender(ABC):
    max_chars: int | None = None

    def format_message(self, message: str) -> str:
        return message

    def prepare(self, message: str) -> list[str]:
        # 변환이 글자 수를 늘릴 수 있어(챕터 볼드 등) 반드시 분할보다 먼저 와야 한도를 넘는 청크가 생기지 않는다.
        message = self.format_message(message)
        return formatters.split_message(message, self.max_chars) if self.max_chars else [message]

    @abstractmethod
    async def send(self, config: dict, message: str, client: httpx.AsyncClient): ...
