"""Точка входа транспилятора конфигурационного языка."""

import sys

from src.evaluator import collect_constants
from src.parser import parse_text
from src.transpiler import transpile_to_toml


def main():
    """Запустить транспилятор."""
    input_text = sys.stdin.read()

    try:
        ast = parse_text(input_text)
    except Exception as exc:
        print(f"Ошибка парсинга: {exc}", file=sys.stderr)
        sys.exit(1)

    try:
        constants = collect_constants(ast)
    except Exception as exc:
        print(f"Ошибка вычисления: {exc}", file=sys.stderr)
        sys.exit(1)

    try:
        output = transpile_to_toml(ast, constants)
    except Exception as exc:
        print(f"Ошибка транспиляции: {exc}", file=sys.stderr)
        sys.exit(1)

    print(output, end='')


if __name__ == '__main__':
    main()