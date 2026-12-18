# © 2026 Josiah Betz Dixon. All Rights Reserved. 

# Lexer
from dataclasses import dataclass

@dataclass
class Token:
    type: str
    value: any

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
                tokens.append(Token('EQUALS', '='))
                self.pos += 1
            elif char == ';':
                tokens.append(Token('SEMI', ';'))
                self.pos += 1
            elif char.isdigit():
                num = ''
                while self.pos < len(self.text) and self.text[self.pos].isdigit():
                    num += self.text[self.pos]
                    self.pos += 1
                tokens.append(Token('NUMBER', int(num)))
            elif char.isalpha():
                word = ''
                while self.pos < len(self.text) and self.text[self.pos].isalnum():
                    word += self.text[self.pos]
                    self.pos += 1
                if word == 'let':
                    tokens.append(Token('LET', 'let'))
                elif word == 'write':
                    tokens.append(Token("WRITE", "write"))
                else:
                    tokens.append(Token('ID', word))
            else:
                raise SyntaxError(f"Unknown character: {char}")
        return tokens

# Parser

@dataclass
class LetNode:
    var_name: str
    value: any
@dataclass
class WriteNode:
    var_name: str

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
    def parse_let(self):
        self.eat('LET')
        var_name = self.eat('ID').value
        self.eat('EQUALS')
        value = self.eat('NUMBER').value
        self.eat('SEMI')
        return LetNode(var_name, value)
    def parse_write(self):
        self.eat('WRITE')
        var_name = self.eat('ID').value
        self.eat('SEMI')
        return WriteNode(var_name)
        
# Interperter

class Interpreter:
    def __init__(self):
        self.variables = {}
    def run(self, node):
        if isinstance(node, LetNode):
            self.variables[node.var_name] = node.value
        elif isinstance (node, WriteNode):
            if node.var_name not in self.variables:
                raise NameError(f"Variable {node.var_name} does not exist.")
            print(self.variables[node.var_name])
# Terminal

print("ClickScript Version 1 (type 'exit' to quit)")
interpreter = Interpreter()
line = 1
while True:
    user_code = input(f"Line {line}: ")
    if user_code == "exit":
        break
    if user_code.strip() == "":
        continue
    try:
        if user_code.strip().startswith('let'):
            tokens = Lexer(user_code).tokenize()
            parser = Parser(tokens).parse_let()
            interpreter.run(parser)
        elif user_code.strip().startswith('write'):
            tokens = Lexer(user_code).tokenize()
            parser = Parser(tokens).parse_write()
            interpreter.run(parser)
        else:
            raise SyntaxError("Syntax Error: command not found")
    except (SyntaxError, NameError) as err:
        print(f"ClickScript Error: {err}")
        print(f"ClickScript Error: User typed '{user_code}'")
    line += 1
