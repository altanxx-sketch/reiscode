import unittest
import io
from contextlib import redirect_stderr
from reiscore.messages import message, MESSAGES, error_message
from reiscore.errors import report_error

class MessageTests(unittest.TestCase):
    def test_random_message(self):
        self.assertIn(message("start"), MESSAGES["start"])

    def test_modes(self):
        self.assertEqual(message("success", "plain"), "İşlem başarılı.")
        self.assertEqual(message("success", "reis"), "İş tamam reis!")

    def test_error_details(self):
        stream = io.StringIO()
        with redirect_stderr(stream):
            report_error(NameError("x"))
        self.assertIn("REIS_002_ISIM", stream.getvalue())
        self.assertIn("Ellaam", stream.getvalue())
        self.assertIn("NameError: x", stream.getvalue())

    def test_plain_error(self):
        self.assertEqual(error_message("NameError", "plain"), "İşlem başarısız.")
