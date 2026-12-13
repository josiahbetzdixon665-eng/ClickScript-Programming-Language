# © 2026 josiahbetzdixon665-eng. All Rights Reserved.

# region Imports
import os
from dataclasses import dataclass
# endregion
# region Nodes
class Nodes:
    @dataclass
    class Token:
        type: str
        value: any
    @dataclass
    class LetNode:
        var_name: str
        value: any

    @dataclass
    class WriteNode:
        value: any

    @dataclass
    class NumberNode:
        value: int

    @dataclass
    class VarNode:
        var_name: str

    @dataclass
    class BinOpNode:
        left: any
        op: str
        right: any

    @dataclass
    class UnaryOpNode:
        op: str
        node: any

    @dataclass
    class ClsNode:
        pass

    @dataclass
    class BoolNode:
        value: bool

    @dataclass
    class CheckNode:
        value: any

    @dataclass
    class IfElseNode:
        condition: any
        then_body: list
        else_body: list

    @dataclass
    class StringNode:
        value: str

# endregion
# region Lexer
class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
    def tokenize(self):
        tokens = [] 
        while self.pos < len(self.text):
            char = self.text[self.pos]
            if char.isspace():
                self.pos += 1
            elif char == '=':
                if self.pos + 1 < len(self.text) and self.text[self.pos + 1] == '=':
                    tokens.append(Nodes.Token('EQEQ', '=='))
                    self.pos += 2
                else:
                    tokens.append(Nodes.Token('EQUALS', '='))
                    self.pos += 1
            elif char == '!':
                if self.pos + 1 < len(self.text) and self.text[self.pos + 1] == '=':
                    tokens.append(Nodes.Token('NEQ', '!='))
                    self.pos += 2
                else:
                    raise SyntaxError('Unknown Character: !')
            elif char == '<':
                if self.pos + 1 < len(self.text) and self.text[self.pos + 1] == '=':
                    tokens.append(Nodes.Token('LTE', '<='))
                    self.pos += 2
                else:
                    tokens.append(Nodes.Token('LT', '<'))
                    self.pos += 1
            elif char == '>':
                if self.pos + 1 < len(self.text) and self.text[self.pos + 1] == '=':
                    tokens.append(Nodes.Token('GTE', '>='))
                    self.pos += 2
                else:
                    tokens.append(Nodes.Token('GT', '>'))
                    self.pos += 1
            elif char == ';':
                tokens.append(Nodes.Token('SEMI', ';'))
                self.pos += 1
            elif char == "+":
                tokens.append(Nodes.Token('PLUS', '+'))
                self.pos += 1
            elif char == "-":
                tokens.append(Nodes.Token('MINUS', '-'))
                self.pos += 1
            elif char == "/":
                tokens.append(Nodes.Token('DIV', '/'))
                self.pos += 1
            elif char == "*":
                tokens.append(Nodes.Token('MUL', '*'))
                self.pos += 1
            elif char == "(":
                tokens.append(Nodes.Token('LPAREN', '('))
                self.pos += 1
            elif char == ")":
                tokens.append(Nodes.Token('RPAREN', ')'))
                self.pos += 1
            elif char == "{":
                tokens.append(Nodes.Token('LBRACE', '{'))
                self.pos += 1
            elif char == "}":
                tokens.append(Nodes.Token('RBRACE', '}'))
                self.pos += 1
            elif char in ("'", '"'):
                quote_type = char
                self.pos += 1
                string_val = ''
                while self.pos < len(self.text) and self.text[self.pos] != quote_type:
                    string_val += self.text[self.pos]
                    self.pos += 1
                if self.pos >= len(self.text):
                    raise SyntaxError("Unterminated string literal")
                self.pos += 1
                tokens.append(Nodes.Token("STRING", string_val))
            elif char.isdigit():
                num = ''
                dot_count = 0
                while self.pos < len(self.text) and (self.text[self.pos].isdigit() or self.text[self.pos] == '.'):
                    if self.text[self.pos] == '.':
                        dot_count += 1
                        if dot_count > 1:
                            raise SyntaxError("Invalid number: multiple decimal points.")
                    num += self.text[self.pos]
                    self.pos += 1
                if dot_count == 1:
                    tokens.append(Nodes.Token('NUMBER', float(num)))
                else:
                    tokens.append(Nodes.Token('NUMBER', int(num)))
            elif char.isalpha():
                word = ''
                while self.pos < len(self.text) and self.text[self.pos].isalnum():
                    word += self.text[self.pos]
                    self.pos += 1
                if word == 'let':
                    tokens.append(Nodes.Token('LET', 'let'))
                elif word == 'write':
                    tokens.append(Nodes.Token('WRITE', 'write'))
                elif word == 'cls':
                    tokens.append(Nodes.Token('CLS', 'cls'))
                elif word == 'check':
                    tokens.append(Nodes.Token('CHECK', 'check'))
                elif word == 'True':
                    tokens.append(Nodes.Token('BOOL', True))
                elif word == 'False':
                    tokens.append(Nodes.Token('BOOL', False))
                elif word == 'if':
                    tokens.append(Nodes.Token('IF', 'if'))
                elif word == 'else':
                    tokens.append(Nodes.Token('ELSE', 'else'))
                else:
                    tokens.append(Nodes.Token('ID', word))
            else:
                raise SyntaxError(f"Unknown character: {char}")
        return tokens
