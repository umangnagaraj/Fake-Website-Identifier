# LinkLens — Fake Website Identifier

A beginner-friendly cybersecurity project that analyses URL text for common warning indicators using Python and Flask.

## Features
- URL text analysis without visiting the submitted website
- Checks for HTTP, unusual URL length, sensitive keywords, IP-address hostnames, `@` symbols, multiple hyphens and punycode
- Simple score and readable findings
- Responsive web interface

## Requirements
- Python 3.10 or newer
- Flask

## Run on Windows
1. Open this folder in VS Code.
2. Open **Terminal → New Terminal**.
3. Install dependencies:

   ```bash
   py -m pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   py app.py
   ```

5. Keep the terminal open and visit **http://127.0.0.1:5000** in your browser.
6. To stop the server, return to the terminal and press `Ctrl + C`.

## Project structure

```text
Fake-Website-Identifier/
├── app.py
├── detector.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

**Important limitation:** This project uses basic heuristics. Its score is not proof that a website is safe or fraudulent. HTTPS only encrypts a connection; it does not establish that a website is trustworthy. For learning and demonstrations, enter URL text only—do not open suspicious links.
