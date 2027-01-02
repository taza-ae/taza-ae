import json
from taza_research import TOPICS, load, from_data

out = {}
for topic in TOPICS:
    x = load(topic)
    assert x.source in x.html() and x.notice in x.html() and x.doi in x.markdown()
    assert x.html() == x._repr_html_() and '<script' not in x.html()
    out[topic] = [x.points, x.source, x.doi, x.csv, x.markdown()]
try:
    from_data('unknown', {}, [])
except ValueError:
    pass
else:
    raise AssertionError("Invalid topic accepted")
print(json.dumps(out))
