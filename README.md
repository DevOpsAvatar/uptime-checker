# Uptime Checker

![Tests](https://github.com/DevOpsAvatar/uptime-checker/actions/workflows/test.yml/badge.svg)

A Python tool that checks whether websites are up and how fast they respond. It runs locally, in Docker, or automatically every 30 minutes on GitHub Actions, and keeps a history of every check.

## Features

- Reads sites from `sites.txt` (one URL per line)
- Reports UP or DOWN, status code and response time in milliseconds
- A site is DOWN if it returns status 400 or higher, or the request fails or times out
- Exits with code `0` if all sites are up and `1` if any is down
- `--json` flag for machine-readable output
- Appends every run to a history file, and survives a corrupted file
- Settings via environment variables
- Runs in Docker, with tests and scheduled monitoring through GitHub Actions

## Install

```bash
git clone https://github.com/DevOpsAvatar/uptime-checker.git
cd uptime-checker
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python check.py          # table output
python check.py --json   # JSON output
```

Edit `sites.txt` to change which sites are checked.

![Output with a failing site](screenshots/output.png)

![All sites up, exit code 0](screenshots/all-up.png)

![JSON output](screenshots/json-output.png)

## Settings

| Variable | Default | Purpose |
|---|---|---|
| `TIMEOUT` | `5` | Request timeout in seconds |
| `SITES_FILE` | `sites.txt` | List of sites to check |
| `RESULTS_FILE` | `results/history.json` | Where history is saved |

Example: `TIMEOUT=2 python check.py`

## Docker

```bash
docker build -t uptimewatch .
mkdir -p results
docker run --rm --user "$(id -u):$(id -g)" -v ./results:/app/results uptimewatch
```

- Change the timeout without rebuilding: add `-e TIMEOUT=2`
- Change the site list without rebuilding: add `-v ./sites.txt:/app/sites.txt:ro`

Each run is appended to `results/history.json`. Example entry:

```json
{
  "time": "2026-12-05T08:50:00+00:00",
  "site": "https://google.com",
  "state": "UP",
  "code": 200,
  "time_ms": 587
}
```

![Normal run in Docker](screenshots/week2-normal-run.png)

![Short timeout](screenshots/week2-timeout.png)

![History file on the host](screenshots/week2-history.png)

## Tests

```bash
pip install -r requirements-dev.txt
pytest
ruff check .
```

The **Tests** workflow runs ruff and pytest on every push and pull request.

![Tests passing](screenshots/week3-tests-passing.png)

## Scheduled monitoring

The **Monitor** workflow (`.github/workflows/monitor.yml`) runs the checker every 30 minutes and can also be started by hand from the Actions tab. It commits the results to `data/history.json` using the built-in `GITHUB_TOKEN`.

The commit step uses `if: always()`, so results are saved even when a site is down.

**Note:** `sites.txt` deliberately includes a fake URL, so Monitor runs show a red cross because the checker exits with code 1. This is expected and shows that failure detection works. The results are still committed.

![Monitor runs](screenshots/week3-monitor-runs.png)

![Results committed by the workflow](screenshots/week3-results-commits.png)

## Project layout

```
check.py                       the checker
sites.txt                      sites to check
tests/test_check.py            unit tests
Dockerfile                     container image
.github/workflows/test.yml     CI: lint and tests
.github/workflows/monitor.yml  scheduled monitoring
data/history.json              history written by the monitor
```
