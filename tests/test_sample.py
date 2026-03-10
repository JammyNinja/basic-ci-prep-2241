# pylint: disable-all

import unittest

class TestSample(unittest.TestCase):
    def test_sample(self):
        # We are simply checking whether 42==42!
        self.assertEqual(42, 42)

    def test_your_code(self):
        #run your function on a test case

        #test your result by asserting

        #done
        self.assertEqual(69, 420)
