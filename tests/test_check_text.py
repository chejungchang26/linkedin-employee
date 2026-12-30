import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))
from check_text import check


class CheckText(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(check("post", "We cut build time in half. #DevEx")[1:], ([], []))

    def test_limits(self):
        for kind, limit in (("post", 3000), ("headline", 220), ("about", 2600), ("note", 200)):
            self.assertFalse(check(kind, "x" * limit)[1])
            self.assertTrue(check(kind, "x" * (limit + 1))[1])

    def test_empty(self):
        self.assertTrue(check("post", " \n")[1])

    def test_emoji_counts_as_two(self):
        self.assertEqual(check("post", "🎉")[0], 2)

    def test_placeholder(self):
        self.assertIn("line 2", check("post", "Hi\n[ADD: number]")[1][0])

    def test_key_is_not_echoed(self):
        key = "ghp_" + "a" * 30
        errors = check("post", key)[1]
        self.assertTrue(errors)
        self.assertNotIn(key, errors[0])

    def test_warnings(self):
        for text in ("This is confidential", "这个项目尚未发布", "a@example.com",
                     "https://wiki.corp/x", "**bold**", "#a #b #c #d"):
            self.assertTrue(check("post", text)[2], text)

    def test_url_fragment_is_not_a_hashtag(self):
        self.assertFalse(check("post", "https://x.com/#a https://x.com/#b https://x.com/#c https://x.com/#d")[2])


if __name__ == "__main__":
    unittest.main()
