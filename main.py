import requests
import json
import csv

def read_urls(filename):
    # Read URLs from a text file and return them as a list.
    with open(filename, "r", encoding="utf-8") as file:
        urls = [line.strip() for line in file if line.strip()]

    return urls

def fetch_website(url):
    """Send an HTTP GET request and return the response."""
    try:
        response = requests.get(
            url,
            timeout=15,
            allow_redirects=True
        )
        return response

    except requests.RequestException as error:
        print(f"Error accessing {url}: {error}")
        return None


def extract_headers(response):
    """Extract CORS and CSP headers from an HTTP response."""

    cors_headers = [
        "Access-Control-Allow-Origin",
        "Access-Control-Allow-Credentials",
        "Access-Control-Allow-Methods",
        "Access-Control-Allow-Headers",
        "Access-Control-Expose-Headers"
    ]

    csp_headers = [
        "Content-Security-Policy",
        "Content-Security-Policy-Report-Only"
    ]

    cors = {}
    csp = {}

    for header in cors_headers:
        value = response.headers.get(header)
        if value is not None:
            cors[header] = value

    for header in csp_headers:
        value = response.headers.get(header)
        if value is not None:
            csp[header] = value

    return cors, csp


def save_json(results, filename):
    """Save scan results to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print(f"\nJSON results saved to {filename}")


def save_csv(results, filename):
    """Save scan results to a CSV file."""

    fieldnames = [
        "input_url",
        "final_url",
        "status_code",
        "has_cors",
        "has_csp",
        "cors",
        "csp",
        "error"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for result in results:
            row = result.copy()
            row["cors"] = json.dumps(row["cors"])
            row["csp"] = json.dumps(row["csp"])
            writer.writerow(row)

    print(f"CSV results saved to {filename}")
    





if __name__ == "__main__":
    urls = read_urls("urls.txt")
    results = []

    for url in urls:
        response = fetch_website(url)

        if response is None:
            result = {
                "input_url": url,
                "final_url": "",
                "status_code": None,
                "has_cors": False,
                "has_csp": False,
                "cors": {},
                "csp": {},
                "error": "Request failed"
            }

            results.append(result)
            continue

        cors, csp = extract_headers(response)

        result = {
            "input_url": url,
            "final_url": response.url,
            "status_code": response.status_code,
            "has_cors": bool(cors),
            "has_csp": bool(csp),
            "cors": cors,
            "csp": csp,
            "error": ""
        }

        results.append(result)

        print(f"\n{'=' * 50}")
        print(f"Input URL: {url}")
        print(f"Final URL: {response.url}")
        print(f"Status Code: {response.status_code}")
        print(f"Has CORS: {result['has_cors']}")
        print(f"Has CSP: {result['has_csp']}")

        print("\nCORS Headers:")
        if cors:
            for header, value in cors.items():
                print(f"{header}: {value}")
        else:
            print("No CORS headers found.")

        print("\nCSP Headers:")
        if csp:
            for header, value in csp.items():
                print(f"{header}: {value}")
        else:
            print("No CSP headers found.")

    save_json(results, "output/results.json")
    save_csv(results, "output/results.csv")

