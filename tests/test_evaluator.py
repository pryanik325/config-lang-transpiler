"""Тесты вычислителя."""

import unittest

from src.evaluator import (
    collect_constants,
    evaluate_expression,
    resolve_value,
)


class TestEvaluateNumber(unittest.TestCase):
    """Тесты вычисления чисел."""

    def test_binary_ten(self):
        """Тест: 0b1010 = 10."""
        expr = ('number', '0b1010')
        result = evaluate_expression(expr, {})
        self.assertEqual(result, 10)

    def test_binary_one(self):
        """Тест: 0b1 = 1."""
        expr = ('number', '0b1')
        result = evaluate_expression(expr, {})
        self.assertEqual(result, 1)


class TestEvaluateName(unittest.TestCase):
    """Тесты вычисления имен."""

    def test_defined_name(self):
        """Тест определенного имени."""
        expr = ('name', 'x')
        constants = {'x': 42}
        result = evaluate_expression(expr, constants)
        self.assertEqual(result, 42)

    def test_undefined_name(self):
        """Тест неопределенного имени."""
        expr = ('name', 'y')
        with self.assertRaises(ValueError):
            evaluate_expression(expr, {})


class TestEvaluateAdd(unittest.TestCase):
    """Тесты сложения."""

    def test_add_numbers(self):
        """Тест сложения чисел."""
        expr = ('add', ('number', '0b1010'), ('number', '0b1'))
        result = evaluate_expression(expr, {})
        self.assertEqual(result, 11)

    def test_add_with_name(self):
        """Тест сложения с именем."""
        expr = ('add', ('name', 'x'), ('number', '0b1'))
        constants = {'x': 10}
        result = evaluate_expression(expr, constants)
        self.assertEqual(result, 11)

    def test_add_string_number(self):
        """Тест сложения строки и числа."""
        expr = ('add', ('name', 's'), ('number', '0b1'))
        constants = {'s': 'hello'}
        with self.assertRaises(ValueError):
            evaluate_expression(expr, constants)


class TestEvaluateMin(unittest.TestCase):
    """Тесты функции min."""

    def test_min_two_numbers(self):
        """Тест min двух чисел."""
        expr = (
            'func', 'min',
            [('number', '0b1010'), ('number', '0b1')]
        )
        result = evaluate_expression(expr, {})
        self.assertEqual(result, 1)

    def test_min_wrong_args(self):
        """Тест min с неверным числом аргументов."""
        expr = ('func', 'min', [('number', '0b1')])
        with self.assertRaises(ValueError):
            evaluate_expression(expr, {})


class TestEvaluateChr(unittest.TestCase):
    """Тесты функции chr."""

    def test_chr_ascii_a(self):
        """Тест chr(65) = 'A'."""
        expr = ('func', 'chr', [('number', '0b1000001')])
        result = evaluate_expression(expr, {})
        self.assertEqual(result, 'A')

    def test_chr_wrong_type(self):
        """Тест chr со строкой."""
        expr = ('func', 'chr', [('name', 's')])
        constants = {'s': 'hello'}
        with self.assertRaises(ValueError):
            evaluate_expression(expr, constants)


class TestCollectConstants(unittest.TestCase):
    """Тесты сбора констант."""

    def test_collect_simple(self):
        """Тест сбора простых констант."""
        ast = [
            ('def', 'x', ('number', '0b1010')),
            ('def', 'y', ('number', '0b1')),
        ]
        constants = collect_constants(ast)
        self.assertEqual(constants['x'], 10)
        self.assertEqual(constants['y'], 1)

    def test_collect_dependent(self):
        """Тест сбора зависимых констант."""
        ast = [
            ('def', 'x', ('number', '0b1010')),
            ('def', 'y', (
                'const',
                ('add', ('name', 'x'), ('number', '0b1'))
            )),
        ]
        constants = collect_constants(ast)
        self.assertEqual(constants['y'], 11)


class TestResolveValue(unittest.TestCase):
    """Тесты разрешения значений."""

    def test_resolve_number(self):
        """Тест разрешения числа."""
        node = ('number', '0b1010')
        result = resolve_value(node, {})
        self.assertEqual(result, 10)

    def test_resolve_dict(self):
        """Тест разрешения словаря."""
        node = ('dict', [('a', ('number', '0b1'))])
        result = resolve_value(node, {})
        self.assertEqual(result, {'a': 1})


if __name__ == '__main__':
    unittest.main()