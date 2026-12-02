import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import browser_use_agent as m
class T(unittest.TestCase):
    def test_picks_link(self):
        page = m.Page("<a>Docs</a><button>Buy now</button>")
        self.assertEqual(page.find("open the docs")["tag"], "a")
    def test_miss(self):
        page = m.Page("<button>Buy now</button>")
        with self.assertRaises(LookupError):
            page.find("read the documentation")
    def test_empty_html(self):
        with self.assertRaises(ValueError):
            m.Page("<div>Nope</div>")
