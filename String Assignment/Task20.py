# Task 20: Bonus challenge - Clean an email address
email = " Hamza.Ali@Gmail.com "
clean = email.strip().lower()
print(clean)
print("@" in clean)
print(clean.endswith(".com"))
at = clean.find("@")
print(at)
username = clean[:at]
print(f"Username: {username}")