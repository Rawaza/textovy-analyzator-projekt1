import sys
import string

USERS = {
    "bob": "123",
    "Lukas": "pass123",
    "Juraj": "password123",
    "Gregor": "pass123",
}

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.''',
]

SEPARATOR = "-" * 40
TRIM_PUNCT = string.punctuation + "„“‚’—–"


def clean_token(token: str) -> str:
    """Očistí token od interpunkce na okrajích (neuvnitř)."""
    return token.strip(TRIM_PUNCT)


def is_number(token: str) -> bool:
    """Vrací True, pokud je token celé číslo (jen cifry)."""
    return token.isdigit()


def analyze(text: str) -> dict:
    """Vrátí slovník se statistikami a histogramem délek."""
    raw_tokens = text.split()
    tokens = [clean_token(t) for t in raw_tokens if clean_token(t)]

    total_words = len(tokens)
    titlecase = sum(1 for w in tokens if w.istitle())
    uppercase = sum(1 for w in tokens if w.isupper() and w.isalpha())
    lowercase = sum(1 for w in tokens if w.islower() and w.isalpha())
    numeric = [int(w) for w in tokens if is_number(w)]
    numeric_count = len(numeric)
    numeric_sum = sum(numeric)

    # histogram délek (počítáme všechna očištěná slova vč. čísel)
    lengths = {}
    for w in tokens:
        l = len(w)
        lengths[l] = lengths.get(l, 0) + 1

    return {
        "total_words": total_words,
        "titlecase": titlecase,
        "uppercase": uppercase,
        "lowercase": lowercase,
        "numeric_count": numeric_count,
        "numeric_sum": numeric_sum,
        "lengths": lengths,
    }


def print_histogram(lengths: dict) -> None:
    """Vytiskne sloupcový graf (vzestupně podle délky slova)."""
    print(SEPARATOR)
    print("LEN|  OCCURRENCES  |NR.")
    print(SEPARATOR)
    for length in sorted(lengths):
        stars = "*" * lengths[length]
        # formát podobný ukázce (šířky sloupců pro čitelný výstup)
        print(f"{length:>3}|{stars:<18}|{lengths[length]}")


def main() -> None:
    username = input("username:")
    password = input("password:")

    # kontrola dvojice jméno ~ heslo
    if USERS.get(username) != password:
        print("unregistered user, terminating the program..")
        sys.exit(0)

    print(SEPARATOR)
    print(f"Welcome to the app, {username}")
    print(f"We have {len(TEXTS)} texts to be analyzed.")
    print(SEPARATOR)

    choice = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

    if not choice.isdigit():
        print("Invalid input, terminating the program..")
        sys.exit(0)

    idx = int(choice) - 1
    if idx < 0 or idx >= len(TEXTS):
        print("Selected number out of range, terminating..")
        sys.exit(0)

    result = analyze(TEXTS[idx])

    print(SEPARATOR)
    print(f"There are {result['total_words']} words in the selected text.")
    print(f"There are {result['titlecase']} titlecase words.")
    print(f"There are {result['uppercase']} uppercase words.")
    print(f"There are {result['lowercase']} lowercase words.")
    print(f"There are {result['numeric_count']} numeric strings.")
    print(f"The sum of all the numbers {result['numeric_sum']}")
    print_histogram(result["lengths"])


if __name__ == "__main__":
    main()