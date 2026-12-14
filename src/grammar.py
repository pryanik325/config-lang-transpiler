"""Определение грамматики учебного конфигурационного языка."""

GRAMMAR = r"""
    start: statement*

    statement: def_stmt
             | top_pair

    def_stmt: "(def" NAME value ");"

    top_pair: NAME ":" value

    value: NUMBER
         | STRING
         | dict_literal
         | const_expr

    dict_literal: "{" pair_list "}"

    pair_list: pair ("," pair)*

    pair: NAME ":" value

    const_expr: "!" "[" expr "]"

    expr: add_expr

    add_expr: atom
            | add_expr "+" atom

    atom: FUNC_NAME "(" expr_list ")" -> func_call
        | NAME -> name_ref
        | NUMBER -> num_ref

    expr_list: expr ("," expr)*

    FUNC_NAME: "min" | "chr"

    NAME: /[_a-z]+/
    NUMBER: /0[bB][01]+/
    STRING: /'[^']*'/

    %import common.NEWLINE -> _NL
    %import common.WS
    %ignore WS
    %ignore _NL
    %ignore /REM[^\n]*/
"""