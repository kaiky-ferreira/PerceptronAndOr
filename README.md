# Perceptron AND/OR

Este repositório contém a atividade proposta pelo professor Fabrício Valadares para a implementação e experimentação de um perceptron capaz de aprender as portas lógicas AND e OR.

## Sobre o Projeto

O objetivo principal é implementar, testar e analisar o comportamento de um perceptron simples ao aprender as funções lógicas AND e OR. Além disso, são propostas algumas variações e experimentos para aprofundar o entendimento do modelo e de seus hiperparâmetros.

### 1. Output padrão (porta OR, taxa de aprendizado 0.05, 500 épocas)

```
0 0 -> 0
0 1 -> 1
1 0 -> 1
1 1 -> 1
OUTPUT  1
Tempo de execução: 0.0209 segundos
```
**Interpretação:**  
O perceptron aprendeu corretamente a porta OR, classificando corretamente todas as entradas.

---

### 2. Modificando a taxa de aprendizado (learning_rate)

#### a) `learning_rate = 0.0001`
```
OUTPUT  0
Tempo de execução: 0.0216 segundos
```
**Interpretação:**  
Com uma taxa de aprendizado muito baixa, o perceptron pode não ajustar os pesos o suficiente durante o número de épocas definido, resultando em erro na predição final.

#### b) `learning_rate = 10000`
```
OUTPUT  1
Tempo de execução: 0.0234 segundos
```
**Interpretação:**  
Com uma taxa muito alta, o treinamento sofreu problemas numéricos (overflow na função exponencial do sigmoid). Apesar disso, para este conjunto pequeno, ainda acertou a saída, mas em cenários reais isso pode causar instabilidade.

---

### 3. Modificando o número de épocas (epochs)

#### a) `epochs = 1000`
```
OUTPUT  1
Tempo de execução: 0.0230 segundos
```
**Interpretação:**  
Mais épocas mantêm o resultado correto, garantindo mais oportunidades de ajuste dos pesos.

#### b) `epochs = 5`
```
OUTPUT  0
Tempo de execução: 0.0157 segundos
```
**Interpretação:**  
Poucas épocas podem ser insuficientes para o perceptron aprender corretamente, gerando erro na predição final.

---

### 4. Modificando para a porta AND

```
0 0 -> 0
0 1 -> 0
1 0 -> 0
1 1 -> 1
OUTPUT  1
Tempo de execução: 0.0222 segundos
```
**Interpretação:**  
O perceptron também aprendeu a porta AND, apresentando a saída correta para todas as combinações.

---

### 5. Extraindo a função de ativação

```
OUTPUT  1
Tempo de execução: 0.0195 segundos
```
**Interpretação:**  
Separar a função de ativação em um método próprio não altera o comportamento do perceptron, mas melhora a organização e manutenção do código.

---

### 6. Mudando para a função step (degrau)

```
OUTPUT  1
Tempo de execução: 0.0161 segundos
```
**Interpretação:**  
A utilização da função degrau para a ativação manteve a qualidade das decisões para portas lógicas lineares, como AND e OR, pois elas são separáveis linearmente.

---
## Conclusão

A atividade demonstrou que:

- Taxas de aprendizado muito baixas ou muito altas prejudicam o treinamento.
- Poucas épocas podem impedir o perceptron de aprender corretamente.
- O perceptron aprende portas lógicas AND e OR, pois são problemas linearmente separáveis.
- Trocar a função de ativação para degrau não impactou a qualidade das decisões para esses casos.
- O modelo pode ser facilmente adaptado para trabalhar com mais entradas.
