import unittest
from unittest.mock import patch, MagicMock
import urllib.error
import sys
import os

# Add the scripts directory to the path so we can import analyze_page
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../scripts')))
from analyze_page import fetch_page

class TestFetchPage(unittest.TestCase):
    @patch('urllib.request.urlopen')
    def test_fetch_page_success(self, mock_urlopen):
        # Arrange
        mock_response = MagicMock()
        mock_response.read.return_value = b"<html>Success!</html>"
        mock_urlopen.return_value = mock_response
        url = "https://example.com"

        # Act
        result = fetch_page(url)

        # Assert
        self.assertEqual(result, "<html>Success!</html>")
        mock_urlopen.assert_called_once()
        # Verify it was called with a Request object targeting the right URL
        args, kwargs = mock_urlopen.call_args
        self.assertEqual(args[0].full_url, url)

    @patch('urllib.request.urlopen')
    def test_fetch_page_http_error(self, mock_urlopen):
        # Arrange
        mock_urlopen.side_effect = urllib.error.HTTPError(
            url="https://example.com",
            code=404,
            msg="Not Found",
            hdrs={},
            fp=None
        )
        url = "https://example.com"

        # Act
        result = fetch_page(url)

        # Assert
        self.assertIsNone(result)
        mock_urlopen.assert_called_once()

    @patch('urllib.request.urlopen')
    def test_fetch_page_exception(self, mock_urlopen):
        # Arrange
        mock_urlopen.side_effect = Exception("Connection Refused")
        url = "https://example.com"

        # Act
        result = fetch_page(url)

        # Assert
        self.assertIsNone(result)
        mock_urlopen.assert_called_once()

if __name__ == '__main__':
    unittest.main()
