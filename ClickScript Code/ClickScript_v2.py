# © 2026 Josiah Betz Dixon. All Rights Reserved.

import os
from dataclasses import dataclass

# Nodes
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
        var_name: str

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

# Lexer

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
                else:
                    tokens.append(Nodes.Token('ID', word))
            else:
                raise SyntaxError(f"Unknown character: {char}")
        return tokens

# Parser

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
        var_name = self.eat('ID').value
        self.eat('SEMI')
        return Nodes.WriteNode(var_name)
    def parse_cls(self):
        self.eat('CLS')
        self.eat('SEMI')
        return Nodes.ClsNode()
        
# Interperter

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
            self.variables[node.var_name] = self.evaluate(node.value)
        elif isinstance (node, Nodes.WriteNode):
            if node.var_name not in self.variables:
                raise NameError(f"Variable {node.var_name} does not exist.")
            print(self.variables[node.var_name])
        elif isinstance (node, Nodes.ClsNode):
            os.system("cls" if os.name == 'nt' else 'clear')
            print("ClickScript Version 2 (type 'exit' to quit)")
        elif isinstance(node, Nodes.CheckNode):
            val = self.evaluate(node.value)
            if not isinstance(val, bool):
                raise TypeError(f"'check' expected a Boolean (True/False), got {type(val).__name__}.")
            print(val)

# Terminal

print("ClickScript Version 2 (type 'exit' to quit)")
interpreter = Interpreter()
while True:
    user_code = input(f"> ")
    if user_code == "exit":
        break
    if user_code.strip() == "":
        continue
    try:
        tokens = Lexer(user_code).tokenize()
        if not tokens:
            continue
        elif tokens[0].type == 'LET':
            parser = Parser(tokens).parse_let()
        elif tokens[0].type == 'WRITE':
            parser = Parser(tokens).parse_write()
        elif tokens[0].type == 'CLS':
            parser = Parser(tokens).parse_cls()
        elif tokens[0].type == 'CHECK':
            parser = Parser(tokens).parse_check()
        else:
            raise SyntaxError("Syntax Error: command not found.")
        interpreter.run(parser)
    except (SyntaxError, NameError, ZeroDivisionError, TypeError) as err:
        print(f"ClickScript Error: {err}")
        print(f"ClickScript Error: User typed '{user_code}'")
