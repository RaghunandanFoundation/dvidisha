# Dvidisha Devanagari reversal profile v0.1

Normalize text to Unicode NFC. Read characters in their encoded order, so a vowel sign rendered to the left stays with the consonant it follows in the text. Use the explicitly enumerated inventory in `akshara.py`.

- An independent vowel begins a unit and can take one chandrabindu, anusvara, or visarga.
- A consonant begins a unit. It may take a nukta. A virama followed immediately by a supported consonant extends the same unit, so a chain such as स्त्र remains intact. A live consonant or cluster may take one dependent vowel sign and one final chandrabindu, anusvara, or visarga in that order. A dead consonant or cluster ends with a virama and takes neither.
- Space, tab, line feed, danda, double danda, avagraha, and the listed ASCII punctuation are individual separator tokens. Reversal moves them with the token sequence. Downstream experiments can set a different separator policy explicitly.
- Report unsupported or misplaced characters with their code point and index in the normalized text. This profile excludes Vedic accents, join controls, digits, CR line endings, transliteration, and script extensions outside the enumerated inventory.
- Reverse the tokens while preserving their internal code-point order. Re-segment any joined result and require equality with the reversed token sequence. For instance, कत् segments as क + त्, but joining those tokens in reverse yields त्क, which parses as one conjunct. The string reversal rejects that result, while the token list can preserve the intended boundary.
- For every successful string reversal, reversing again yields the NFC-normalized input. The example अक्षि segments as अ + क्षि and reverses as क्षिअ.

The fixtures are synthetic and await Sanskrit review. This orthographic operation does not evaluate pronunciation, word boundaries, grammar, sandhi, meaning, or meter.

Character behavior follows [Unicode 17.0, Chapter 12, Devanagari](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-12/). The token and separator policies are project conventions.

Run the checks with `python -m unittest -v` from this directory.
