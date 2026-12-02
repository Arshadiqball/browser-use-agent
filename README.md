# Browser Use Agent

A browser-use agent for HTML you already have. It finds the link or button that matches the goal.

People look this up as `browser use agent github` when they want source code they can run, read, and change.

## Features

- Links and buttons are read from the HTML.
- The goal must match visible text.
- The result includes the tag and the text.
- A page with no match is a miss, not a guess.

## Quick start

```bash
python browser_use_agent.py
python test_browser_use_agent.py
```

## Example

```python
from browser_use_agent import Page
print(Page("<a>Docs</a><button>Buy</button>").find("open the docs")["text"])
```

## How it fits together

Pass a snippet of HTML. find() returns the element the agent would use. It does not drive a live browser in the tests.

## Limits

Connect Playwright yourself when you want a real browser. This file is the decision of which element matches the goal.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
