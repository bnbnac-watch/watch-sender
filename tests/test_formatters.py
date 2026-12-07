import formatters


def test_format_error_keeps_existing_layout():
    message = formatters.format_error(4, "render 실패", 3)

    assert message == "[4] 크롤러 오류 (3회 연속)\nrender 실패"


def test_format_error_flags_auto_disable():
    message = formatters.format_error(4, "render 실패", 5, disabled=True)

    assert message.startswith("[4] 크롤러 오류 (5회 연속)\nrender 실패")
    assert "자동 비활성화" in message


def test_format_recovery_reports_previous_failure_streak():
    message = formatters.format_recovery(4, 3)

    assert message == "[4] 크롤러 복구됨 (직전 3회 연속 실패 후 정상 실행)"


def test_to_discord_markdown_bolds_numbered_chapter_lines():
    text = "1. 망상적인 프롬프트 개념\n2. 첫 번째 사례"

    assert formatters.to_discord_markdown(text) == "**1. 망상적인 프롬프트 개념**\n**2. 첫 번째 사례**"


def test_to_discord_markdown_replaces_dash_and_star_bullets_with_dot():
    text = "- 첫째 [00:10](https://youtu.be/x?t=10)\n* 둘째\n  - 들여쓴 항목"

    assert formatters.to_discord_markdown(text) == "• 첫째 [00:10](https://youtu.be/x?t=10)\n• 둘째\n  • 들여쓴 항목"


def test_to_discord_markdown_does_not_nest_bold_in_chapter_line():
    assert formatters.to_discord_markdown("1. **강조** 챕터") == "**1. 강조 챕터**"


def test_to_discord_markdown_leaves_other_lines_untouched():
    text = "[6] 새 글 1개\n• 제목\nhttps://example.com/a-b\n-하이픈 붙은 줄\n3.14는 소수"

    assert formatters.to_discord_markdown(text) == text
