from dataclasses import dataclass
from typing import ClassVar
from datetime import date

@dataclass
class Headline:
    text: str
    source: str
    published: date
    label: str | None = None
    predicted_label: str | None = None
    
    ALLOWED_LABELS: ClassVar[set[str | None]] = {"positive", "negative", "neutral", None}

    def __post_init__(self):
        if not self.text or not self.text.strip():
            raise ValueError("Text cannot be empty or only whitespace")

        if self.label not in self.ALLOWED_LABELS:
            raise ValueError(f"Invalid label: {self.label}")

    def word_count(self: Headline) -> int:
        return len(self.text.split())

    @classmethod
    def from_dict(cls, d: dict) -> Headline:
        return cls(d["text"], d["source"], label = d.get("label") or None, published = date.fromisoformat(d["published"]))

if __name__ == "__main__":
    print("====Start=======")
    print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-12-10", "label": "positive"}))
    print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-12-10"}))
    print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-12-10", "label": ""}))

    try:
        ## Bad data
        # Empty headline
        # print(Headline.from_dict(d={"text": "", "source": "Reuters", "published": "2026-12-10", "label": ""}))

        # Bad date
        # print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-18-40"}))

        # Bad label
        # print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-12-10", "label": "POSITIVE"}))

        # Date empty
        # print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": ""}))

        # Date missing
        # print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters"}))

        # Invalid key - published_date
        # print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published_date": "2026-12-10", "label": "positive"}))

        # Invalid date
        print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": None, "label": "positive"}))

    except ValueError as e:
        print(f"Failed to print headline: {e}")

    print("=====End======")