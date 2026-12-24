import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from zadaniya.zadanie_1 import WeakPasswordError, check_password, vvod_parolya


class TestPassword(unittest.TestCase):
    def test_correct(self):
        self.assertIsNone(check_password("Abcdefg1"))

    def test_short(self):
        with self.assertRaises(WeakPasswordError):
            check_password("Abc1")

    def test_no_digits(self):
        with self.assertRaises(WeakPasswordError):
            check_password("Abcdefgh")

    def test_no_upper(self):
        with self.assertRaises(WeakPasswordError):
            check_password("abcdefg1")

    def test_no_lower(self):
        with self.assertRaises(WeakPasswordError):
            check_password("ABCDEFG1")

    def test_mask(self):
        with self.assertRaises(WeakPasswordError) as error:
            check_password("abcd1234")
        self.assertEqual(error.exception.password, "********")
        self.assertEqual(error.exception.reason, "нет заглавных букв")
        self.assertNotIn("abcd1234", str(error.exception))

    def test_retry(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["abc", "Abcdefg1"]):
            with redirect_stdout(output):
                vvod_parolya()
        self.assertIn("WeakPasswordError", output.getvalue())
        self.assertIn("Пароль принят.", output.getvalue())
