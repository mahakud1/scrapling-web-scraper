import json

from scrapling.parser import Selector

from scraper.core import parse_quotes, save

HTML = """
<div class="quote">
  <span class="text">“Stay hungry.”</span>
  <small class="author">Jane Doe</small>
  <a class="tag">life</a><a class="tag">work</a>
</div>
<div class="quote">
  <span class="text">“Ship it.”</span>
  <small class="author">John Roe</small>
</div>
"""


def test_parse_quotes():
    records = parse_quotes(Selector(HTML))
    assert len(records) == 2
    assert records[0] == {"text": "“Stay hungry.”", "author": "Jane Doe", "tags": ["life", "work"]}
    assert records[1]["tags"] == []


def test_save_json_and_csv(tmp_path):
    rows = [{"text": "a", "author": "b", "tags": ["x", "y"]}]
    assert json.loads(save(rows, tmp_path / "o.json").read_text()) == rows
    assert "x, y" in save(rows, tmp_path / "o.csv").read_text()
