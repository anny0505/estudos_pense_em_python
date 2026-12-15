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

### Exercícios 2.1  
- "Vimos que n = 42 é legal. E 42 = n?"  
Não, pois produz um erro de sintaxe. O interpretador avisa que não é possível atribuir um valor dessa forma e sugere o uso de outro símbolo como `==` (igual - comparação) ao invés do `=` (operador de atribuição).
```python
>>> 42 = n
  File "<stdin>", line 1
    42 = n
    ^^
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?  
```  

- "Ou x = y = 1?"  
Não ocorre erro, pois o interpretador entende da seguinte forma: Atribua à variável x o valor armazenado na variável y que é 1. Tanto x quanto y possuem o mesmo valor.
```python
>>> x = y = 1
>>> print(x)
1
>>> print(y)
1
```  

- "Em algumas linguagens, cada instrução termina em um ponto e vírgula ;. O que acontece se você puser um ponto e vírgula no fim de uma instrução no Python?"  
A instrução é executada normalmente, não havendo impacto no código.
```python
>>> print(42);
42
```  

- "E se puser um ponto no fim de uma instrução?"  
Ocorre erro de sintaxe por uso indevido de caractere.
```python
>>> print(12).
  File "<stdin>", line 1
    print(12).
              ^
SyntaxError: invalid syntax
```

- "Em notação matemática é possível multiplicar x e y desta forma: xy. O que acontece se você tentar fazer o mesmo no Python?"  
xy é interpretado como uma variável que não foi definida no escopo do código. Atenção à recomendação no final "Did you mean: 'x'?". Ela só aparece, pois anteriormente eu havia definido uma variável chamada x durante os testes.
```python
>>> xy
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'xy' is not defined. Did you mean: 'x'?
```
 
### Exercícios 2.2  
1. O volume de uma esfera com raio r é 4/3 * π * r³. Qual é o volume de uma esfera com raio 5?  
Aproximadamente 523.60 unidades cúbicas
```python
>>> pi = 3.141592653589793
>>> 4/3*(pi*(5**3))
523.5987755982987
```

2. Suponha que o preço de capa de um livro seja R$ 24,95, mas as livrarias recebem um desconto de 40%. O transporte custa R$ 3,00 para o primeiro exemplar e 75 centavos para cada exemplar adicional. Qual é o custo total de atacado para 60 cópias?  
O custo total é de R$ 945,45.
```python
>>> 24.95*(40/100)
9.98
>>> 24.95-9.98
14.969999999999999
>>> 14.97*60
898.2
>>> (898.20 + 3) + (0.75 * 59)
945.45
```
3. Se eu sair da minha casa às 6:52 e correr 1 quilômetro a um certo passo (8min15s por quilômetro), então 3 quilômetros a um passo mais rápido (7min12s por quilômetro) e 1 quilômetro no mesmo passo usado em primeiro lugar, que horas chego em casa para o café da manhã?  
O trajeto durou 38 minutos e 6 segundos. Você vai chegar em casa às 7:30:06.

```python
>>> 15/60
0.25
>>> 8+0.25
8.25
>>> 8.25*2
16.5
>>> 12/60
0.2
>>> 7+0.2
7.2
>>> 7.2*3
21.6
>>> 16.5+21.6
38.1
>>> 0.1*60
6.0
>>> 6*60
360
>>> 360+52
412
>>> 412+38.1
450.1
>>> 450/60
7.5
>>> 0.5*60
30.0
```
