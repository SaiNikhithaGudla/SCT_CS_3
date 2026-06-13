import re

password = input("Enter Password: ")

score = 0

if len(password) >= 8:
    score += 1

if re.search(r"[A-Z]", password):
    score += 1

if re.search(r"[a-z]", password):
    score += 1

if re.search(r"\d", password):
    score += 1

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1

print("\nPassword Analysis")

print("Length >= 8:", len(password) >= 8)
print("Uppercase:", bool(re.search(r'[A-Z]', password)))
print("Lowercase:", bool(re.search(r'[a-z]', password)))
print("Number:", bool(re.search(r'\d', password)))
print("Special Character:",
      bool(re.search(r'[!@#$%^&*(),.?\":{}|<>]', password)))

if score == 5:
    print("\nStrength: Strong")
elif score >= 3:
    print("\nStrength: Moderate")
else:
    print("\nStrength: Weak")