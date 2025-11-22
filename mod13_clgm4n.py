import unittest
from datetime import date
from utils import (
    norm_symbol,
    validate_chart_type,
    validate_time_series,
    parse_date,
    validate_range,
    InputError,
)


class TestSymbolValidation(unittest.TestCase):
    def test_valid_symbols(self):
        """Valid symbols: capitalized, 1–7 alphabetic characters."""
        valid = ["A", "MSFT", "AAPL", "TSLA", "abcdefg"]
        for sym in valid:
            with self.subTest(symbol=sym):
                result = norm_symbol(sym)
                self.assertEqual(result, sym.strip().upper())

    def test_symbol_lowercase_is_capitalized(self):
        self.assertEqual(norm_symbol("aapl"), "AAPL")
        self.assertEqual(norm_symbol(" msft "), "MSFT")

    def test_symbol_too_long(self):
        with self.assertRaises(InputError):
            norm_symbol("TOOLONGSYM")  # > 7 chars

    def test_symbol_non_alpha_rejected(self):
        invalid = ["AAPL1", "BRK.A", "AA-", "A A", "!AAPL", ""]
        for sym in invalid:
            with self.subTest(symbol=sym):
                with self.assertRaises(InputError):
                    norm_symbol(sym)


class TestChartTypeValidation(unittest.TestCase):
    def test_valid_chart_types(self):
        """Chart type must be '1' or '2'."""
        for c in ["1", "2"]:
            with self.subTest(value=c):
                result = validate_chart_type(c)
                self.assertEqual(result, c)

    def test_invalid_chart_types(self):
        invalid = ["0", "3", "x", "", " ", "10"]
        for c in invalid:
            with self.subTest(value=c):
                with self.assertRaises(InputError):
                    validate_chart_type(c)


class TestTimeSeriesValidation(unittest.TestCase):
    def test_valid_time_series(self):
        """Time series must be 1–4."""
        for c in ["1", "2", "3", "4"]:
            with self.subTest(value=c):
                result = validate_time_series(c)
                self.assertEqual(result, c)

    def test_invalid_time_series(self):
        invalid = ["0", "5", "9", "", " ", "x"]
        for c in invalid:
            with self.subTest(value=c):
                with self.assertRaises(InputError):
                    validate_time_series(c)


class TestDateValidation(unittest.TestCase):
    def test_valid_dates(self):
        """Dates must be in YYYY-MM-DD format."""
        d = parse_date("2024-01-31")
        self.assertIsInstance(d, date)
        self.assertEqual(d.year, 2024)
        self.assertEqual(d.month, 1)
        self.assertEqual(d.day, 31)

    def test_invalid_date_formats(self):
        invalid = [
            "01-31-2024",
            "2024/01/01",
            "2024-1-1",
            "2024-13-01",
            "2024-00-10",
            "2024-02-30",
            "",
            "abcd-ef-gh",
        ]
        for s in invalid:
            with self.subTest(value=s):
                with self.assertRaises(InputError):
                    parse_date(s)

    def test_validate_range_success(self):
        """validate_range should return two dates (start before end)."""
        b, e = validate_range("2024-01-01", "2024-01-31")
        self.assertIsInstance(b, date)
        self.assertIsInstance(e, date)
        self.assertLess(b, e)

    def test_validate_range_rejects_end_before_start(self):
        with self.assertRaises(InputError):
            validate_range("2024-02-01", "2024-01-01")


if __name__ == "__main__":
    unittest.main()
