from lexical_analyzer import LexicalAnalyzer

def main():
    """Função principal para demonstração do analisador"""
    
    # Código de exemplo para teste
    sample_code1 = r'''#include <stdio.h>
int main(void) {
printf("Hello, world!\n");

return 0;
}
'''

    sample_code2 = r'''int main(void) {
int x = 42;
float y = 3.14;
char c = 'a';
x = x + 10;
y = y * 2
c = '\n';
return x;
}
'''

    sample_code3 = r'''int main(void) {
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
'''

    codes = [sample_code1, sample_code2, sample_code3]
    # Cria o analisador
    analyzer = LexicalAnalyzer()
    
    # Exibe os resultados em formato de tabela
    print("=" * 80)
    print("ANÁLISE LÉXICA - RESULTADOS")
    print("=" * 80)    

    for code in codes:

        # Analisa o código
        analyzer.analyze(code)
        # Usa os métodos de impressão em tabela
        analyzer.print_tokens()
        analyzer.print_symbol_table()
    

if __name__ == "__main__":
    main()