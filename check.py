import sys        # lets us set the exit code
import requests   # lets us visit websites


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
    any_down = False
    print(f"{'SITE':<45}{'STATE':<8}{'CODE':<8}TIME (ms)")

    for url in load_sites("sites.txt"):
        site, state, code, ms = check_site(url)
        print(f"{site:<45}{state:<8}{code:<8}{ms}")
        if state == "DOWN":
            any_down = True

    if any_down:
        sys.exit(1)   # 1 means something is wrong
    sys.exit(0)       # 0 means all good


if __name__ == "__main__":   # run main() when the file is run directly
    main()
