import unittest
import unicodedata

from akshara import reverse, segment


class AksharaTests(unittest.TestCase):
    def test_conjunct_and_vowel_sign(self):
        self.assertEqual(segment("अक्षि"), ("अ", "क्षि"))
        self.assertEqual(reverse("अक्षि"), "क्षिअ")
        self.assertEqual(segment("अस्त्रि"), ("अ", "स्त्रि"))

    def test_post_vowel_marks(self):
        self.assertEqual(segment("कँतंमः"), ("कँ", "तं", "मः"))
        self.assertEqual(segment("अंकीः"), ("अं", "कीः"))

    def test_separators(self):
        self.assertEqual(segment("अ कऽ।"), ("अ", " ", "क", "ऽ", "।"))
        self.assertEqual(reverse("अ\tकऽ।\n"), "\n।ऽक\tअ")

    def test_nfc_and_nukta(self):
        self.assertEqual(segment("\u0958ि"), ("क़ि",))
        self.assertEqual(segment("क़्ति"), ("क़्ति",))

    def test_terminal_virama_can_merge_when_reversed(self):
        self.assertEqual(segment("कत्"), ("क", "त्"))
        with self.assertRaisesRegex(ValueError, "merge"):
            reverse("कत्")
        self.assertEqual(reverse("क त्"), "त् क")

    def test_unsupported_and_malformed_input(self):
        for text in ("Latin", "१", "क्\u200dष", "क्\u200cष", "िक", "अा", "कंः", "क्ि", "अ\r\nक", "अ॑"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                segment(text)

    def test_double_reversal(self):
        for text in ("", "अक्षि", "\u0958ि", "कँतंमः", "क त्", "क।\nअऽम"):
            with self.subTest(text=text):
                self.assertEqual(reverse(reverse(text)), unicodedata.normalize("NFC", text))


if __name__ == "__main__":
    unittest.main()
