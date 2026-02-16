import os
import re
import requests
input_file = "input.txt"
if not os.path.exists(input_file):
    print(" input.txt file not found!")
    exit()
with open(input_file, "r") as file:
    content = file.read()
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
emails = re.findall(email_pattern, content)
emails = list(set(emails))
output_file = "sorting_emails.txt"
with open(output_file, "w") as file:
    for email in emails:
        file.write(email + "\n")
print(f"✔ {len(emails)} email(s) sorting and saved to {output_file}")
try:
    response = requests.get("https://api.github.com", timeout=5)
    response.raise_for_status()
    print("✔ Internet connection verified using requests module")
except requests.RequestException as e:
    print(f"⚠ Unable to reach the internet: {e}")
