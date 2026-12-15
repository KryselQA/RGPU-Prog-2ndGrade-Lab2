
import unittest

from add import add


class TestAdd(unittest.TestCase):

    # 1. Базовый случай: два числа в начале массива
    def test_basic_case(self):
        result = add([2, 7, 11, 15], 9)
        self.assertIn(result, ([0, 1], [1, 0]))

    # 2. Искомые числа находятся не рядом
    def test_not_near_elements(self):
        result = add([1, 5, 3, 8], 9)
        self.assertIn(result, ([0, 3], [3, 0]))

    # 3. Работа с отрицательными числами
    def test_negative_numbers(self):
        result = add([-3, 4, 2, 7], 1)
        self.assertIn(result, ([0, 1], [1, 0]))

    # 4. Работа с повторяющимися числами
    def test_duplicate_numbers(self):
        result = add([3, 3], 6)
        self.assertIn(result, ([0, 1], [1, 0]))

    # 5. Нулевые значения
    def test_zero_values(self):
        result = add([0, 4, -4, 5], 0)
        self.assertIn(result, ([1, 2], [2, 1]))

    # 6. Отсутствие решения
    def test_no_solution(self):
        result = add([1, 2, 3, 4], 10)
        self.assertEqual(result, [])

    # 7. Минимальный размер массива
    def test_minimum_array_size(self):
        result = add([5, 8], 13)
        self.assertIn(result, ([0, 1], [1, 0]))

    # 8. Отрицательная целевая сумма
    def test_negative_target(self):
        result = add([-5, -3, 2, 7], -8)
        self.assertIn(result, ([0, 1], [1, 0]))

    # 9. Проверка, что один элемент нельзя использовать дважды
    def test_same_element_not_used_twice(self):
        result = add([5], 10)
        self.assertEqual(result, [])

    # 10. Проверка больших целых чисел
    def test_large_numbers(self):
        result = add([1000000000, 2000000000, 3000000000], 3000000000)
        self.assertIn(result, ([0, 1], [1, 0]))


if __name__ == "__main__":
    unittest.main()
