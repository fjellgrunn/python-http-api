# Using fjell-http-api 0.1.0a1 with an agent

The wire format has to recover a typed address and distinguish absence from a failed request. Define both before generating a client.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Segment`, `Route`, `Response`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Specify the identifier type of every path segment from the root outward. Build and parse one URL. Confirm that decoding produces the expected child-first location order and preserves zero.

**Skip it when appropriate.** A single in-process function has no HTTP status or path convention to reconcile.

**First test.** Return a server failure or interrupt the request. The client must not cache a missing entry or treat this as an empty success.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

# Fjell http-api for Python

Work in `src/fjell_http_api/__init__.py` and its tests. Keep changes within this component. Use one ID representation per segment. Keep transport and authorization in the host.

Read [the playbooks](docs/playbooks.md) and the public API in [README.md](README.md).
Use Python 3.11+. Keep direct Fjell dependencies pinned to reviewed commits. Do not
introduce a dependency on the integration package or reach into a sibling working tree.
Exercise failure paths with synthetic data in a disposable environment. Keep credentials
and real customer data out of code, fixtures, logs and test output.

Add a failing regression for the smallest relevant input, implement the fix and run
the commands below. Report revisions, enabled features, backend versions, skipped
checks and residual risks. Publishing and deployments are separate tasks.

```sh
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_http_api --cov-branch
python -m build
```
