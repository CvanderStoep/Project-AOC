import unittest

from day2 import travel_distance


class Day2Test(unittest.TestCase):

    def test_travel_distance_roygbv(self):
        self.assertEqual(11, travel_distance('roygbv'))

    def test_travel_distance_vbgyor(self):
        self.assertEqual(30, travel_distance('vbgyor'))

    def test_travel_distance_vvvvvv(self):
        self.assertEqual(35, travel_distance('vvvvvv'))


if __name__ == '__main__':
    unittest.main()
