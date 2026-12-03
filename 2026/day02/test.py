import unittest

from .solution import *


class Test(unittest.TestCase):
    def setUp(self):
        self.input_file = read_file("inputs/input.txt", __file__)
        self.test_file1 = read_file("inputs/test1.txt", __file__)
        self.test_file2 = read_file("inputs/test2.txt", __file__)
        self.test_file3 = read_file("inputs/test3.txt", __file__)
        self.test_file4 = read_file("inputs/test4.txt", __file__)
        self.test_file5 = read_file("inputs/test5.txt", __file__)
        self.test_file6 = read_file("inputs/test6.txt", __file__)
        self.test_file7 = read_file("inputs/test7.txt", __file__)
        self.test_file8 = read_file("inputs/test8.txt", __file__)

    def testPart1(self):
        self.assertEqual(3270, calculate_distance(self.input_file))

    def testPart2(self):
        self.assertEqual(5431, maximize_distance(self.input_file))

    def testPart1Example1(self):
        self.assertEqual(16, calculate_distance(self.test_file1))

    def testPartExample2(self):
        self.assertEqual(11, calculate_distance(self.test_file2))

    def testPartExample3(self):
        self.assertEqual(30, calculate_distance(self.test_file3))

    def testPartExample4(self):
        self.assertEqual(35, calculate_distance(self.test_file4))

    def testPart2Example1(self):
        self.assertEqual(32, maximize_distance(self.test_file5))

    def testPart2Example2(self):
        self.assertEqual(33, maximize_distance(self.test_file6))

    def testPart2Example3(self):
        self.assertEqual(55, maximize_distance(self.test_file7))
    
    def testPart2Example4(self):
        self.assertEqual(103, maximize_distance(self.test_file8))

if __name__ == "__main__":
    unittest.main()
