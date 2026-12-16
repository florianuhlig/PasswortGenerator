from generator import PasswordGenerator, PasswordHash

MIN_LENGTH = PasswordGenerator.MIN_LENGTH
MAX_LENGTH = PasswordGenerator.MAX_LENGTH
YES = ("true", "yes", "y")
SHA_TYPE="sha512"
hasher = PasswordHash(SHA_TYPE)

print("########################")
print("## Password Generator ##")
print("########################")
print("")
print("Anforderungen:")
print(f"  - mindestens {MIN_LENGTH} Zeichen")
print(f"  - höchstens {MAX_LENGTH} Zeichen")
print("")

while True:
    try:
        chars = int(input("How many characters? "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if chars < MIN_LENGTH:
        print(f"At least {MIN_LENGTH} characters, please!")
    elif chars > MAX_LENGTH:
        print(f"No more than {MAX_LENGTH} characters!")
    else:
        break

answer = input("Should the password contain special characters? (true,yes,y | defaults to False) ")
special_characters = answer.strip().lower() in YES

answer = input("Exclude ambiguous characters like 0/O, 1/l/I? (true,yes,y | defaults to False) ")
exclude_ambiguous = answer.strip().lower() in YES

generator = PasswordGenerator(special_characters, exclude_ambiguous)
pwd = generator.generate(chars)

print("")
print("Your password: ", pwd)
print("Password hash: ", hasher.hashen(pwd))
