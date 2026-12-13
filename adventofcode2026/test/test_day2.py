import unittest

from day2 import travel_distance, travel_distance_fast


class Day2Test(unittest.TestCase):
    examples = {'roygbv': 11, 'vbgyor': 30, 'vvvvvv': 35}

    def test_travel_distance_fast_examples(self):
        for program, distance in self.examples.items():
            with self.subTest(program=program):
                self.assertEqual(distance, travel_distance_fast(program))

    def test_travel_distance_fast_matches_slow(self):
        for program in ['', 'r', 'rr', 'vr', 'rv', 'obbvb', 'gggyyyrrrvvv']:
            with self.subTest(program=program):
                self.assertEqual(travel_distance(program), travel_distance_fast(program))

    def test_travel_distance_roygbv(self):
        self.assertEqual(11, travel_distance('roygbv'))

    def test_travel_distance_vbgyor(self):
        self.assertEqual(30, travel_distance('vbgyor'))

    def test_travel_distance_vvvvvv(self):
        self.assertEqual(35, travel_distance('vvvvvv'))


if __name__ == '__main__':
    unittest.main()
