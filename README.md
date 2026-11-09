# 🛡️ LinkLens – Fake Website Identifier

A Python-based cybersecurity web application that analyses website URLs and identifies potentially suspicious characteristics using rule-based detection.

LinkLens helps users understand common warning signs associated with suspicious website links through a simple and interactive dashboard.

## 🚀 Project Overview

Phishing websites and fraudulent links are commonly used to trick users into sharing sensitive information.

LinkLens aims to address this problem by analysing URL structures and identifying suspicious indicators that may suggest potential risks.

The application generates a risk score and provides explanations for the detected indicators.

## ✨ Features

- **URL Analysis:** Analyses website URLs for suspicious characteristics.
- **HTTPS Detection:** Checks whether the URL uses HTTPS.
- **Suspicious Keyword Detection:** Identifies potentially suspicious words such as login, verify and password.
- **IP Address Detection:** Identifies URLs that use IP addresses instead of conventional domain names.
- **URL Length Analysis:** Flags unusually long URLs.
- **Special Character Detection:** Checks for unusual characters such as @.
- **Domain Analysis:** Identifies multiple hyphens and punycode encoding.
- **Risk Scoring:** Generates a score between 0 and 100.
- **Interactive Dashboard:** Displays security findings in an easy-to-understand format.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Website structure |
| CSS3 | Website styling |
| JavaScript | Client-side functionality |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Fake-Website-Identifier/
│
├── app.py
├── detector.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Fake-Website-Identifier
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Run the application

```bash
py app.py
```

### 5. Open the application

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

## 🔍 How It Works

1. The user enters a website URL.
2. The Flask application receives the submitted URL.
3. The Python detection engine analyses the URL.
4. Different security indicators are checked.
5. A risk score is calculated.
6. The application displays the analysis results and findings.

## 📊 Risk Classification

The current scoring system uses the following categories:

| Risk Score | Classification |
|---|---|
| 0–19 | Lower indicator score |
| 20–49 | Some warning indicators |
| 50–100 | Several warning indicators |

These classifications represent heuristic warning indicators, not confirmed threat levels.

## 🎯 Project Objectives

- Understand common URL-based phishing indicators.
- Learn Python backend development.
- Understand Flask web application architecture.
- Apply cybersecurity concepts through practical implementation.
- Develop an interactive security analysis tool.

## 🔮 Future Enhancements

- Machine learning-based URL classification.
- Threat intelligence API integration.
- Domain and DNS analysis.
- QR code URL extraction.
- Scan history and analytics dashboard.
- PDF security report generation.
- Brand impersonation detection.

## ⚠️ Disclaimer

LinkLens is an educational cybersecurity project.

It uses basic rule-based URL analysis and does not guarantee that a website is safe or fraudulent. HTTPS does not establish website legitimacy.

The application analyses URL text without visiting the submitted
