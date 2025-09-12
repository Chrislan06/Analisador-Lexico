# Analisador Léxico para Linguagem C-like

Este projeto implementa um analisador léxico (lexical analyzer) manual para uma linguagem similar ao C, desenvolvido como parte de um curso de compiladores.

## Descrição

O analisador léxico é responsável por quebrar o código fonte em tokens (unidades léxicas) e construir uma tabela de símbolos. Este projeto implementa um analisador completo que reconhece:

- **Identificadores**: variáveis e nomes de funções
- **Palavras reservadas**: `int`, `float`, `char`, `if`, `while`, `return`, etc.
- **Literais**: números inteiros, decimais, caracteres e strings
- **Operadores**: aritméticos, relacionais, lógicos e de atribuição
- **Delimitadores**: parênteses, chaves, ponto e vírgula, etc.
- **Comentários**: de linha (`//`) e de bloco (`/* */`)


## Funcionalidades

### Análise Léxica
- **Tokenização**: Converte código fonte em sequência de tokens
- **Rastreamento de posição**: Mantém linha e coluna de cada token
- **Tratamento de erros**: Identifica sequências inválidas

### Tabela de Símbolos
- **Armazenamento de identificadores**: Mapeia nomes para IDs únicos
- **Contagem de ocorrências**: Rastreia quantas vezes cada símbolo aparece

### Saída Formatada
- **Lista de tokens**: Mostra tipo, lexema, posição e atributos
- **Tabela de símbolos**: Exibe identificadores e suas ocorrências


## 📝 Exemplos de Código Suportado

### Exemplo 1: Programa Hello World
```c
#include <stdio.h>
int main(void) {
    printf("Hello, world!\n");
    return 0;
}
```

### Exemplo 2: Operações Aritméticas
```c
int main(void) {
    int x = 42;
    float y = 3.14;
    char c = 'a';
    x = x + 10;
    y = y * 2;
    c = '\n';
    return x;
}
```

### Exemplo 3: Estruturas de Controle
```c
int main(void) {
    int i = 0;
    while (i < 5) {
        if (i % 2 == 0) {
            printf("even\n");
        } else {
            printf("odd\n");
        }
        i++;
    }
    return 0;
}
```

## 🎯 Tipos de Token Reconhecidos

### Categorias Principais
- `ID`: Identificadores (variáveis, funções)
- `KEYWORD`: Palavras reservadas
- `INT`: Números inteiros
- `FLOAT`: Números decimais
- `CHAR`: Caracteres literais
- `STRING`: Strings literais
- `EOF`: Fim de arquivo
- `ERRO`: Sequências inválidas

### Operadores
- **Aritméticos**: `+`, `-`, `*`, `/`, `%`
- **Relacionais**: `==`, `!=`, `<`, `>`, `<=`, `>=`
- **Lógicos**: `&&`, `||`, `!`
- **Atribuição**: `=`, `+=`, `-=`, `*=`, `/=`, `%=`
- **Incremento/Decremento**: `++`, `--`

### Delimitadores
- **Parênteses**: `(`, `)`
- **Chaves**: `{`, `}`
- **Colchetes**: `[`, `]`
- **Ponto e vírgula**: `;`
- **Vírgula**: `,`
- **Ponto**: `.`

## 🛠️ Implementação Técnica

### Classes Principais
- **`TokenType`**: Enumeração dos tipos de token
- **`Token`**: Estrutura de dados para tokens
- **`LexicalAnalyzer`**: Classe principal do analisador

## 📊 Saída do Programa

O programa gera duas tabelas principais:

### Lista de Tokens
```
LINHA  COLUNA TIPO            LEXEMA              ATRIBUTO           
--------------------------------------------------------------------------------
1      1      KEYWORD         int                               
1      5      ID              main                id1                
1      9      LPAREN          (                                
1      10     KEYWORD         void                               
1      14     RPAREN          )                                 
...
```

### Tabela de Símbolos
```
ID     NOME                 OCORRÊNCIAS  
--------------------------------------------------
id1    main                 1            
id2    x                    3            
id3    y                    2            
...
```

