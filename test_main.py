import unittest
import string
from unittest.mock import patch
from main import (
    generate_password,
    check_strength,
    calculate_score,
    get_suggestions
)


class TestPasswordTool(unittest.TestCase):

    def test_password_length(self):
        password = generate_password(20)
        self.assertEqual(len(password), 20)

    def test_minimum_length(self):
        password = generate_password(12)
        self.assertEqual(len(password), 12)

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_password(5)

    def test_character_diversity(self):
        password = generate_password(20)

        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))
        self.assertTrue(any(c in string.punctuation for c in password))

    def test_strong_password(self):
        with patch("main.most_common_passwords", set()):
            result = check_strength("Test!2026AbcX")
            self.assertEqual(result, [True, True, True, True, True])

    def test_weak_password(self):
        with patch("main.most_common_passwords", set()):
            result = check_strength("abc")
            self.assertEqual(result, [True, False, False, False, False])

    def test_common_password(self):
        with patch("main.most_common_passwords", {"123456"}):
            self.assertEqual(
                check_strength("123456"), "common_password"
            )

    def test_maximum_score(self):
        score, level = calculate_score([True] * 5)
        self.assertEqual(score, 100)
        self.assertEqual(level, "Cok Guclu")

    def test_minimum_score(self):
        score, level = calculate_score([False] * 5)
        self.assertEqual(score, 0)
        self.assertEqual(level, "Zayif")

    def test_suggestions(self):
        suggestions = get_suggestions(
            [True, False, True, False, False]
        )
        self.assertEqual(len(suggestions), 3)

    def test_no_suggestions(self):
        self.assertEqual(get_suggestions([True] * 5), [])


if __name__ == "__main__":
    unittest.main()
