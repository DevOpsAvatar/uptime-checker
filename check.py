import sys        # lets us set the exit code
import requests   # lets us visit websites
import argparse   # lets us parse command line arguments
import json       # lets us print JSON


def load_sites(path):
    sites = []                      # an empty list
    with open(path) as file:        # open the file; it closes automatically
        for line in file:           # go through it line by line
            url = line.strip()      # remove spaces and the newline
            if url:                 # skip blank lines
                sites.append(url)
    return sites


def check_site(url):
    try:
        response = requests.get(url, timeout=5)   # give up after 5 seconds of silence
    except requests.exceptions.RequestException:  # the request failed
        return url, "DOWN", "-", "-"

    ms = round(response.elapsed.total_seconds() * 1000)
    if response.status_code < 400:
        state = "UP"
    else:
        state = "DOWN"
    return url, state, response.status_code, ms


def main():
    parser = argparse.ArgumentParser(description="Check whether websites are up.")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    args = parser.parse_args()

    results = []
    for url in load_sites("sites.txt"):
        site, state, code, ms = check_site(url)
        results.append({"site": site, "state": state, "code": code, "time_ms": ms})

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"{'SITE':<45}{'STATE':<8}{'CODE':<8}TIME (ms)")
        for r in results:
            print(f"{r['site']:<45}{r['state']:<8}{r['code']:<8}{r['time_ms']}")

    if any(r["state"] == "DOWN" for r in results):
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
