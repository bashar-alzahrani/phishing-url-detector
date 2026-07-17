import re

def analyze_url(url):
    score = 0

    print("\nURL Analysis Report")
    print("-" * 30)

    if not url.startswith("https://"):
        print("✓ No HTTPS")
        score += 1

    if len(url) > 50:
        print("✓ Long URL")
        score += 1

    suspicious_keywords = [
        "login",
        "verify",
        "secure",
        "update",
        "account",
        "bank"
    ]

    for keyword in suspicious_keywords:
        if keyword in url.lower():
            print(f"✓ Suspicious Keyword: {keyword}")
            score += 1
            break

    ip_pattern = r"\d+\.\d+\.\d+\.\d+"

    if re.search(ip_pattern, url):
        print("✓ IP Address Found")
        score += 1

    print(f"\nRisk Score: {score}")

    if score >= 3:
        print("Result: Potential Phishing URL")
    else:
        print("Result: Low Risk")


if __name__ == "__main__":
    test_url = "http://secure-paypal-login.verify-user.com"
    analyze_url(test_url)
