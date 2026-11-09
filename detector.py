import ipaddress
import re
from urllib.parse import urlparse

SUSPICIOUS_WORDS = (
    "login", "verify", "account", "update", "secure",
    "banking", "password", "signin", "confirm", "wallet"
)

def analyze_url(raw_url):
    """Analyse URL text using simple indicators. Does not visit the website."""
    raw_url = (raw_url or "").strip()

    if not raw_url or any(ch.isspace() for ch in raw_url):
        return {
            "score": 0,
            "level": "Invalid URL",
            "results": ["Enter a URL without spaces, for example: example.com."]
        }

    candidate = raw_url if "://" in raw_url else "https://" + raw_url
    parsed = urlparse(candidate)
    domain = parsed.hostname or ""

    if parsed.scheme not in ("http", "https") or not domain:
        return {
            "score": 0,
            "level": "Invalid URL",
            "results": ["The URL could not be interpreted. Check its format."]
        }

    # Reject malformed hostnames and invalid ports.
    try:
        parsed.port
    except ValueError:
        return {
            "score": 0,
            "level": "Invalid URL",
            "results": ["The URL contains an invalid port number."]
        }

    score = 0
    findings = []

    if parsed.scheme == "https":
        findings.append("HTTPS is present. This encrypts the connection but does not prove the site is legitimate.")
    else:
        score += 15
        findings.append("The URL uses HTTP rather than HTTPS.")

    if len(candidate) > 75:
        score += 10
        findings.append("The URL is unusually long.")

    found_words = sorted({word for word in SUSPICIOUS_WORDS if word in candidate.lower()})
    if found_words:
        score += 15
        findings.append("Potentially sensitive keywords appear in the URL: " + ", ".join(found_words) + ".")

    try:
        ipaddress.ip_address(domain)
        score += 25
        findings.append("The hostname is an IP address rather than a conventional domain name.")
    except ValueError:
        findings.append("The hostname is not a plain IP address.")

    if "@" in candidate:
        score += 20
        findings.append("The URL contains an @ symbol, which can make the actual destination harder to notice.")

    if domain.count("-") >= 3:
        score += 10
        findings.append("The domain contains several hyphens.")

    if "xn--" in domain.lower():
        score += 15
        findings.append("The domain uses punycode encoding; check for look-alike characters.")

    score = min(score, 100)

    if score < 20:
        level = "Lower indicator score"
    elif score < 50:
        level = "Some warning indicators"
    else:
        level = "Several warning indicators"

    if not findings:
        findings.append("No indicators were found by these basic checks.")

    return {"score": score, "level": level, "results": findings}
