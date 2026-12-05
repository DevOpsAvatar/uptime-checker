import argparse
import json
import os
import sys
from datetime import datetime, timezone

import requests

# Settings come from environment variables, with defaults
SITES_FILE = os.getenv("SITES_FILE", "sites.txt")
RESULTS_FILE = os.getenv("RESULTS_FILE", "results/history.json")
TIMEOUT = float(os.getenv("TIMEOUT", "5"))


def load_sites(path):
    with open(path) as file:
        return [line.strip() for line in file if line.strip()]


def check_site(url):
    checked_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    try:
        response = requests.get(url, timeout=TIMEOUT, headers={"User-Agent": "UptimeWatch/1.0 (https://github.com/DevOpsAvatar/uptime-checker)"})
        code = response.status_code
        ms = round(response.elapsed.total_seconds() * 1000)
        state = "UP" if code < 400 else "DOWN"
    except requests.exceptions.RequestException:
        code, ms, state = "-", "-", "DOWN"
    return {"time": checked_at, "site": url, "state": state,
            "code": code, "time_ms": ms}


def load_history(path):
    if not os.path.exists(path):          # first run: no file yet
        return []
    try:
        with open(path) as file:
            history = json.load(file)
        if isinstance(history, list):
            return history
    except ValueError:                    # the file isn't valid JSON
        pass
    os.replace(path, path + ".corrupt")   # keep the bad file as a backup
    print("Warning: results file was corrupted, starting a new one",
          file=sys.stderr)
    return []


def save_results(path, results):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    history = load_history(path) + results   # old entries + new ones
    with open(path, "w") as file:
        json.dump(history, file, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Check whether websites are up.")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    args = parser.parse_args()

    results = [check_site(url) for url in load_sites(SITES_FILE)]
    save_results(RESULTS_FILE, results)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"{'SITE':<45}{'STATE':<8}{'CODE':<8}TIME (ms)")
        for r in results:
            print(f"{r['site']:<45}{r['state']:<8}{r['code']:<8}{r['time_ms']}")

    sys.exit(1 if any(r["state"] == "DOWN" for r in results) else 0)


if __name__ == "__main__":
    main()
