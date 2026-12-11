# CORS and CSP Header Retrieval Tool

## 1. Project Overview

This project is a Python-based tool that retrieves and displays CORS (Cross-Origin Resource Sharing) and CSP (Content Security Policy) HTTP response headers from multiple websites.

The tool reads URLs from a text file, sends HTTP GET requests, follows redirects, extracts the relevant response headers, and saves the results in JSON and CSV formats.

## 2. Features

- Read multiple URLs from a text file (`urls.txt`).
- Send HTTP GET requests using the Requests library.
- Follow HTTP redirects automatically.
- Retrieve the final URL and HTTP status code.
- Extract the following CORS headers:
  - Access-Control-Allow-Origin
  - Access-Control-Allow-Credentials
  - Access-Control-Allow-Methods
  - Access-Control-Allow-Headers
  - Access-Control-Expose-Headers
- Extract both enforced and report-only CSP headers:
  - Content-Security-Policy
  - Content-Security-Policy-Report-Only
- Display results in the terminal.
- Export results to JSON and CSV files.
- Handle request errors and continue processing other URLs.

## 3. Requirements

- Python 3
- Requests library

Install the required dependency with:

```bash
pip install -r requirements.txt
```

## 4. Project Structure

```text
cors-csp-retrieval/
├── output/
│   ├── results.json
│   └── results.csv
├── main.py
├── urls.txt
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. How to Run

1. Clone or download this repository.
2. Install the required dependency:

```bash
pip install -r requirements.txt
```

3. Add the target URLs to `urls.txt`, with one URL per line.
4. Open a terminal in the project directory.
5. Run the program:

```bash
python main.py
```

6. View the results in the terminal.
7. Check the generated JSON and CSV files in the `output/` directory.

## 6. Test Results

The tool was tested with five websites:

| Website | HTTP Status | CORS Headers | CSP Policy |
|---|---:|---|---|
| Google | 200 | Not detected | Report-only |
| GitHub | 200 | Not detected | Enforced |
| Wikipedia | 403 | Not detected | Not detected |
| Stack Overflow | 403 | Not detected | Enforced |
| Example.com | 200 | Not detected | Not detected |

The test results show that the tool can retrieve security headers from different websites. Google returned a report-only CSP policy, while GitHub returned an enforced CSP policy.

Although Wikipedia and Stack Overflow returned HTTP 403 responses, the tool was still able to process their responses and extract available headers. For example, Stack Overflow returned a CSP header despite the 403 status code.

## 7. Notes and Limitations

- The tool checks only the specified CORS and CSP response headers.
- A missing CORS header does not necessarily mean that a website does not support CORS in every situation. CORS behavior can depend on the request and response context.
- HTTP 403 responses are still valid HTTP responses and may contain useful security headers.
- The CSP header returned by a website may vary depending on the page, request, or security challenge.
- The results represent the HTTP responses received during testing and may change over time.