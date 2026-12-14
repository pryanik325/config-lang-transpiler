"""Вычислитель константных выражений."""

MIN_ARGS_COUNT = 2
CHR_ARGS_COUNT = 1


def evaluate_expression(expr, constants):
    """Вычислить константное выражение."""
    node_type = expr[0]

    if node_type == 'number':
        return _eval_number(expr[1])

    if node_type == 'name':
        return _eval_name(expr[1], constants)

    if node_type == 'add':
        return _eval_add(expr[1], expr[2], constants)

    if node_type == 'func':
        return _eval_func(expr[1], expr[2], constants)

    raise ValueError(f"Неизвестный тип выражения: {node_type}")


def _eval_number(num_str):
    """Вычислить числовой литерал."""
    return int(num_str, 2)


def _eval_name(name, constants):
    """Вычислить ссылку на имя."""
    if name not in constants:
        raise ValueError(f"Неопределенная константа: {name}")
    return constants[name]


def _eval_add(left_expr, right_expr, constants):
    """Вычислить сложение."""
    left = evaluate_expression(left_expr, constants)
    right = evaluate_expression(right_expr, constants)

    if isinstance(left, str) or isinstance(right, str):
        raise ValueError("Нельзя складывать строку и число")

    return left + right


def _eval_func(func_name, args, constants):
    """Вычислить вызов функции."""
    if func_name == 'min':
        return _eval_min(args, constants)
    if func_name == 'chr':
        return _eval_chr(args, constants)
    raise ValueError(f"Неизвестная функция: {func_name}")


def _eval_min(args, constants):
    """Вычислить функцию min."""
    if len(args) != MIN_ARGS_COUNT:
        raise ValueError("min() требует ровно 2 аргумента")
    left = evaluate_expression(args[0], constants)
    right = evaluate_expression(args[1], constants)
    return min(left, right)


def _eval_chr(args, constants):
    """Вычислить функцию chr."""
    if len(args) != CHR_ARGS_COUNT:
        raise ValueError("chr() требует ровно 1 аргумент")
    value = evaluate_expression(args[0], constants)
    if not isinstance(value, int):
        raise ValueError("chr() требует целочисленный аргумент")
    return chr(value)


def collect_constants(ast):
    """Собрать определения констант из AST."""
    constants = {}
    for node in ast:
        if node[0] == 'def':
            name = node[1]
            value_node = node[2]
            if value_node[0] == 'number':
                constants[name] = _eval_number(value_node[1])
            elif value_node[0] == 'string':
                constants[name] = value_node[1]
            elif value_node[0] == 'const':
                constants[name] = evaluate_expression(
                    value_node[1], constants
                )
    return constants


def resolve_value(value_node, constants):
    """Разрешить узел значения, вычисляя const-выражения."""
    node_type = value_node[0]

    if node_type == 'number':
        return _eval_number(value_node[1])

    if node_type == 'string':
        return value_node[1]

    if node_type == 'dict':
        pairs = value_node[1]
        result = {}
        for pair in pairs:
            key = pair[0]
            val = resolve_value(pair[1], constants)
            result[key] = val
        return result

    if node_type == 'const':
        return evaluate_expression(value_node[1], constants)

    raise ValueError(f"Неизвестный тип значения: {node_type}")