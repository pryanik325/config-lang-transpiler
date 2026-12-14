"""Парсер учебного конфигурационного языка."""

from lark import Lark, Transformer

from src.grammar import GRAMMAR


def create_parser():
    """Создать и вернуть экземпляр парсера Lark."""
    return Lark(
        GRAMMAR,
        parser='earley',
        start='start',
        keep_all_tokens=False
    )


class ConfigTransformer(Transformer):
    """Трансформатор дерева разбора в AST."""

    def start(self, items):
        """Обработать стартовое правило."""
        return [item for item in items if item is not None]

    def statement(self, items):
        """Обработать правило statement."""
        return items[0]

    def def_stmt(self, items):
        """Обработать объявление константы."""
        name = str(items[0])
        value = items[1]
        return ('def', name, value)

    def top_pair(self, items):
        """Обработать пару верхнего уровня."""
        name = str(items[0])
        value = items[1]
        return ('pair', name, value)

    def value(self, items):
        """Обработать значение."""
        return items[0]

    def NUMBER(self, token):
        """Обработать токен числа."""
        return ('number', str(token))

    def STRING(self, token):
        """Обработать токен строки."""
        text = str(token)[1:-1]
        return ('string', text)

    def dict_literal(self, items):
        """Обработать литерал словаря."""
        pairs = items[0]
        return ('dict', pairs)

    def pair_list(self, items):
        """Обработать список пар."""
        return list(items)

    def pair(self, items):
        """Обработать пару ключ-значение."""
        name = str(items[0])
        value = items[1]
        return (name, value)

    def const_expr(self, items):
        """Обработать константное выражение."""
        expr = items[0]
        return ('const', expr)

    def expr(self, items):
        """Обработать выражение."""
        return items[0]

    def add_expr(self, items):
        """Обработать выражение сложения."""
        if len(items) == 1:
            return items[0]
        left = items[0]
        right = items[1]
        return ('add', left, right)

    def func_call(self, items):
        """Обработать вызов функции."""
        func_name = items[0]
        args = items[1]
        return ('func', func_name, args)

    def name_ref(self, items):
        """Обработать ссылку на имя."""
        name = items[0]
        return ('name', name)

    def num_ref(self, items):
        """Обработать числовой атом."""
        return items[0]

    def FUNC_NAME(self, token):
        """Обработать токен имени функции."""
        return str(token)

    def NAME(self, token):
        """Обработать токен имени."""
        return str(token)

    def expr_list(self, items):
        """Обработать список выражений."""
        return list(items)


def parse_text(text):
    """Разобрать текст конфигурации и вернуть AST."""
    parser = create_parser()
    tree = parser.parse(text)
    transformer = ConfigTransformer()
    return transformer.transform(tree)