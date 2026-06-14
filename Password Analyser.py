import re

# Function to analyze password strength
def check_password_strength(password):

    score = 0

    # Check password length
    if len(password) >= 8:
        score += 1

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1

    # Check numbers
    if re.search(r"\d", password):
        score += 1

    # Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # Display detailed analysis
    print("\nPassword Analysis")
    print("---------------------")

    print("Length:", len(password))

    if re.search(r"[A-Z]", password):
        print("✓ Contains Uppercase Letter")
    else:
        print("✗ No Uppercase Letter")

    if re.search(r"[a-z]", password):
        print("✓ Contains Lowercase Letter")
    else:
        print("✗ No Lowercase Letter")

    if re.search(r"\d", password):
        print("✓ Contains Number")
    else:
        print("✗ No Number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        print("✓ Contains Special Character")
    else:
        print("✗ No Special Character")

    # Password Strength Evaluation
    print("\nStrength Result")
    print("---------------------")

    if score == 5:
        print("Very Strong Password 💪")
    elif score == 4:
        print("Strong Password ✅")
    elif score == 3:
        print("Moderate Password ⚠️")
    elif score == 2:
        print("Weak Password ❌")
    else:
        print("Very Weak Password ❌")


# Main Program
print("===================================")
print("      PASSWORD STRENGTH ANALYZER")
print("===================================")

password = input("Enter Password: ")

check_password_strength(password)
