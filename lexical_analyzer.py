#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analisador Léxico Manual para Linguagem C-like
"""

from dataclasses import dataclass
from enum import Enum, auto
from typing import List, Dict, Optional


# =========================
# TIPOS DE TOKEN (granular)
# =========================
class TokenType(Enum):
    # Categorias gerais
    ID = auto()           # identificadores (variáveis, funções) -> id1, id2, etc.
    KEYWORD = auto()      # palavras reservadas (int, if, while, etc.)
    INT = auto()          # números inteiros
    FLOAT = auto()        # números decimais
    CHAR = auto()         # caracteres literais
    STRING = auto()       # strings literais
    EOF = auto()          # fim de arquivo
    ERRO = auto()         # Erro
    
    # Operadores de 2 e 3 caracteres
    EQ = auto()           # ==
    NE = auto()           # !=
    LE = auto()           # <=
    GE = auto()           # >=
    AND = auto()          # &&
    OR = auto()           # ||
    INC = auto()          # ++
    DEC = auto()          # --
    PLUS_ASSIGN = auto()  # +=
    MINUS_ASSIGN = auto() # -=
    MULT_ASSIGN = auto()  # *=
    DIV_ASSIGN = auto()   # /=
    MOD_ASSIGN = auto()   # %=
    ARROW = auto()        # ->
    ELLIPSIS = auto()     # ...
    
    # Operadores de 1 caractere
    ASSIGN = auto()       # =
    PLUS = auto()         # +
    MINUS = auto()        # -
    STAR = auto()         # *
    SLASH = auto()        # /
    MOD = auto()          # %
    LT = auto()           # <
    GT = auto()           # >
    NOT = auto()          # !
    
    # Delimitadores
    SEMI = auto()         # ;
    COMMA = auto()        # ,
    DOT = auto()          # .
    LPAREN = auto()       # (
    RPAREN = auto()       # )
    LBRACE = auto()       # {
    RBRACE = auto()       # }
    LBRACKET = auto()     # [
    RBRACKET = auto()     # ]
    
    # Diretivas de pré-processador
    PP_DIRECTIVE = auto() # #include, #define, etc.


# Estrutura de um token
@dataclass
class Token:
    tipo: TokenType       # tipo (enum acima)
    lexema: str           # representação textual do token
    atributo: Optional[str] = None  # atributo adicional (referência interna para IDs, valor para literais)
    linha: int = 0        # número da linha
    coluna: int = 0       # número da coluna


# =========================
# CONFIGURAÇÃO DA LINGUAGEM
# =========================
KEYWORDS = {
    'int', 'float', 'char', 'double', 'void',
    'if', 'else', 'while', 'for', 'do', 'switch', 'case', 'default', 
    'break', 'continue', 'return', 'struct', 'union', 'enum', 'typedef',
    'static', 'extern', 'const', 'volatile', 'sizeof'
}

# Operadores compostos (2 e 3 chars)
OPERATORS_2 = {
    "==": TokenType.EQ,
    "!=": TokenType.NE,
    "<=": TokenType.LE,
    ">=": TokenType.GE,
    "&&": TokenType.AND,
    "||": TokenType.OR,
    "++": TokenType.INC,
    "--": TokenType.DEC,
    "+=": TokenType.PLUS_ASSIGN,
    "-=": TokenType.MINUS_ASSIGN,
    "*=": TokenType.MULT_ASSIGN,
    "/=": TokenType.DIV_ASSIGN,
    "%=": TokenType.MOD_ASSIGN,
    "->": TokenType.ARROW,
    "...": TokenType.ELLIPSIS,
}

# Operadores simples (1 char)
OPERATORS_1 = {
    "=": TokenType.ASSIGN,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.STAR,
    "/": TokenType.SLASH,
    "%": TokenType.MOD,
    "<": TokenType.LT,
    ">": TokenType.GT,
    "!": TokenType.NOT,
}

# Delimitadores (pontuação)
DELIMS = {
    ";": TokenType.SEMI,
    ",": TokenType.COMMA,
    ".": TokenType.DOT,
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "{": TokenType.LBRACE,
    "}": TokenType.RBRACE,
    "[": TokenType.LBRACKET,
    "]": TokenType.RBRACKET,
}


# =========================
# ANALISADOR LÉXICO
# =========================
class LexicalAnalyzer:
    def __init__(self, codigo: str = ""):
        self.codigo = codigo
        self.i = 0                     # índice atual no código
        self.linha = 1                 # linha atual
        self.coluna = 1                # coluna atual
        self.tokens: List[Token] = []  # lista de tokens encontrados
        self.symbols: Dict[str, int] = {}  # tabela de símbolos {nome: índice}
        self.symbol_counts: Dict[str, int] = {}  # contagem de ocorrências {nome: quantidade}
        self._next_sym_id = 1          # próximo id para identificadores (id1, id2...)

    def analyze(self, codigo: str) -> tuple[List[Token], Dict[str, int]]:
        """
        Analisa o código-fonte e retorna lista de tokens e tabela de símbolos
        
        Args:
            codigo: Código-fonte a ser analisado
            
        Returns:
            Tupla contendo (lista_de_tokens, tabela_de_simbolos_com_contagem)
        """
        self.codigo = codigo
        self.i = 0
        self.linha = 1
        self.coluna = 1
        self.tokens = []
        self.symbols.clear()
        self.symbol_counts.clear()
        self._next_sym_id = 1
        
        self.scan_all()
        return self.tokens, self.symbol_counts

    # Olhar caractere atual sem consumir
    def _peek(self) -> str:
        return self.codigo[self.i] if self.i < len(self.codigo) else ""

    # Olhar dois caracteres (para operadores de 2 chars)
    def _peek2(self) -> str:
        if self.i + 1 < len(self.codigo):
            return self.codigo[self.i] + self.codigo[self.i + 1]
        return ""

    # Olhar três caracteres (para ellipsis)
    def _peek3(self) -> str:
        if self.i + 2 < len(self.codigo):
            return self.codigo[self.i] + self.codigo[self.i + 1] + self.codigo[self.i + 2]
        return ""

    # Avança e retorna caractere atual
    def _advance(self) -> str:
        ch = self._peek()
        self.i += 1
        if ch == '\n':
            self.linha += 1
            self.coluna = 1
        else:
            self.coluna += 1
        return ch

    # Regra: identificador começa com letra ou underscore
    @staticmethod
    def _is_ident_start(ch: str) -> bool:
        return ch.isalpha() or ch == "_"

    # Regra: dentro do identificador pode ter letras, dígitos ou underscore
    @staticmethod
    def _is_ident_part(ch: str) -> bool:
        return ch.isalnum() or ch == "_"

    # Emite um identificador (gera idN e atualiza tabela de símbolos)
    def _emit_id(self, name: str, linha: int, coluna: int):
        if name not in self.symbols:
            self.symbols[name] = self._next_sym_id
            self.symbol_counts[name] = 0
            self._next_sym_id += 1
        
        # Incrementa contagem de ocorrências
        self.symbol_counts[name] += 1
        
        sym_id = self.symbols[name]
        self.tokens.append(Token(TokenType.ID, name, f"id{sym_id}", linha, coluna))

    # Emite um token com posição
    def _emit_token(self, tipo: TokenType, lexema: str, atributo: Optional[str] = None):
        self.tokens.append(Token(tipo, lexema, atributo, self.linha, self.coluna))

    # Pula espaços em branco
    def _skip_whitespace(self):
        while self.i < len(self.codigo) and self.codigo[self.i].isspace():
            self._advance()

    # Trata comentários
    def _handle_comments(self) -> bool:
        if self._peek() == '/' and self.i + 1 < len(self.codigo):
            next_ch = self.codigo[self.i + 1]
            
            # Comentário de linha //
            if next_ch == '/':
                self._advance()  # consome primeiro /
                self._advance()  # consome segundo /
                # Pula até o fim da linha
                while self.i < len(self.codigo) and self.codigo[self.i] != '\n':
                    self._advance()
                return True
            
            # Comentário de bloco /*
            elif next_ch == '*':
                self._advance()  # consome /
                self._advance()  # consome *
                # Procura pelo fechamento */
                while self.i + 1 < len(self.codigo):
                    if self.codigo[self.i] == '*' and self.codigo[self.i + 1] == '/':
                        self._advance()  # consome *
                        self._advance()  # consome /
                        return True
                    self._advance()
                # Comentário não fechado - erro
                self.tokens.append(Token(TokenType.ERRO, "/*", "Comentário não fechado", self.linha, self.coluna))
                return True
        
        return False

    # Trata diretivas de pré-processador
    def _handle_preprocessor(self) -> bool:
        if self._peek() == '#':
            start_pos = self.i
            start_linha = self.linha
            start_coluna = self.coluna
            
            # Lê até o fim da linha
            while self.i < len(self.codigo) and self.codigo[self.i] != '\n':
                self._advance()
            
            lexeme = self.codigo[start_pos:self.i]
            # Usa a posição inicial para linha e coluna corretas
            self.tokens.append(Token(TokenType.PP_DIRECTIVE, lexeme, None, start_linha, start_coluna))
            return True
        
        return False

    # Trata strings literais
    def _handle_string(self) -> bool:
        if self._peek() == '"':
            start_pos = self.i
            start_linha = self.linha
            start_coluna = self.coluna
            
            self._advance()  # consome aspas inicial
            
            # Lê até encontrar aspas de fechamento
            while self.i < len(self.codigo):
                char = self.codigo[self.i]
                
                if char == '"':
                    self._advance()  # consome aspas final
                    lexeme = self.codigo[start_pos:self.i]
                    self.tokens.append(Token(TokenType.STRING, lexeme, None, start_linha, start_coluna))
                    return True
                
                elif char == '\\' and self.i + 1 < len(self.codigo):
                    # Escape sequence - pula o caractere seguinte
                    self._advance()  # consome a barra
                    if self.i < len(self.codigo):
                        self._advance()  # consome o caractere escapado
                elif char == '\n':
                    lexeme = self.codigo[start_pos:self.i]
                    self.tokens.append(Token(TokenType.ERRO, lexeme, "String não terminada", start_linha, start_coluna))
                    return True
                else:
                    self._advance()
            
            # String não terminada - erro (fim do arquivo)
            lexeme = self.codigo[start_pos:self.i]
            self.tokens.append(Token(TokenType.ERRO, lexeme, "String não terminada", start_linha, start_coluna))
            return True
        
        return False

    # Trata caracteres literais
    def _handle_char(self) -> bool:
        if self._peek() == "'":
            start_pos = self.i
            start_linha = self.linha
            start_coluna = self.coluna
            
            self._advance()  # consome aspas inicial
            
            if self.i >= len(self.codigo):
                lexeme = self.codigo[start_pos:self.i]
                self.tokens.append(Token(TokenType.ERRO, lexeme, "Caractere não terminado", start_linha, start_coluna))
                return True
            
            char = self.codigo[self.i]
            
            # Verifica se é uma sequência de escape
            if char == '\\' and self.i + 1 < len(self.codigo):
                # Escape sequence - consome a barra e o caractere escapado
                self._advance()  # consome a barra
                if self.i < len(self.codigo):
                    self._advance()  # consome o caractere escapado
            else:
                # Caractere normal - consome apenas um caractere
                self._advance()
            
            # Verifica se há aspas de fechamento
            if self.i < len(self.codigo) and self.codigo[self.i] == "'":
                self._advance()  # consome aspas final
                lexeme = self.codigo[start_pos:self.i]
                self.tokens.append(Token(TokenType.CHAR, lexeme, None, start_linha, start_coluna))
                return True
            
            # Verifica se há mais caracteres antes da aspa de fechamento (erro)
            if self.i < len(self.codigo) and self.codigo[self.i] != "'":
                # Há mais caracteres - isso é um erro
                # Consome todos os caracteres até encontrar a aspa de fechamento ou fim do arquivo
                while self.i < len(self.codigo) and self.codigo[self.i] != "'":
                    self._advance()
                
                # Se encontrou a aspa de fechamento, consome ela também
                if self.i < len(self.codigo) and self.codigo[self.i] == "'":
                    self._advance()
                
                lexeme = self.codigo[start_pos:self.i]
                self.tokens.append(Token(TokenType.ERRO, lexeme, "Caractere inválido", start_linha, start_coluna))
                return True
            
            # Caractere não terminado - erro
            lexeme = self.codigo[start_pos:self.i]
            self.tokens.append(Token(TokenType.ERRO, lexeme, "Caractere não terminado", start_linha, start_coluna))
            return True
        
        return False

    # Trata números (inteiros e floats)
    def _handle_number(self) -> bool:
        if self._peek().isdigit():
            start_linha = self.linha
            start_coluna = self.coluna
            lexeme = self._advance()
            
            # Lê dígitos
            while self._peek().isdigit():
                lexeme += self._advance()
            
            # Não permite digitos com vírgula
            if self._peek() == ',':
                lexeme += self._advance()
                while self._peek().isdigit():
                    lexeme += self._advance()
                self.tokens.append(Token(TokenType.ERRO, lexeme, "Número seguido de vírgula", start_linha, start_coluna))
                return True
            
            # Verifica se é float
            if self._peek() == '.':
                lexeme += self._advance()
                
                # Lê dígitos após o ponto
                while self._peek().isdigit():
                    lexeme += self._advance()
                
                self.tokens.append(Token(TokenType.FLOAT, lexeme, lexeme, start_linha, start_coluna))
                return True
            
            # Se após número vier letra/_ → erro único (ex: "8a")
            if self._is_ident_part(self._peek()):
                while self._is_ident_part(self._peek()):
                    lexeme += self._advance()
                self.tokens.append(Token(TokenType.ERRO, lexeme, "Número seguido de letras", start_linha, start_coluna))
                return True
            else:
                self.tokens.append(Token(TokenType.INT, lexeme, lexeme, start_linha, start_coluna))
                return True
        
        return False

    # Função principal: percorre todo o código e gera lista de tokens
    def scan_all(self) -> List[Token]:
        while self.i < len(self.codigo):
            ch = self._peek()

            # Ignora espaços em branco
            if ch.isspace():
                self._skip_whitespace()
                continue

            # Comentários
            if self._handle_comments():
                continue

            # Diretivas de pré-processador
            if self._handle_preprocessor():
                continue

            # Strings
            if self._handle_string():
                continue

            # Caracteres
            if self._handle_char():
                continue

            # Números
            if self._handle_number():
                continue

            # Identificadores e palavras-chave
            if self._is_ident_start(ch):
                start_linha = self.linha
                start_coluna = self.coluna
                lex = self._advance()
                while self._is_ident_part(self._peek()):
                    lex += self._advance()
                if lex in KEYWORDS:
                    self.tokens.append(Token(TokenType.KEYWORD, lex, None, start_linha, start_coluna))
                else:
                    self._emit_id(lex, start_linha, start_coluna)
                continue

            # Operadores (checa primeiro os de 3 chars)
            three = self._peek3()
            if three == "...":
                start_linha = self.linha
                start_coluna = self.coluna
                self.tokens.append(Token(TokenType.ELLIPSIS, three, None, start_linha, start_coluna))
                self.i += 3
                self.coluna += 3
                continue

            # Operadores de 2 chars
            two = self._peek2()
            if two in OPERATORS_2:
                start_linha = self.linha
                start_coluna = self.coluna
                self.tokens.append(Token(OPERATORS_2[two], two, None, start_linha, start_coluna))
                self.i += 2
                self.coluna += 2
                continue

            # Operadores de 1 char
            if ch in OPERATORS_1:
                start_linha = self.linha
                start_coluna = self.coluna
                self.tokens.append(Token(OPERATORS_1[ch], self._advance(), None, start_linha, start_coluna))
                continue

            # Delimitadores
            if ch in DELIMS:
                start_linha = self.linha
                start_coluna = self.coluna
                self.tokens.append(Token(DELIMS[ch], self._advance(), None, start_linha, start_coluna))
                continue

            # Qualquer outro caractere é erro
            start_linha = self.linha
            start_coluna = self.coluna
            self.tokens.append(Token(TokenType.ERRO, self._advance(), f"Caractere não reconhecido", start_linha, start_coluna))

        # Fim de arquivo
        self.tokens.append(Token(TokenType.EOF, "", None, self.linha, self.coluna))
        return self.tokens

    # Impressão em formato de tabela da lista de tokens
    def print_tokens(self):
        print("\nLISTA DE TOKENS")
        print("-" * 80)
        print(f"{'LINHA':<6} {'COLUNA':<7} {'TIPO':<15} {'LEXEMA':<20} {'ATRIBUTO':<20}")
        print("-" * 80)
        
        for t in self.tokens:
            linha = str(t.linha) if t.linha > 0 else ""
            coluna = str(t.coluna) if t.coluna > 0 else ""
            tipo = t.tipo.name
            lexema = t.lexema[:18] + ".." if len(t.lexema) > 20 else t.lexema
            atributo = str(t.atributo) if t.atributo else ""
            
            print(f"{linha:<6} {coluna:<7} {tipo:<15} {lexema:<20} {atributo:<20}")
        
        print("-" * 80)

    # Impressão da tabela de símbolos em formato de tabela
    def print_symbol_table(self,):
        print("\nTABELA DE SÍMBOLOS")
        print("-" * 50)
        print(f"{'ID':<6} {'NOME':<20} {'OCORRÊNCIAS':<12}")
        print("-" * 50)
        
        items = list(self.symbols.items())
        
        for name, idx in items:
            count = self.symbol_counts[name]
            print(f"id{idx:<3} {name:<20} {count:<12}")
        
        print("-" * 50)