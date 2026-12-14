"""Тесты TOML-транспилятора."""

import unittest

from src.transpiler import transpile_to_toml


class TestTranspileSimple(unittest.TestCase):
    """Тесты простой транспиляции."""

    def test_number_value(self):
        """Тест числового значения."""
        ast = [('pair', 'x', ('number', '0b1010'))]
        constants = {}
        result = transpile_to_toml(ast, constants)
        self.assertIn('x = 10', result)

    def test_string_value(self):
        """Тест строкового значения."""
        ast = [('pair', 'name', ('string', 'hello'))]
        constants = {}
        result = transpile_to_toml(ast, constants)
        self.assertIn('name = "hello"', result)

    def test_empty_ast(self):
        """Тест пустого AST."""
        result = transpile_to_toml([], {})
        self.assertEqual(result, '')


class TestTranspileDict(unittest.TestCase):
    """Тесты транспиляции словарей."""

    def test_simple_dict(self):
        """Тест простого словаря."""
        ast = [(
            'pair', 'server',
            ('dict', [('host', ('string', 'localhost'))])
        )]
        constants = {}
        result = transpile_to_toml(ast, constants)
        self.assertIn('[server]', result)
        self.assertIn('host = "localhost"', result)

    def test_nested_dict(self):
        """Тест вложенного словаря."""
        ast = [(
            'pair', 'db',
            ('dict', [
                ('pool', ('dict', [
                    ('size', ('number', '0b1010'))
                ]))
            ])
        )]
        constants = {}
        result = transpile_to_toml(ast, constants)
        self.assertIn('[db.pool]', result)
        self.assertIn('size = 10', result)


class TestTranspileConst(unittest.TestCase):
    """Тесты транспиляции const-выражений."""

    def test_const_resolved(self):
        """Тест разрешения const-выражения."""
        ast = [
            ('def', 'x', ('number', '0b1010')),
            ('pair', 'result', ('const', ('name', 'x'))),
        ]
        constants = {'x': 10}
        result = transpile_to_toml(ast, constants)
        self.assertIn('result = 10', result)


if __name__ == '__main__':
    unittest.main()