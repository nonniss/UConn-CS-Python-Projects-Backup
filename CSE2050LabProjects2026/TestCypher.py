# Your Name: Alondra Martinez
# Gradescope HW Assignment 1

import Cypher
import unittest
import random

class TestCypher(unittest.TestCase):

    def test_cypher_naive(self):
        """should shift letters + message appropriately"""
        msg = "Hi, my name is Nikola Jokic"  #changing it to my all time favorite player nikola jokic  #jokic glazer  #jokic is THE goat
        expected_out = "djlpK!pjpoP!po!-jIjlpKjO"
        self.assertEqual(Cypher.cypher_naive(msg, shift=1, offset=2), expected_out)

    def test_opt_provided(self):
        """cypher_opt should produce the same result as cypher_naive on a known input"""
        msg = "Hi, my name is Nikola Jokic"
        shift = 1
        offset = 2
        expected_out = "djlpK!pjpoP!po!-jIjlpKjO"
        self.assertEqual(Cypher.cypher_opt(msg, shift=shift, offset=offset), expected_out)

    def test_opt_random(self):
        """Tests our optimized algorithm using the naive version on random messages"""
        random.seed(42)
        for i in range(20):
            length = random.randint(0, 200)
            msg = ''.join([chr(random.randint(32, 126)) for _ in range(length)])
            shift = random.randint(0, 10)
            offset = random.randint(0, max(1, length))

            self.assertEqual(
                Cypher.cypher_opt(msg, shift=shift, offset=offset),
                Cypher.cypher_naive(msg, shift=shift, offset=offset)
            )


if __name__ == '__main__':
    unittest.main()