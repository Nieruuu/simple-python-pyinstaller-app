import unittest

import app


class TestApp(unittest.TestCase):
    def test_page_shows_result(self):
        self.assertIn("Hasil: 12.5", app.render_page("10.5", "2"))

    def test_page_escapes_input(self):
        self.assertNotIn("<script>", app.render_page("<script>", "x"))


if __name__ == "__main__":
    unittest.main()
