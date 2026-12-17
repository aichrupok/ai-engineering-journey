from dataclasses import dataclass, field
from typing import ClassVar
from datetime import date

@dataclass
class Headline:
    text: str
    source: str
    label: str
    published: date = field()

    ALLOWED_LABELS: ClassVar[set[str]] = set(["positive", "negative", "neutral", None])

    def __post_init__(self):
        if not self.text or not self.text.strip():
            raise ValueError("Text cannot be empty or only whitespace")

        if self.label not in self.ALLOWED_LABELS:
            raise ValueError(f"Invalid label: {self.label}")

    def word_count(self: str):
        return len(self.text.split())

    @classmethod
    def from_dict(cls, d: dict) -> Headline:
        return cls(d["text"], d["source"], label = d.get("label") or None, published = date.fromisoformat(d["published"]))

    

print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-12-10", "label": "positive"}))
print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-12-10"}))
print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-12-10", "label": ""}))

try:
    print(Headline.from_dict(d={"text": "Bank X beats Q3 estimates", "source": "Reuters", "published": "2026-18-40"}))

except ValueError as e:
    print(f"Failed to print headline: {e}")





