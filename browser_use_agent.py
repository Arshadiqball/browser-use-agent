"""Pick the link or button that matches a browser-agent goal."""
from __future__ import annotations
import re

class Page:
    def __init__(self, html: str) -> None:
        self.elements = []
        for tag, text in re.findall(r"<(a|button)[^>]*>(.*?)</\1>", html, flags=re.I | re.S):
            clean = re.sub(r"<[^>]+>", "", text).strip()
            if clean:
                self.elements.append({"tag": tag.lower(), "text": clean})
        if not self.elements:
            raise ValueError("no links or buttons found")
    def find(self, goal: str) -> dict:
        query = {word for word in re.findall(r"[a-z0-9]+", goal.lower()) if len(word) > 2}
        if not query:
            raise ValueError("goal required")
        best = None
        for element in self.elements:
            score = len(query & {word for word in re.findall(r"[a-z0-9]+", element["text"].lower())})
            if score and (best is None or score > best[0]):
                best = (score, element)
        if best is None:
            raise LookupError("no element matches the goal")
        return best[1]

def main() -> None:
    print(Page("<a>Docs</a><button>Buy</button>").find("open the docs"))

if __name__ == "__main__":
    main()
