## Capítulo 1 - A Jornada do Programa
Neste capítulo, aprendi sobre como um cientista da computação deve pensar e suas habilidades cruciais, além de conceitos iniciais relacionados à programação em Python. O livro tem como objetivo ensinar a pensar como um cientista da computação.  


**Algumas descobertas**
* Resolução de Problemas: Habilidade principal em que se aprende a arte de formular problemas, elaborar soluções criativas e conseguir expressar essa solução de forma clara.
* Programar é uma habilidade útil, mas serve, sobretudo, para exercitar a capacidade de Resolução de Problemas.
* Python é uma linguagem interpretada: um interpretador vai "traduzir" o código escrito na linguagem de alto nível para uma linguagem de baixo nível que o computador entende (0 e 1).
* Linguagens naturais servem para classificar os idiomas falados. Caractéristicas: redundância, dependente do contexto, cheia de metáforas.
* Linguagens formais são usadas para aplicações específicas. Linguagem de programação é usada para denotar tarefas computacionais. São claras, sem redundância e independem da interpretação de fatores externos.

### O que é um programa?
**Programa:** conjunto de instruções que descrevem o passo a passo que o computador deve seguir para realizar um objetivo ou tarefa.  
**Instrução:** é um comando unitário que o computador executa.

Qualquer programa de computador, por mais complicado que seja pode ser "quebrado" em pequenas partes e simplificado de tal forma que encontramos as seguintes instruções:  
**entrada** --> instruções que recebem dados, seja do teclado, de arquivos, ou de outros dispositivos  
**saída** --> instruções que podem exibir algo na tela para o usuário, que devolvem um texto, um arquivo ou envio de uma mensagem pela rede  
**processamento (matemática)** --> operações que ocorrem com os dados de entrada, transformando-os em dados diferentes  
**condicional** --> blocos de código que só são executados quando determinada condição é satisfeita  
**repetição** --> instruções que se repetem continuamente em um laço enquanto a condição de parada não é satisfeita (automatiza tarefas repetitivas)  

### O primeiro programa
```python
print("Hello, World")
```
instrução que imprime a mensagem **Hello, World** na tela  
print() é uma função. Reconhecemos uma função por causa dos parênteses (mais aprofundado no capítulo 3)

### Operadores Aritméticos
* soma (+) ==> 2+2 = 4
* subtração (-) ==> 2-5 = -3
* multiplicação (*) ==> 2\*5 = 10
* potenciação (**) ==> 5\**2 = 25
* divisão (/) ==> 10/2 = 5.0

### Valores e tipos
Valor é um dos principais recursos que o programa precisa para trabalhar. 42 e "olá" são valores.  
O valor pode ser classificado como sendo pertencente a um desses 4 tipos primitivos:
* str --> String. São uma sequência de letras. Podem ser escritas com aspas simples ou duplas.
* int --> usado para designar números inteiros
* float --> se classifica os números fracionários, também chamados decimais
* bool --> valores booleanos de True ou False.

### Debugging
Arte de encontrar e solucionar erros (bugs) encontrados nos algoritmos de programação. Habilidade bastante útil no mercado atualmente.

---

### Exercícios do Capítulo 1
**Exercício 1.1**  
É uma boa ideia ler este livro em frente a um computador para testar os exemplos durante a leitura.  
Sempre que estiver testando um novo recurso, você deve tentar fazer erros. Por exemplo, no programa “Hello, World!”, o que acontece se omitir uma das aspas? E se omitir ambas? E se você soletrar a instrução print de forma errada?  
Este tipo de experimento ajuda a lembrar o que foi lido; também ajuda quando você estiver programando, porque assim conhecerá o significado das mensagens de erro. É melhor fazer erros agora e de propósito que depois e acidentalmente.  
1. Em uma instrução print, o que acontece se você omitir um dos parênteses ou ambos?  
Quando faço essa ação no terminal, interpretador entende como código incompleto e aguarda o término:
```python
>>> print("oi"
...
```

No entanto, quando estou em um ambiente de desenvolvimento como o VS Code, a resposta é diferente, o interpretador entende que eu esqueci de fechar o parêntese e retorna um erro de sintaxe:
```python
    print("oi"
         ^
SyntaxError: '(' was never closed
```

