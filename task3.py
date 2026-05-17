import re

# Open input file
file = open("input.txt", "r")
data = file.read()
file.close()

# Find email addresses
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", data)

# Save emails to output file
output = open("emails.txt", "w")

for email in emails:
    output.write(email + "\n")

output.close()

print("✅ Email addresses extracted and saved to emails.txt")
print("Extracted Emails:", emails)
