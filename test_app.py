import unittest
from unittest.mock import patch
from hello import hello


class TestHello(unittest.TestCase):

    @patch("builtins.print")
    def test_hello(self, mock_print):
        hello()
        mock_print.assert_called_once_with("Hello, World!")


if __name__ == "__main__":
    unittest.main()