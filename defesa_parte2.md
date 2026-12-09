# Guia rápido para a defesa — Parte II

## 1. O que o trabalho prova e o que ele não prova

- **Problema de decisão:** dado um grafo e as posições iniciais, queremos saber se A possui estratégia que garante vitória contra toda resposta de B.
- **Resultado de complexidade:** TRON-SOBREVIVÊNCIA é PSPACE-completo.
- **Heurística prática:** Negamax com poda alfa-beta e avaliação por área alcançável.
- **Não afirmamos:** que a heurística sempre vence, que a avaliação é uma probabilidade ou que toda busca limitada encontra a jogada ótima.

## 2. Por que o problema está em PSPACE

- Cada movimento remove um vértice livre; portanto, a profundidade máxima da recursão é O(n).
- VENCE explora um ramo por vez. Depois de analisar um filho, o espaço é reutilizado.
- A correção é uma indução forte em |R|: existe movimento vencedor se algum filho for perdedor para o adversário; se nenhum filho for perdedor, não há estratégia vencedora.
- Cada quadro usa O(n) bits. Com O(n) quadros e a matriz de adjacência, o total é O(n²) bits, polinomial na entrada.

## 3. Por que a redução identidade funciona

Os jogos por sobrevivência e pontuação têm os mesmos movimentos até o primeiro bloqueio.

- No início do turno de A, os placares são iguais.
- No início do turno de B, A tem um ponto a mais.
- Se A é bloqueado primeiro, A não pode terminar com mais pontos que B.
- Se B é bloqueado primeiro, A já está um ponto à frente e pode continuar aumentando sua pontuação.

Por isso, quem é bloqueado primeiro determina a resposta SIM/NÃO nos dois critérios. A transformação apenas copia `(G,a,b)` e custa O(N). Nas duas direções, usamos a mesma estratégia até o bloqueio; no jogo por pontuação, qualquer continuação legal determinística serve depois.

## 4. Como explicar o alfa-beta

- O Negamax alterna a perspectiva: o valor do filho é negado antes de ser comparado.
- A recorrência é `V_d(s) = max_m {-V_{d-1}(filho_m)}`.
- Na janela [alfa,beta], fail-soft significa: se V ≤ alfa, o retorno é ≤ alfa; se V ≥ beta, o retorno é ≥ beta.
- Quando o melhor valor já alcança beta, um ancestral minimizador evita esse ramo. Os movimentos restantes não mudam a decisão e podem ser podados.
- Sem poda, a correção segue por indução na profundidade. A poda preserva esse valor; se todos os terminais são alcançados, o resultado é exato.

## 5. O que a heurística de área mede

`h = (A_t - A_o)/(A_t + A_o)` compara quantos vértices livres cada jogador alcança independentemente.

- Se A_o = 0, o adversário já está bloqueado e h = 1: a vitória é imediata.
- Se as regiões são disjuntas e cada uma tem um caminho que a percorre inteira, os lances são independentes. A vence exatamente quando A_t > A_o.
- Fora desses casos, regiões compartilhadas e caminhos que não cobrem toda a área podem tornar a avaliação incorreta. Por isso h não é probabilidade nem garantia de jogada ótima.
- Posições terminais são tratadas exatamente pelo Negamax, sem usar h.

## 6. Como ler os experimentos

- **Busca exata:** 64 buscas. Os valores com e sem poda coincidiram. O total caiu de 622.613 para 44.330 nós, redução de 92,9%. Isso mede eficiência, não qualidade da heurística.
- **Profundidade:** 240 execuções. A poda aumentou a profundidade média concluída em todos os orçamentos. Em 2 s, foram 5,00 níveis sem poda e 6,25 com poda.
- **Partidas:** 576 jogos, 96 por profundidade e adversário. Contra o aleatório, as taxas gerais foram 76,0%, 84,4% e 87,5% nas profundidades 3, 4 e 5. Contra o guloso, foram 74,0%, 84,4% e 80,2%.
- **Interpretação:** profundidade maior não melhora necessariamente todos os casos. A profundidade 4 foi a melhor contra o guloso nesse conjunto.
- **Lado:** a busca teve taxas maiores como A nas seis configurações; por isso, os resultados também dependem da vantagem de iniciar.

## 7. Limitações que podem ser perguntadas

- Os grafos são gerados por uma família aleatória específica, não uma amostra de todas as arenas.
- Há apenas dois baselines e orçamentos de até 2 s.
- As configurações são emparelhadas, mas não totalmente independentes.
- O teste da construção dirigida cobre 156 instâncias com n = 2 e k ∈ {2,3}; não cobre n > 2, toda a classe 3-CNF nem a versão não direcionada.
- Os experimentos demonstram comportamento prático; as garantias formais estão nas provas de PSPACE, alfa-beta e na proposição sobre h.
