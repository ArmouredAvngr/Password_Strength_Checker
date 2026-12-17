import string
import math

letters_lower = string.ascii_lowercase
letters_upper = string.ascii_uppercase
digits = string.digits
specials = string.punctuation

password = input("Enter your password: ")

password_length = len(password)

def calc_pool_size(password):
    pool_size = 0
    if any(letter in password for letter in letters_lower):
        pool_size = pool_size + len(letters_lower)
    if any(letters in password for letters in letters_upper):
        pool_size = pool_size + len(letters_upper)
    if any(digit in password for digit in digits):
        pool_size = pool_size + len(digits)
    if any(special in password for special in specials):
        pool_size = pool_size + len(specials)
    return pool_size

pool_size = calc_pool_size(password)

entropy = password_length * (math.log2(pool_size))

print(round(entropy, 1))

combinations = 2 ** entropy

seconds_to_crack = combinations / (10 **11)

print(seconds_to_crack)


if seconds_to_crack < 1:
    print("Instant")
elif seconds_to_crack < 60:
    print(seconds_to_crack, "seconds")
elif seconds_to_crack < 3600:
    minutes = (seconds_to_crack / 60)
    print(minutes, "minutes")
elif seconds_to_crack < 86400:
    hours = seconds_to_crack / 3600
    print(hours, "hours")
elif seconds_to_crack < 31536000:
    days = seconds_to_crack / 86400
    print((days, "days"))
elif seconds_to_crack < 