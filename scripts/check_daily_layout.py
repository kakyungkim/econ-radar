"""Check what the HTML renderer can actually read before publishing."""
from pathlib import Path
import sys

if __package__:
    from .render_html import parse_markdown
else:
    from render_html import parse_markdown


def check_layout(markdown: str) -> list[str]:
    doc = parse_markdown(markdown)
    errors = []
    if not doc["glance"]:
        errors.append("**At a Glance** 바로 다음 행부터 요약을 작성하세요.")
    if len(doc["top5"]) != 5:
        errors.append("## Today's Top 5 아래 ### 1. 제목 형식의 기사 5건이 필요합니다.")
    for i, item in enumerate(doc["top5"], 1):
        if not item["lead"] or not item["links"]:
            errors.append(f"{i}번 기사 본문과 출처: [기관](URL)을 확인하세요.")
    return errors


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "vault" / "daily" / (sys.argv[1] + ".md")
    issues = check_layout(path.read_text(encoding="utf-8"))
    if issues:
        sys.exit("\n".join(issues))
    print("layout_ok", path.stem)
