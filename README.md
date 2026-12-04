# Uptime Checker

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
