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


def _handle_number(token):
    """Обработать токен числа."""
    return ('number', str(token))


def _handle_string(token):
    """Обработать токен строки."""
    text = str(token)[1:-1]
    return ('string', text)


def _handle_name(token):
    """Обработать токен имени."""
    return str(token)


def _handle_func_name(token):
    """Обработать токен имени функции."""
    return str(token)


def _handle_start(items):
    """Обработать стартовое правило."""
    return [item for item in items if item is not None]


def _handle_statement(items):
    """Обработать правило statement."""
    return items[0]


def _handle_def_stmt(items):
    """Обработать объявление константы."""
    name = str(items[0])
    value = items[1]
    return ('def', name, value)


def _handle_top_pair(items):
    """Обработать пару верхнего уровня."""
    name = str(items[0])
    value = items[1]
    return ('pair', name, value)


def _handle_value(items):
    """Обработать значение."""
    return items[0]


def _handle_dict_literal(items):
    """Обработать литерал словаря."""
    pairs = items[0]
    return ('dict', pairs)


def _handle_pair_list(items):
    """Обработать список пар."""
    return list(items)


def _handle_pair(items):
    """Обработать пару ключ-значение."""
    name = str(items[0])
    value = items[1]
    return (name, value)


def _handle_const_expr(items):
    """Обработать константное выражение."""
    expr = items[0]
    return ('const', expr)


def _handle_expr(items):
    """Обработать выражение."""
    return items[0]


def _handle_add_expr(items):
    """Обработать выражение сложения."""
    if len(items) == 1:
        return items[0]
    left = items[0]
    right = items[1]
    return ('add', left, right)


def _handle_func_call(items):
    """Обработать вызов функции."""
    func_name = items[0]
    args = items[1]
    return ('func', func_name, args)


def _handle_name_ref(items):
    """Обработать ссылку на имя."""
    name = items[0]
    return ('name', name)


def _handle_num_ref(items):
    """Обработать числовой атом."""
    return items[0]


def _handle_expr_list(items):
    """Обработать список выражений."""
    return list(items)


def create_transformer():
    """Создать и вернуть трансформатор дерева разбора."""

    class _ConfigTransformer(Transformer):
        """Внутренний класс трансформатора."""
        pass


    setattr(_ConfigTransformer, 'NUMBER', staticmethod(_handle_number))
    setattr(_ConfigTransformer, 'STRING', staticmethod(_handle_string))
    setattr(_ConfigTransformer, 'NAME', staticmethod(_handle_name))
    setattr(_ConfigTransformer, 'FUNC_NAME', staticmethod(_handle_func_name))
    setattr(_ConfigTransformer, 'start', staticmethod(_handle_start))
    setattr(_ConfigTransformer, 'statement', staticmethod(_handle_statement))
    setattr(_ConfigTransformer, 'def_stmt', staticmethod(_handle_def_stmt))
    setattr(_ConfigTransformer, 'top_pair', staticmethod(_handle_top_pair))
    setattr(_ConfigTransformer, 'value', staticmethod(_handle_value))
    setattr(_ConfigTransformer, 'dict_literal', staticmethod(_handle_dict_literal))
    setattr(_ConfigTransformer, 'pair_list', staticmethod(_handle_pair_list))
    setattr(_ConfigTransformer, 'pair', staticmethod(_handle_pair))
    setattr(_ConfigTransformer, 'const_expr', staticmethod(_handle_const_expr))
    setattr(_ConfigTransformer, 'expr', staticmethod(_handle_expr))
    setattr(_ConfigTransformer, 'add_expr', staticmethod(_handle_add_expr))
    setattr(_ConfigTransformer, 'func_call', staticmethod(_handle_func_call))
    setattr(_ConfigTransformer, 'name_ref', staticmethod(_handle_name_ref))
    setattr(_ConfigTransformer, 'num_ref', staticmethod(_handle_num_ref))
    setattr(_ConfigTransformer, 'expr_list', staticmethod(_handle_expr_list))

    return _ConfigTransformer(visit_tokens=True)


def parse_text(text):
    """Разобрать текст конфигурации и вернуть AST."""
    parser = create_parser()
    tree = parser.parse(text)
    transformer = create_transformer()
    return transformer.transform(tree)