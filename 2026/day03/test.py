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
        self.test_file9 = read_file("inputs/test9.txt", __file__)
        self.test_file10 = read_file("inputs/test10.txt", __file__)
        self.test_file11 = read_file("inputs/test11.txt", __file__)
        self.test_file12 = read_file("inputs/test12.txt", __file__)
        self.test_file13 = read_file("inputs/test13.txt", __file__)
        self.test_file14 = read_file("inputs/test14.txt", __file__)
        self.test_file15 = read_file("inputs/test15.txt", __file__)
        self.test_file16 = read_file("inputs/test16.txt", __file__)
        self.test_file17 = read_file("inputs/test17.txt", __file__)


    def testPart1Example1(self):
        self.assertEqual(1, count_squares(self.test_file1))

    def testPart1Example2(self):
        self.assertEqual(1, count_squares(self.test_file2))

    def testPart1Example3(self):
        self.assertEqual(1, count_squares(self.test_file3))
    
    def testPart1Example4(self):
        self.assertEqual(1, count_squares(self.test_file4))

    def testPart1Example5(self):
        self.assertEqual(2, count_squares(self.test_file5))

    def testPart1Example6(self):
        self.assertEqual(2, count_squares(self.test_file6))

    def testPart1Example7(self):
        self.assertEqual(2, count_squares(self.test_file7))

    def testPart1Example8(self):
        self.assertEqual(2, count_squares(self.test_file8))

    def testPart1Example9(self):
        self.assertEqual(5, count_squares(self.test_file9))

    def testPart1Example10(self):
        self.assertEqual(30, count_squares(self.test_file10))


    def testPart1(self):
        self.assertEqual(343, count_squares(self.input_file))


    def testPart2Example1(self):
        self.assertEqual(1, count_squares(self.test_file1, rotate=True))
    
    def testPart2Example2(self):
        self.assertEqual(1, count_squares(self.test_file11, rotate=True))

    def testPart2Example3(self):
        self.assertEqual(1, count_squares(self.test_file12, rotate=True))
    
    def testPart2Example4(self):
        self.assertEqual(1, count_squares(self.test_file13, rotate=True))

    def testPart2Example5(self):
        self.assertEqual(6, count_squares(self.test_file14, rotate=True))

    def testPart2Example6(self):
        self.assertEqual(6, count_squares(self.test_file15, rotate=True))

    def testPart2Example7(self):
        self.assertEqual(5, count_squares(self.test_file16, rotate=True))

    def testPart2Example8(self):
        self.assertEqual(196, count_squares(self.test_file17, rotate=True))




if __name__ == "__main__":
    unittest.main()