Quando eu omito os dois parênteses no terminal, o interpretador retorna um erro de sintaxe e sugere a correção usando os parênteses ao chamar a função print(...)
```python
>>> print "oi"
  File "<stdin>", line 1
    print "oi"
    ^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?

```

2. Se estiver tentando imprimir uma string, o que acontece se omitir uma das aspas ou ambas?  
Interpretador espera o par que combine com as aspas duplas e retorna erro de sintaxe. É como se eu não tivesse terminado corretamente o comando:
```python
>>> print("oi)
  File "<stdin>", line 1
    print("oi)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

Quando eu omito ambas as aspas, o interpretador retorna um NameError. Esse erro ocorre quando tentamos usar uma variável que não existe no código. O interpretador leu meu código e acha que `oi` é uma variável por falta de aspas para indicar que é uma string. Então basicamente, eu estou pedindo para que o Python imprima um valor que supostamente está armazenado na variável `oi`, mas ela não foi definida por mim no código.
```python
>>> print(oi)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'oi' is not defined
```

3. Você pode usar um sinal de menos para fazer um número negativo como -2. O que acontece se puser um sinal de mais antes de um número? E se escrever assim: 2++2?  
Não ocorre erro algum ao colocar um sinal de mais antes de um número, pois mais à esquerda simboliza número positivo:
```python
>>> +2
2
```

A soma ocorre normalmente, pois o segundo sinal de mais serve como uma espécie de sinalização do sinal positivo do número 2 à direita:
```python
>>> 2 ++ 2
4
```

Para ficar mais claro, observe como o interpretador se comporta na operação abaixo. Ocorre uma subtração. Assim como na matemática, a soma de um número positivo com um número negativo provoca uma subtração:
```python
>>> 2 +-2
0
```

4. Na notação matemática, zeros à esquerda são aceitáveis, como em 02. O que acontece se você tentar usar isso no Python?  
Erro de sintaxe que ocorre para reduzir redundância. Historicamente se usava 0 à esquerda para números da base octal. Devido a confusão das pessoas que viam o 010 como número 10 e não 8, o Python determinou a ilegalidade do 0 à esquerda se não houver prefixo o:
```python
>>> 02
  File "<stdin>", line 1
    02
    ^
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
```

5. O que acontece se você tiver dois valores sem nenhum operador entre eles?  
Caso eu tente imprimir esses valores, o interpretador não entende o que fazer com esses números. Espera operador ou separador entre os dois valores:
```python
>>> print(2 2)
  File "<stdin>", line 1
    print(2 2)
          ^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

Caso eu digite o número normalmente, sem imprimir, ocorre erro de sintaxe:
```python
>>> 2 2
  File "<stdin>", line 1
    2 2
      ^
SyntaxError: invalid syntax
```

OBS: `<stdin>` indica Standard Input (entrada padrão). O Python normalmente tenta retornar o arquivo em que o erro ocorreu, quando os comandos são testados no terminal, o interpretador usa essa abreviação para indicar que o código veio diretamente do teclado.  

**Exercício 1.2**  
Inicialize o interpretador do Python e use-o como uma calculadora.  
1. Quantos segundos há em 42 minutos e 42 segundos?  
Há 2562 segundos em 42 minutos e 42 segundos.  
```python
>>> 42*60
2520
>>> 2520+42
2562
```
2. Quantas milhas há em 10 quilômetros? Dica: uma milha equivale a 1,61 quilômetro.  
Em 10km há aproximadamente 6.21 milhas
```python
>>> 10/1.61
6.211180124223602
```

3. Se você correr 10 quilômetros em 42 minutos e 42 segundos, qual é o seu passo médio (tempo por milha em minutos e segundos)? Qual é a sua velocidade média em milhas por hora?  
Passo médio `tempo/milhas` resulta em aproximadamente 6 minutos e 53 segundos por milha  
```python
>>> 2562/6.21
412.56038647342996
>>> 412.56038647342996/60
6.876006441223833
>>> 0.876006441223833*60
52.56038647342998
```

Velocidade média `distância/tempo` resulta em aproximadamente 8.73 milhas por hora  
```python
>>> 2562/3600
0.7116666666666667
>>> 6.21/0.7116666666666667
8.725995316159251
```
---
