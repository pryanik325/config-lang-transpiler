"""Тесты парсера."""

import unittest

from src.parser import parse_text


class TestParserNumbers(unittest.TestCase):
    """Тесты парсинга чисел."""

    def test_binary_lower(self):
        """Тест двоичного числа с нижним префиксом."""
        text = "x: 0b1010"
        ast = parse_text(text)
        self.assertEqual(len(ast), 1)
        value = ast[0][2]
        self.assertEqual(value[0], 'number')
        self.assertEqual(value[1], '0b1010')

    def test_binary_upper(self):
        """Тест двоичного числа с верхним префиксом."""
        text = "x: 0B1100"
        ast = parse_text(text)
        value = ast[0][2]
        self.assertEqual(value[1], '0B1100')


class TestParserStrings(unittest.TestCase):
    """Тесты парсинга строк."""

    def test_simple_string(self):
        """Тест простой строки."""
        text = "x: 'hello'"
        ast = parse_text(text)
        value = ast[0][2]
        self.assertEqual(value[0], 'string')
        self.assertEqual(value[1], 'hello')

    def test_empty_string(self):
        """Тест пустой строки."""
        text = "x: ''"
        ast = parse_text(text)
        value = ast[0][2]
        self.assertEqual(value[1], '')


class TestParserDicts(unittest.TestCase):
    """Тесты парсинга словарей."""

    def test_simple_dict(self):
        """Тест простого словаря."""
        text = "x: { a: 0b1, b: 0b10 }"
        ast = parse_text(text)
        value = ast[0][2]
        self.assertEqual(value[0], 'dict')
        pairs = value[1]
        self.assertEqual(len(pairs), 2)

    def test_nested_dict(self):
        """Тест вложенного словаря."""
        text = "x: { a: { b: 0b11 } }"
        ast = parse_text(text)
        value = ast[0][2]
        inner = value[1][0][1]
        self.assertEqual(inner[0], 'dict')


class TestParserDef(unittest.TestCase):
    """Тесты парсинга def."""

    def test_def_number(self):
        """Тест def с числом."""
        text = "(def x 0b1010);"
        ast = parse_text(text)
        self.assertEqual(ast[0][0], 'def')
        self.assertEqual(ast[0][1], 'x')

    def test_def_string(self):
        """Тест def со строкой."""
        text = "(def name 'hello');"
        ast = parse_text(text)
        value = ast[0][2]
        self.assertEqual(value[0], 'string')


class TestParserConst(unittest.TestCase):
    """Тесты парсинга const-выражений."""

    def test_const_name(self):
        """Тест const с именем."""
        text = "x: ![my_var]"
        ast = parse_text(text)
        value = ast[0][2]
        self.assertEqual(value[0], 'const')

    def test_const_add(self):
        """Тест const со сложением."""
        text = "x: ![a + 0b1]"
        ast = parse_text(text)
        expr = ast[0][2][1]
        self.assertEqual(expr[0], 'add')

    def test_const_func(self):
        """Тест const с функцией."""
        text = "x: ![min(a, b)]"
        ast = parse_text(text)
        expr = ast[0][2][1]
        self.assertEqual(expr[0], 'func')


class TestParserComments(unittest.TestCase):
    """Тесты обработки комментариев."""

    def test_rem_comment(self):
        """Тест REM-комментария."""
        text = "REM this is comment\nx: 0b1"
        ast = parse_text(text)
        self.assertEqual(len(ast), 1)

    def test_rem_inline(self):
        """Тест REM-комментария в строке."""
        text = "x: 0b1010 REM inline comment"
        ast = parse_text(text)
        self.assertEqual(len(ast), 1)


if __name__ == '__main__':
    unittest.main()