## Capítulo 2 - Variáveis, expressões e instruções
Saber manipular variáveis é algo muito importante e usado na construção de programas de computador.  
Uma variável é um nome que aponta para um determinado valor.  

**Nomes de variáveis:** É recomendado usar nomes descritivos em suas variáveis, pois explicam para que aquele valor será usado.  
Em Python, a convenção é usar letras minúsculas e underline para separar palavras em nomes compostos (snake_case). Também é possível o uso de números ao nomear uma variável.

**Restrições:**
- Não pode começar com número
- Não pode ser palavras reservadas da linguagem
- Não pode ter outros símbolos além do `_`

>**OBS**: se eu usar um nome considerado ilegal ao nomear uma variável, eu recebo erro de sintaxe.  

**Palavras reservadas (palavras-chave):** São palavras que o interpretador usa para identificar a estrutura do código, por exemplo `if`. Não é preciso decorá-las, pois ao usar um ambiente de desenvolvimento (IDE), elas recebem uma cor diferente.

### Instrução
É uma ação que o interpretador executa. Como por exemplo, a instrução `print("Olá, Mundo")` diz ao interpretador para exibir a string `"Olá, Mundo"` na tela.

### Instrução de atribuição
Acontece quando declaramos uma variável e atribuimos um valor a ela. Exemplo:
```python
nome = "Leo"
idade = 13
```

Instruções não possuem valores, ao contrário das expressões.

### Expressão
Envolvem números, variáveis e operadores combinados. Um valor é uma expressão, e uma variável também. Exemplo:
```python
5
2 + 3
X + 3
```

O interpretador vai calcular as expressões e encontrar o valor correspondente a ela. No modo script, a expressão por si só não produz um resultado visível, é necessário aliá-la à instrução `print()` para visualizar o resultado encontrado.

### Modo Script
O script é um arquivo `.py` que armazena o código escrito. É uma forma de usar o interpretador, que vai executar as instruções armazenadas nesse arquivo. É usado quando os códigos começam a ficar mais complexos e mais longos. Cada instrução é executada em sequência.

### Ordem de operações
Como nas operações matemáticas, seguem o padrão PEMDAS.
**Para visualizar melhor:**
1. **P**arênteses (executados primeiro e usados para organizar expressões).
2. **E**xponenciação (`**`).
3. **M**ultiplicação (`*`) e **D**ivisão (`/`).
4. **A**dição (`+`) e **S**ubtração (`-`).  
>OBS: Quando aparecem operações com mesma ordem de precedência, o interpretador vai executar da esquerda para a direita

### Operações com Strings
O operador `+` é usado para concatenar strings. Exemplo:
```python
"Tuba" + "rão"  # Tubarão
```

O operador `*` também é usado, mas para repetição de Strings. Exemplo:
```python
"oi" * 3  # "oioioi"
```

A ordem dos elementos na concatenação de Strings importa.

### Comentários
Os comentários em linguagem de programação ajudam a explicar o que alguma parte do código está fazendo ou documentar algo que não parece óbvio. É um mecanismo importante quando outras pessoas além de você vão ler aquele código. Em Python, são sinalizados por um `#` e tudo o que estiver na linha após esse símbolo é ignorado pelo interpretador.

### Depuração
Há 3 tipos de erros em programação.
- **Erros de sintaxe:** erros que ocorrem na estrutura do código, na forma escrita. Como o uso de uma instrução escrita errada ou de uma palavra-chave usada como variável.
- **Erros de tempo de execução:** Também chamados de Exceção, são erros que ocorrem apenas durante a execução do código e que impedem a execução do programa assim que ocorrem. Essas exceções podem ser tratadas no próprio código.
- **Erro semântico:** O programa executa normalmente, mas a saída não é a esperada. O erro está na lógica do programa. Normalmente são um pouco mais complicados por exigir que o cientista da computação faça uma espécie de engenharia reversa para descobrir, a partir do resultado, o que deu errado.

---
- **Teste do Modo Script:** O código sem `print()` é executado sem erros, mas não exibe nada na tela. Veja a solução completa em [`teste_modo_script.py`](./teste_modo_script.py).
