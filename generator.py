import secrets
import string
import hashlib

class PasswordGenerator:
    MIN_LENGTH = 6
    MAX_LENGTH = 48
    AMBIGUOUS = "0O1lI|`'\""

    def __init__(self, special_characters=False, exclude_ambiguous=False):
        categories = [string.ascii_uppercase, string.ascii_lowercase, string.digits]
        if special_characters:
            categories.append(string.punctuation)

        if exclude_ambiguous:
            categories = ["".join(c for c in cat if c not in self.AMBIGUOUS)
                          for cat in categories]

        self.categories = categories
        self.alphabet = "".join(categories)

    def generate(self, length):
        if not self.MIN_LENGTH <= length <= self.MAX_LENGTH:
            raise ValueError(
                f"Length must be between {self.MIN_LENGTH} and {self.MAX_LENGTH}."
            )

        # One guaranteed char from each category, the rest random
        password = [secrets.choice(cat) for cat in self.categories]
        password += [secrets.choice(self.alphabet)
                     for _ in range(length - len(password))]

        # Shuffle so the guaranteed chars are not always at the front
        secrets.SystemRandom().shuffle(password)
        return "".join(password)

class PasswordHash:
    def __init__(self, algorithmus):
        self.algorithmus = algorithmus

    def hashen(self, text):
        import hashlib
        return hashlib.new(self.algorithmus, text.encode()).hexdigest()
