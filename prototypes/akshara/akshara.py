"""Dvidisha's initial Devanagari orthographic reversal profile."""

import unicodedata

VIRAMA = "\u094d"
NUKTA = "\u093c"
VOWELS = frozenset("अआइईउऊऋॠऌॡएऐओऔ")
CONSONANTS = frozenset("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह")
VOWEL_SIGNS = frozenset("ािीुूृॄॢॣेैोौ")
POST_VOWEL_MARKS = frozenset("ँंः")
SEPARATORS = frozenset(" \t\n।॥ऽ.,!?-:;()")


def segment(text: str) -> tuple[str, ...]:
    """Split NFC-normalized text into orthographic units and separators."""
    text = unicodedata.normalize("NFC", text)
    tokens = []
    i = 0
    while i < len(text):
        start = i
        char = text[i]
        i += 1
        if char in SEPARATORS:
            tokens.append(char)
            continue

        if char in CONSONANTS:
            while True:
                if i < len(text) and text[i] == NUKTA:
                    i += 1
                if i == len(text) or text[i] != VIRAMA:
                    break
                i += 1
                if i == len(text) or text[i] not in CONSONANTS:
                    break
                i += 1

            if text[i - 1] == VIRAMA:
                tokens.append(text[start:i])
                continue
            if i < len(text) and text[i] in VOWEL_SIGNS:
                i += 1
        elif char not in VOWELS:
            raise ValueError(f"Unsupported U+{ord(char):04X} at NFC index {start}")

        if i < len(text) and text[i] in POST_VOWEL_MARKS:
            i += 1
        tokens.append(text[start:i])
    return tuple(tokens)


def reverse(text: str) -> str:
    """Reverse tokens and reject results whose token boundaries change."""
    reversed_tokens = segment(text)[::-1]
    result = "".join(reversed_tokens)
    if segment(result) != reversed_tokens:
        raise ValueError("Reversal would merge orthographic units at a virama")
    return result
