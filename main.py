import re

phishing_keywords = [
    "urgent",
    "click here",
    "verify",
    "bank",
    "password",
    "login",
    "suspended",
    "limited time",
    "free",
    "winner",
    "claim",
    "account",
]

message = input("Paste Email or Message:\n\n")

print("\n----- Analysis Result -----\n")

flag = False

# Check suspicious keywords
for keyword in phishing_keywords:
    if keyword.lower() in message.lower():
        print(f"⚠ Suspicious Keyword Found: {keyword}")
        flag = True

# Check URLs
urls = re.findall(r"https?://\S+|www\.\S+", message)

if urls:
    print("\n⚠ Suspicious Links:")
    for url in urls:
        print(url)
    flag = True

if flag:
    print("\nRisk Level : HIGH")
    print("This message may be a phishing attempt.")
else:
    print("No obvious phishing indicators detected.")