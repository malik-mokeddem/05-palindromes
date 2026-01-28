"""Vérification de palindromes (avec désaccentuation et nettoyage)."""


def ispalindrome(p):
    """Retourne True si la chaîne p est un palindrome, False sinon."""
    table = str.maketrans({
        "à": "a", "â": "a", "ä": "a",
        "ç": "c",
        "é": "e", "è": "e", "ê": "e", "ë": "e",
        "î": "i", "ï": "i",
        "ô": "o", "ö": "o",
        "ù": "u", "û": "u", "ü": "u",
        "ÿ": "y",
        "œ": "oe", "æ": "ae",
    })
    p = p.lower().translate(table)
    p = "".join(ch for ch in p if ch.isalnum())
    return p == p[::-1]


def main():
    """Teste ispalindrome sur quelques exemples."""
    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()
