## Capítulo 2: Variáveis, expressões e instruções

Saber manipular variáveis é algo muito importante e usado na construção de programas de computador. Uma variável é um nome que armazena um determinado valor.

**Nomes de variáveis:** É recomendado usar nomes descritivos, pois explicam para que aquele valor será usado. Em Python, a convenção é usar letras minúsculas e underline (`_`) para separar palavras em nomes compostos (padrão *snake_case*). Também é possível o uso de números.

**Restrições:**
- Não pode começar com número.
- Não pode ser uma palavra reservada da linguagem.
- Não pode ter outros símbolos além do `_`.

> **OBS:** Se usar um nome considerado ilegal ao nomear uma variável, recebo um `SyntaxError`.

### Palavras reservadas (palavras-chave)
São palavras que o interpretador usa para identificar a estrutura do código, por exemplo `if`. Não é preciso decorá-las, pois ao usar um ambiente de desenvolvimento (IDE), elas recebem uma cor diferente.

### Instrução e Expressão
* **Instrução:** É uma ação que o interpretador executa. Exemplo: `print("Olá, Mundo")` diz ao interpretador para exibir a string na tela. Instruções não possuem valores.
* **Instrução de atribuição:** Acontece quando declaramos uma variável e atribuímos um valor a ela (`nome = "Leo"`).
* **Expressão:** Envolve números, variáveis e operadores combinados (`5`, `2 + 3`, `x + 3`). O interpretador calcula a expressão para encontrar um valor. No modo script, uma expressão isolada não produz saída visível; é preciso usar `print()` para exibir o resultado.

### Modo Script
O script é um arquivo `.py` que armazena o código escrito para que o interpretador execute as instruções em sequência. É usado quando os códigos começam a ficar mais complexos e longos.

### Ordem de operações
Seguem o padrão **PEMDAS**:
1. **P**arênteses (executados primeiro e usados para organizar expressões).
2. **E**xponenciação (`**`).
3. **M**ultiplicação (`*`) e **D**ivisão (`/`).
4. **A**dição (`+`) e **S**ubtração (`-`).

*(Operadores de mesma prioridade são avaliados da esquerda para a direita).*

### Operações com Strings
* **Concatenação (`+`):** Junta strings em ordem. Exemplo: `"Tuba" + "rão"` resulta em `"Tubarão"`.
* **Repetição (`*`):** Repete a string. Exemplo: `"oi" * 3` resulta em `"oioioi"`.

### Comentários
Ajudam a explicar partes do código ou documentar algo que não parece óbvio. Em Python, são sinalizados por `#` e tudo o que estiver na linha após esse símbolo é ignorado pelo interpretador.

### Depuração (Tipos de erros)
* **Erros de sintaxe:** Ocorrem na estrutura escrita do código (como digitar uma instrução errada ou usar uma palavra-chave como variável).
* **Erros de tempo de execução (Exceções):** Ocorrem apenas enquanto o programa está rodando e interrompem a execução imediatamente. Podem ser tratados no próprio código.
* **Erro semântico:** O programa executa sem travar, mas a saída não é a esperada por falha na lógica. Exige investigar o resultado para descobrir onde o raciocínio falhou.
