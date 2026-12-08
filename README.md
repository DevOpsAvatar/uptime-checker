# Uptime Checker

![Tests](https://github.com/DevOpsAvatar/uptime-checker/actions/workflows/test.yml/badge.svg)

A Python script that checks whether websites are up and how fast they respond.

## Install

```bash
git clone https://github.com/YOUR-USERNAME/uptime-checker.git
cd uptime-checker
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python check.py
```

Edit `sites.txt` (one URL per line) to change which sites are checked.

A site is DOWN if it returns status 400 or higher, or the request fails.
The script exits with 0 if all sites are up and 1 if any is down.

## Output

![Uptime checker output](screenshots/output.png)

All sites up (exit code 0):

![All sites up](screenshots/all-up.png)

Commit history:

![Git commit history](screenshots/git-log.png)

## JSON output

    python check.py --json

![JSON output](screenshots/json-output.png)

## Run with Docker

    docker build -t uptimewatch .
    mkdir -p results
    docker run --rm --user "$(id -u):$(id -g)" -v ./results:/app/results uptimewatch

Change the timeout without rebuilding by adding `-e TIMEOUT=2`.
Change the site list without rebuilding by adding `-v ./sites.txt:/app/sites.txt:ro`.
`SITES_FILE` and `RESULTS_FILE` can also be set with `-e`.

Every run is appended to `results/history.json`. Example entry:

    {
      "time": "2026-12-05T08:50:00+00:00",
      "site": "https://google.com",
      "state": "UP",
      "code": 200,
      "time_ms": 587
    }

![Normal run](screenshots/week2-normal-run.png)
![Short timeout](screenshots/week2-timeout.png)
![History file](screenshots/week2-history.png)