# endregion
# region Parser
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
    def eat(self, expected_type):
        if self.pos >= len(self.tokens):
            raise SyntaxError(f"Expected {expected_type}, but reached the end of the code.")
        token = self.tokens[self.pos]
        if token.type == expected_type:
            self.pos += 1
            return token
        raise SyntaxError(f"Expected {expected_type}, got {token.type}")
    def current_token(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None
    def parse_factor(self):
        token = self.current_token()
        if token is None:
            raise SyntaxError("Expected number, variabe or '(', got end of code")
        elif token.type == "NUMBER":
            self.eat('NUMBER')
            return Nodes.NumberNode(token.value)
        elif token.type == "ID":
            self.eat('ID')
            return Nodes.VarNode(token.value)
        elif token.type == "LPAREN":
            self.eat('LPAREN')
            node = self.parse_comparison()
            self.eat('RPAREN')
            return node
        elif token.type == "PLUS":
            self.eat('PLUS')
            return Nodes.UnaryOpNode('+', self.parse_factor())
        elif token.type == "MINUS":
            self.eat('MINUS')
            return Nodes.UnaryOpNode('-', self.parse_factor())
        elif token.type == "BOOL":
            self.eat('BOOL')
            return Nodes.BoolNode(token.value)
        elif token.type == "STRING":
            self.eat('STRING')
            return Nodes.StringNode(token.value)
        raise SyntaxError(f"Unexpected token in expression: {token.type}")
    def parse_term(self):
        node = self.parse_factor()
        while self.current_token() and self.current_token().type in ('MUL', 'DIV'):
            op = self.eat(self.current_token().type).value
            node = Nodes.BinOpNode(node, op, self.parse_factor())
        return node
    def parse_comparison(self):
        node = self.parse_expr()
        while self.current_token() and self.current_token().type in ('EQEQ', 'NEQ', 'LT', 'GT', 'LTE', 'GTE'):
            op = self.eat(self.current_token().type).value
            node = Nodes.BinOpNode(node, op, self.parse_expr())
        return node
    def parse_expr(self):
        node = self.parse_term()
        while self.current_token() and self.current_token().type in ('PLUS', 'MINUS'):
            op = self.eat(self.current_token().type).value
            node = Nodes.BinOpNode(node, op, self.parse_term())
        return node
    def parse_let(self):
        self.eat('LET')
        var_name = self.eat('ID').value
        self.eat('EQUALS')
        value = self.parse_comparison()
        self.eat('SEMI')
        return Nodes.LetNode(var_name, value)
    def parse_check(self):
        self.eat('CHECK')
        value = self.parse_comparison()
        self.eat('SEMI')
        return Nodes.CheckNode(value)
    def parse_write(self):
        self.eat('WRITE')
        if self.current_token() and self.current_token().type == 'ID' and self.pos + 1 < len(self.tokens) and self.tokens[self.pos + 1].type == 'EQUALS':
            var_name = self.eat('ID').value
            self.eat('EQUALS')
            value = self.parse_comparison()
            self.eat('SEMI')
            return Nodes.WriteNode(Nodes.LetNode(var_name, value))
        expr = self.parse_comparison()
        self.eat('SEMI')
        return Nodes.WriteNode(expr)
    def parse_cls(self):
        self.eat('CLS')
        self.eat('SEMI')
        return Nodes.ClsNode()
    def parse_statement(self):
        token = self.current_token()
        if token.type == "LET":
            return self.parse_let()
        elif token.type == "WRITE":
            return self.parse_write()
        elif token.type == "CLS":
            return self.parse_cls()
        elif token.type == "CHECK":
            return self.parse_check()
        elif token.type == "IF":
            return self.parse_if()
        else:
            raise SyntaxError(f"Unexpected command: {token.value}")
    def parse_block(self):
        self.eat('LBRACE')
        statements = []
        while self.current_token() and self.current_token().type != "RBRACE":
            statements.append(self.parse_statement())
        self.eat('RBRACE')
        return statements
    def parse_if(self):
        self.eat('IF')
        condition = self.parse_comparison()
        then_body = self.parse_block()
        else_body = []
        if self.current_token() and self.current_token().type == "ELSE":
            self.eat('ELSE')
            else_body = self.parse_block()
        return Nodes.IfElseNode(condition, then_body, else_body)

# endregion
# region Interperter

class Interpreter:
    def __init__(self):
        self.variables = {} 
    def evaluate(self, node):
        if isinstance(node, Nodes.NumberNode):
            return node.value
        elif isinstance(node, Nodes.VarNode):
            if node.var_name not in self.variables:
                raise NameError(f"Variable '{node.var_name}' does not exist")
            return self.variables[node.var_name]
        elif isinstance(node, Nodes.StringNode):
            return node.value
        elif isinstance(node, Nodes.BinOpNode):
            left_val = self.evaluate(node.left)
            right_val = self.evaluate(node.right)
            if node.op == "+":
                return left_val + right_val
            elif node.op == "-":
                return left_val - right_val
            elif node.op == "*":
                return left_val * right_val
            elif node.op == "/":
                if right_val == 0:
                    raise ZeroDivisionError("Cannot divide by 0")
                return left_val / right_val
            elif node.op == "==":
                return left_val == right_val
            elif node.op == "!=":
                return left_val != right_val
            elif node.op == "<":
                return left_val < right_val
            elif node.op == "<=":
                return left_val <= right_val
            elif node.op == ">":
                return left_val > right_val
            elif node.op == ">=":
                return left_val >= right_val
        elif isinstance(node, Nodes.UnaryOpNode):
            val = self.evaluate(node.node)
            if node.op == "-":
                return -val
            return val
        elif isinstance(node, Nodes.BoolNode):
            return node.value
    def run(self, node):
        if isinstance(node, Nodes.LetNode):
            val = self.evaluate(node.value)
            self.variables[node.var_name] = self.evaluate(node.value)
            return val
        elif isinstance (node, Nodes.WriteNode):
            if isinstance(node.value, Nodes.LetNode):
                val = self.run(node.value)
                print(val)
            else:
                print(self.evaluate(node.value))
        elif isinstance (node, Nodes.ClsNode):
            os.system("cls" if os.name == 'nt' else 'clear')
            print("ClickScript Version 3 (type 'exit' to quit)")
        elif isinstance(node, Nodes.CheckNode):
            val = self.evaluate(node.value)
            if not isinstance(val, bool):
                raise TypeError(f"'check' expected a Boolean (True/False), got {type(val).__name__}.")
            print(val)
        elif isinstance(node, Nodes.IfElseNode):
            condition_val = self.evaluate(node.condition)
            if not isinstance(condition_val, bool):
                raise TypeError(f"'if' condition expected a Boolean, got {type(condition_val).__name__}")
            branch = node.then_body if condition_val else node.else_body
            for stmt in branch:
                self.run(stmt)
# endregion
# region Terminal
print("ClickScript Version 3 (type 'exit' to quit)")
interpreter = Interpreter()
code_buffer = ""
scope_depth = 0
while True:
    prompt = ">" * (scope_depth + 1) + " "
    user_code = input(prompt)
    if user_code.strip() == "exit" and scope_depth == 0:
        break
    if user_code.strip() == "":
        continue
    code_buffer += user_code + "\n"
    scope_depth += user_code.count('{') - user_code.count('}')
    if scope_depth < 0:
        print("ClickScript Error: Unexpected '}'")
        print(f"ClickScript Error: User typed '{user_code}'")
        code_buffer = ""
        scope_depth = 0
        continue
    if scope_depth == 0:
        try:
            tokens = Lexer(code_buffer).tokenize()
            parser = Parser(tokens)
            while parser.current_token() is not None:
                ast_node = parser.parse_statement()
                interpreter.run(ast_node)
        except(SyntaxError, NameError, ZeroDivisionError, TypeError) as err:
            print(f"ClickScript Error: {err}")
            print(f"ClickScript Error: User typed '{user_code}'")
        finally:
            code_buffer = ""
# endregion
