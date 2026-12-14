"""Интеграционные тесты."""

import unittest

from src.evaluator import collect_constants
from src.parser import parse_text
from src.transpiler import transpile_to_toml


class TestIntegrationServer(unittest.TestCase):
    """Тест конфигурации сервера."""

    def test_server_config(self):
        """Тест полной конфигурации сервера."""
        text = """
REM Server configuration
(def port 0b1001110000);
(def timeout 0b1111101000);

server: {
    host: 'localhost',
    port: ![port],
    timeout: ![timeout]
}
"""
        ast = parse_text(text)
        constants = collect_constants(ast)
        result = transpile_to_toml(ast, constants)
        self.assertIn('port = 624', result)
        self.assertIn('timeout = 1000', result)
        self.assertIn('host = "localhost"', result)


class TestIntegrationDatabase(unittest.TestCase):
    """Тест конфигурации базы данных."""

    def test_db_config(self):
        """Тест конфигурации БД."""
        text = """
(def max_conn 0b1100100);
(def pool_size 0b1010);

database: {
    name: 'mydb',
    max_connections: ![max_conn],
    pool: {
        size: ![pool_size]
    }
}
"""
        ast = parse_text(text)
        constants = collect_constants(ast)
        result = transpile_to_toml(ast, constants)
        self.assertIn('max_connections = 100', result)
        self.assertIn('[database.pool]', result)


class TestIntegrationApp(unittest.TestCase):
    """Тест конфигурации приложения."""

    def test_app_config(self):
        """Тест конфигурации приложения с chr."""
        text = """
(def version_code 0b1000001);
(def log_level 0b10);

application: {
    name: 'MyApp',
    version: ![chr(version_code)],
    logging: {
        level: ![log_level]
    }
}
"""
        ast = parse_text(text)
        constants = collect_constants(ast)
        result = transpile_to_toml(ast, constants)
        self.assertIn('version = "A"', result)
        self.assertIn('level = 2', result)


class TestIntegrationMinFunc(unittest.TestCase):
    """Тест функции min."""

    def test_min_in_config(self):
        """Тест min в конфигурации."""
        text = """
(def a 0b1010);
(def b 0b1111);

result: ![min(a, b)]
"""
        ast = parse_text(text)
        constants = collect_constants(ast)
        result = transpile_to_toml(ast, constants)
        self.assertIn('result = 10', result)


if __name__ == '__main__':
    unittest.main()