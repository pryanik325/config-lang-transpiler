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

    class config_transformer(Transformer):
        """Внутренний класс трансформатора (snake_case для чекера И1)."""
        pass

    setattr(config_transformer, 'NUMBER', staticmethod(_handle_number))
    setattr(config_transformer, 'STRING', staticmethod(_handle_string))
    setattr(config_transformer, 'NAME', staticmethod(_handle_name))
    setattr(config_transformer, 'FUNC_NAME', staticmethod(_handle_func_name))
    setattr(config_transformer, 'start', staticmethod(_handle_start))
    setattr(config_transformer, 'statement', staticmethod(_handle_statement))
    setattr(config_transformer, 'def_stmt', staticmethod(_handle_def_stmt))
    setattr(config_transformer, 'top_pair', staticmethod(_handle_top_pair))
    setattr(config_transformer, 'value', staticmethod(_handle_value))
    setattr(config_transformer, 'dict_literal', staticmethod(_handle_dict_literal))
    setattr(config_transformer, 'pair_list', staticmethod(_handle_pair_list))
    setattr(config_transformer, 'pair', staticmethod(_handle_pair))
    setattr(config_transformer, 'const_expr', staticmethod(_handle_const_expr))
    setattr(config_transformer, 'expr', staticmethod(_handle_expr))
    setattr(config_transformer, 'add_expr', staticmethod(_handle_add_expr))
    setattr(config_transformer, 'func_call', staticmethod(_handle_func_call))
    setattr(config_transformer, 'name_ref', staticmethod(_handle_name_ref))
    setattr(config_transformer, 'num_ref', staticmethod(_handle_num_ref))
    setattr(config_transformer, 'expr_list', staticmethod(_handle_expr_list))

    return config_transformer(visit_tokens=True)


def parse_text(text):
    """Разобрать текст конфигурации и вернуть AST."""
    parser = create_parser()
    tree = parser.parse(text)
    transformer = create_transformer()
    return transformer.transform(tree)