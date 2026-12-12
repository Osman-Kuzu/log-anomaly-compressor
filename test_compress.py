import unittest

from compress import compress, template


class CompressTest(unittest.TestCase):
    def test_numbers_share_a_shape(self):
        self.assertEqual(template("job 12 failed"), "job <number> failed")
        counts = compress(["job 12 failed", "job 13 failed", "other"], 2)
        self.assertEqual(counts["job <number> failed"], 2)


if __name__ == "__main__":
    unittest.main()
