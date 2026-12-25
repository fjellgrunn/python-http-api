[![Fjell HTTP API · Python. Requests and responses.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-http-api.jpg)](https://getfjell.com/http-api.html?language=python)

[Field guide](https://getfjell.com/http-api.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-http-api) · [Connections](https://getfjell.com/architecture.html?language=python#part-http-api) · [Playbook](https://github.com/fjellgrunn/python-http-api/blob/0d920b3f0a9ebc4cf7beefa4ae684ddbc1a02167/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell http-api for Python

> Put the HTTP boundary behind a small interface. Check success and failure on the same path and preserve the original request identity.

**Source preview · Python 3.11+ · Apache-2.0**

Typed root-first Fjell routes and private JSON response metadata.

A route maps fixed collection names and ID types onto a full primary or contained key.
A URL lists the outermost parent first. The portable location array goes the other way.
Route segments use ASCII letters, digits, hyphens and underscores. Integers have a single
canonical spelling. This layer is independent of any HTTP server and never opens a socket.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

```python
from fjell_http_api import Route, Segment

route = Route((Segment("albums", "album"), Segment("tracks", "track", "int")))
key = route.parse("/albums/A/tracks/3")
assert route.path(key) == "/albums/A/tracks/3"
```

## Component boundary

- Python distribution `fjell-http-api` exposes `fjell_http_api`. See the [implementation](src/fjell_http_api/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types)
- The [component guide](https://getfjell.com/http-api.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-http-api)
