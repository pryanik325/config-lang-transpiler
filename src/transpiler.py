"""Транспилятор AST в формат TOML."""

from src.evaluator import resolve_value

TOML_STRING_DELIM = '"'
TOML_INLINE_OPEN = '{'
TOML_INLINE_CLOSE = '}'
TOML_SECTION_OPEN = '['
TOML_SECTION_CLOSE = ']'
TOML_EQUALS = ' = '
TOML_PAIR_SEP = ', '


def transpile_to_toml(ast, constants):
    """Транслировать AST в строку TOML."""
    lines = []
    pairs = []

    for node in ast:
        if node[0] == 'pair':
            pairs.append((node[1], node[2]))

    for key, value_node in pairs:
        resolved = resolve_value(value_node, constants)
        formatted = _format_pair(key, resolved, prefix='')
        lines.extend(formatted)

    if not lines:
        return ''
    return '\n'.join(lines) + '\n'


def _format_pair(key, value, prefix):
    """Форматировать пару ключ-значение для TOML."""
    if prefix:
        full_key = f"{prefix}.{key}"
    else:
        full_key = key

    if isinstance(value, dict):
        return _format_dict(full_key, value)

    formatted_value = _format_value(value)
    return [f"{full_key}{TOML_EQUALS}{formatted_value}"]


def _format_dict(key, data):
    """Форматировать словарь как секцию TOML."""
    lines = []
    header = f"{TOML_SECTION_OPEN}{key}{TOML_SECTION_CLOSE}"
    lines.append(header)

    for sub_key, sub_value in data.items():
        if isinstance(sub_value, dict):
            sub_lines = _format_dict(f"{key}.{sub_key}", sub_value)
            lines.extend(sub_lines)
        else:
            formatted = _format_value(sub_value)
            lines.append(f"{sub_key}{TOML_EQUALS}{formatted}")

    return lines


def _format_value(value):
    """Форматировать значение для TOML."""
    if isinstance(value, str):
        escaped = value.replace('\\', '\\\\').replace('"', '\\"')
        return f"{TOML_STRING_DELIM}{escaped}{TOML_STRING_DELIM}"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, dict):
        items = []
        for k, v in value.items():
            items.append(f"{k}{TOML_EQUALS}{_format_value(v)}")
        joined = TOML_PAIR_SEP.join(items)
        return f"{TOML_INLINE_OPEN}{joined}{TOML_INLINE_CLOSE}"
    return str(value)