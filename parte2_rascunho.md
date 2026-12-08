# 5 Parte II — Tron generalizado por sobrevivência

## 5.1 Regras e exemplo

O Tron combinatório é um jogo de dois jogadores estudado por Bodlaender e Kloks (1990). Cada participante controla um marcador e, em turnos alternados, desloca-o para um vértice adjacente ainda não visitado. Os jogadores percorrem caminhos próprios, mas compartilham o conjunto de vértices visitados: uma posição utilizada por qualquer participante torna-se indisponível para ambos. Perde o primeiro jogador que, em seu turno, não possuir um movimento legal.

Consideramos a variante generalizada em grafos não direcionados com posições iniciais dadas. O tabuleiro é um grafo $G=(V,E)$: cada vértice representa uma posição, e cada aresta indica um deslocamento permitido. O grafo e as posições iniciais fazem parte da entrada, de modo que o problema abrange tabuleiros de tamanho arbitrário. Ambos os jogadores conhecem o estado completo antes de cada decisão, e a condição de vitória é exclusivamente a sobrevivência, sem pontuação nem empate.

### 5.1.1 Regras formais

Sejam $A$ e $B$ os jogadores, com $A$ iniciando. Uma instância contém $G=(V,E)$ e vértices iniciais distintos $a,b\in V$. Uma posição é representada por

$$
s=(G,R,p_A,p_B,t),
$$

em que $R\subseteq V$ é o conjunto de vértices disponíveis como destino, $p_A$ e $p_B$ são as posições dos marcadores e $t\in\{A,B\}$ indica o jogador da vez. Uma posição válida satisfaz $p_A,p_B\in V\setminus R$ e $p_A\neq p_B$. Inicialmente,

$$
R=V\setminus\{a,b\},\qquad p_A=a,\qquad p_B=b,\qquad t=A.
$$

Os movimentos legais em $s$ são

$$
L(s)=N_G(p_t)\cap R.
$$

Ao escolher $v\in L(s)$, o jogador move seu marcador para $v$ e o turno passa ao adversário:

$$
R'=R\setminus\{v\},\qquad p'_t=v,\qquad t'=\operatorname{oponente}(t),
$$

enquanto a posição do outro marcador permanece inalterada. O vértice deixado para trás continua fora de $R$, o que impede qualquer retorno.

Se $L(s)=\varnothing$, o jogador da vez perde. Cada movimento remove exatamente um vértice de $R$; logo, uma partida a partir de $s$ possui no máximo $|R|$ movimentos. O jogo é finito, determinístico, de informação perfeita e sempre termina com um vencedor. Por indução sobre $|R|$, toda posição válida é vencedora para exatamente um dos jogadores.

### 5.1.2 Exemplo de posição

Considere o caminho $v-u-A-w-x-y-B$. O losango azul representa $A$, que realiza o primeiro movimento, e o círculo vermelho representa $B$. Os vértices cinza estão disponíveis; os brancos e as posições iniciais já foram utilizados.

![**Figura 1.** Posição do exemplo: $A$ pode vencer escolhendo inicialmente o vértice $w$.](tron_toy.svg){width=52%}

Inicialmente, $R=\{v,u,w,x,y\}$, e $A$ tem duas alternativas:

- **Ramo perdedor:** após $A\to u$, $B$ é obrigado a jogar $B\to y$. Em seguida, $A\to v$ e $B\to x$. O jogador $A$ fica sem vértice disponível adjacente e perde.
- **Ramo vencedor:** após $A\to w$, $B$ novamente só pode jogar $B\to y$. Agora $A$ responde $w\to x$. Como $x$ era o único movimento legal restante para $B$, o adversário fica sem jogada e $A$ vence.

A escolha inicial $A\to w$ é decisiva porque consome o último vértice acessível a $B$. O exemplo mostra que não basta contar os vértices restantes: também é preciso considerar quem conseguirá utilizar primeiro cada passagem.

### 5.1.3 Estratégia vencedora e problema de decisão

Uma estratégia especifica o movimento escolhido em cada posição em que um jogador deve agir. Ela é vencedora se garantir a eliminação do adversário para todas as sequências de respostas possíveis. Assim, uma posição é vencedora para o jogador da vez quando existe um movimento que a transforma em uma posição perdedora para o adversário.

**TRON-SOBREVIVÊNCIA**

**Entrada:** um grafo não direcionado $G=(V,E)$ e vértices iniciais distintos $a,b\in V$.  
**Pergunta:** $A$ possui estratégia vencedora a partir de $(G,V\setminus\{a,b\},a,b,A)$?

Durante a busca, a mesma pergunta é aplicada a posições intermediárias $(G,R,p_A,p_B,t)$, sob a perspectiva do jogador da vez. A alternância entre escolhas de $A$ e respostas de $B$ combina quantificações existenciais e universais. Como cada partida tem no máximo $n-2$ movimentos, a árvore de jogo pode ser percorrida em profundidade com espaço polinomial; não estamos no cenário de jogos com número exponencial de movimentos associado a EXPTIME.

## 5.2 Complexidade computacional

Adotamos a variante por sobrevivência, na qual perde o primeiro jogador incapaz de mover (BODLAENDER; KLOKS, 1990). Para provar PSPACE-dificuldade, utilizamos como problema auxiliar a variante por pontuação analisada por Miltzow, cuja resposta depende da quantidade de vértices visitados. O resultado utilizado vale para grafos não direcionados com posições iniciais dadas (MILTZOW, 2012; MILTZOW, 2015, Teorema 3.20).

### 5.2.1 Pertinência a PSPACE

**Teorema.** TRON-SOBREVIVÊNCIA pertence a PSPACE.

**Demonstração.** Exibimos uma DFS com *backtracking* que decide $\operatorname{VENCE}(s)$ usando espaço polinomial. Seja $n=|V|$. A entrada $\langle G,a,b\rangle$ é representada pela matriz de adjacência $M$ de $G$, com $n^2$ bits, e pelos vértices iniciais, com $O(\log n)$ bits. A função recebe uma posição válida e gera os movimentos legais sob demanda:

```text
ALGORITMO VENCE(s = (G, R, p_A, p_B, t))
    // Pós: VERDADEIRO sse o jogador da vez tem estratégia vencedora.
    para v := 1 até n:
        se M[p_t][v] = 1 e v ∈ R:       // v ∈ L(s)
            se t = A:
                s' := (G, R \ {v}, v, p_B, B)
            senão:
                s' := (G, R \ {v}, p_A, v, A)

            se ¬VENCE(s'):
                retorne VERDADEIRO      // Movimento vencedor.

    retorne FALSO                       // Nenhum movimento vencedor.
```

Para decidir a instância original, chamamos $\operatorname{VENCE}(s_0)$ em $s_0=(G,V\setminus\{a,b\},a,b,A)$.

**Correção.** Provamos por indução forte em $|R|$ que $\operatorname{VENCE}(s)$ retorna VERDADEIRO se, e somente se, o jogador da vez tem estratégia vencedora. Se $|R|=0$, ou mais geralmente se $L(s)=\varnothing$, o jogador da vez perde e o laço retorna FALSO.

Para $|R|=k\geq1$, suponha a correção para toda posição com menos de $k$ vértices disponíveis. Cada filho $s'$ satisfaz $|R'|=k-1$, e a hipótese se aplica. Se o jogador da vez tem estratégia vencedora, existe $v^*\in L(s)$ que deixa o adversário em posição perdedora. A chamada correspondente retorna FALSO pela hipótese de indução, e o laço retorna VERDADEIRO. Reciprocamente, se o algoritmo retorna VERDADEIRO, algum filho retornou FALSO. Pela hipótese, o adversário não tem estratégia vencedora nesse filho; pela determinacia do jogo, o movimento correspondente força a vitória do jogador da vez.

**Espaço.** A matriz $M$ é mantida globalmente por referência, sem ser copiada nas chamadas. Cada movimento remove um vértice de $R$, de modo que a pilha tem profundidade $O(n)$. Cada quadro armazena um vetor de bits para $R$, as posições $p_A,p_B$, o jogador da vez e o iterador $v$, totalizando $O(n+\log n)=O(n)$ bits. Após o retrocesso, o mesmo espaço é reutilizado. Portanto,

$$
S(n)=O(n^2)+O(n)\cdot O(n)=O(n^2)\text{ bits},
$$

que é polinomial no tamanho da entrada. $\square$

### 5.2.2 PSPACE-dificuldade

Definimos **TRON-PONTUAÇÃO** com os mesmos movimentos até o primeiro bloqueio. Se um jogador não tiver movimento legal, ele permanece em sua posição, enquanto o adversário continua; a partida termina quando nenhum dos dois puder se mover. Sejam $s_A$ e $s_B$ os números de vértices visitados, incluindo os iniciais. A resposta é SIM se $A$ possui estratégia que garanta $s_A>s_B$, contra todas as respostas de $B$. Empates e vitórias de $B$ correspondem a NÃO. TRON-PONTUAÇÃO é PSPACE-completo em grafos não direcionados com posições iniciais dadas (MILTZOW, 2012; MILTZOW, 2015). Em particular,

$$
\mathrm{TQBF}\leq_p\mathrm{TRON\text{-}PONTUAÇÃO}.
$$

No jogo por sobrevivência, quem fica preso primeiro perde imediatamente; no jogo por pontuação, o outro jogador ainda pode somar pontos. O seguinte lema relaciona os dois critérios.

**Lema do primeiro bloqueio.** Considere o primeiro turno em que o jogador da vez não possui movimento legal. Esse jogador é o primeiro bloqueado, mesmo que o adversário também não tenha movimentos disponíveis.

1. Se $A$ é o primeiro bloqueado, a pontuação final satisfaz $s_A\leq s_B$.
2. Se $B$ é o primeiro bloqueado, a pontuação final satisfaz $s_A>s_B$.

**Demonstração.** Inicialmente, $s_A=s_B=1$. Enquanto ninguém estiver bloqueado, os movimentos se alternam, começando por $A$. No início de cada turno de $A$, ambos realizaram o mesmo número de movimentos e $s_A=s_B$; no início de cada turno de $B$, $A$ realizou um movimento a mais e $s_A=s_B+1$. Se $A$ for o primeiro bloqueado, sua pontuação permanece fixa, enquanto a de $B$ só pode aumentar, provando o item 1. Se $B$ for o primeiro bloqueado, $A$ já está um ponto à frente e pode apenas aumentar sua pontuação, provando o item 2. $\square$

| Primeiro bloqueado | Pontuação nesse instante | Sobrevivência | Resultado final por pontuação |
|---|---|---|---|
| $A$ | $s_A=s_B$ | $A$ perde | $A$ empata no melhor caso e perde nos demais |
| $B$ | $s_A=s_B+1$ | $A$ vence | $A$ vence |

Reduzimos **TRON-PONTUAÇÃO $\leq_p$ TRON-SOBREVIVÊNCIA**, do problema conhecido para o problema estudado, usando a transformação identidade:

```text
ALGORITMO ReducaoTronPontuacaoParaSobrevivencia(G, a, b)
    // Pré: G é não direcionado e a, b são vértices distintos de G.
    // Pós: a resposta para A é preservada ao trocar pontuação por sobrevivência.
    retorne (G, a, b)
    // Complexidade: O(N) para copiar uma entrada de N bits; saída com N bits.
```

A transformação é polinomial e não acrescenta vértices, arestas ou gadgets. Sua correção segue nas duas direções.

**($\Rightarrow$) Pontuação implica sobrevivência.** Se $\langle G,a,b\rangle$ é uma instância SIM de TRON-PONTUAÇÃO, seja $\omega$ uma estratégia que garanta $s_A>s_B$. Usamos $\omega$ no jogo por sobrevivência até o primeiro bloqueio. Toda linha de respostas de $B$ nesse jogo também é válida no jogo por pontuação. O primeiro bloqueado não pode ser $A$, pois o item 1 do lema impediria a vitória estrita por pontuação. Logo, $B$ é bloqueado primeiro e perde imediatamente. Assim, $\omega$ garante a vitória por sobrevivência contra todas as respostas de $B$.

**($\Leftarrow$) Sobrevivência implica pontuação.** Se $A$ possui estratégia vencedora $\omega$ por sobrevivência, seguimos $\omega$ no jogo por pontuação até o primeiro bloqueio e adotamos depois qualquer continuação legal determinística previamente fixada. Contra qualquer linha de respostas de $B$, o primeiro bloqueado não pode ser $A$, pois isso daria a $B$ uma linha vencedora contra $\omega$ no jogo de sobrevivência. Portanto, $B$ é bloqueado primeiro e, pelo item 2 do lema, toda continuação legal termina com $s_A>s_B$.

Por exemplo, no caminho $a-u-b$, com $A$ em $a$ e $B$ em $b$, a jogada $A\to u$ deixa $B$ sem movimento: $A$ vence por sobrevivência e também por pontuação, pois $s_A=2>1=s_B$. Já no grafo com apenas os vértices iniciais e nenhuma aresta, $A$ começa bloqueado, perde por sobrevivência e apenas empata por pontuação; como a vitória exige desigualdade estrita, ambas as respostas são NÃO.

Obtemos a cadeia

$$
\mathrm{TQBF}\leq_p\mathrm{TRON\text{-}PONTUAÇÃO}
\leq_p\mathrm{TRON\text{-}SOBREVIVÊNCIA}.
$$

A primeira redução é o resultado de Miltzow; a segunda é a identidade cuja correção foi demonstrada. Como TQBF é PSPACE-completo, TRON-SOBREVIVÊNCIA é PSPACE-difícil. Juntamente com a pertinência demonstrada na Seção 5.2.1, concluímos:

**Corolário.** TRON-SOBREVIVÊNCIA é PSPACE-completo. $\square$

### 5.2.3 Gadgets da construção dirigida

Para ilustrar a origem da dificuldade, apresentamos os gadgets essenciais da construção dirigida atribuída por Miltzow a Bodlaender. Dada uma TQBF $\psi$, cada variável $x_i$ é representada por um losango. O jogador dono da variável escolhe um ramo; o adversário percorre um vértice forçado, mantendo a sincronia. Para tornar $x_i$ verdadeira, o jogador atravessa $\neg x_i$, deixando $x_i$ livre.

![**Figura 2.** Gadget de variável: a travessia de um ramo determina qual literal permanece livre.](tron_gadget_variavel.svg){width=70%}

Terminadas as atribuições, $A$ percorre uma fila de $k-1$ vértices e $B$ percorre outros $k-1$ vértices de um ciclo de $k$ cláusulas, deixando apenas $c^*$ livre. Cada cláusula tem arcos para seus literais e para um *dummy* sem saída. $A$ entra em $c^*$, $B$ toma o dummy e $A$ só se move se houver um literal verdadeiro livre. Assim, $A$ vence exatamente quando $\psi$ é verdadeira.

Em `verifica_reducao_dirigida.py`, comparamos a busca exaustiva com o valor da fórmula em 156 instâncias sintáticas com $n=2$ e $k\in\{2,3\}$: 32 verdadeiras e 124 falsas, sem divergências. O teste não cobre $n>2$, toda a classe 3-CNF nem a versão não direcionada.

A versão não direcionada de Miltzow (2012, Teorema 2) adiciona caminhos alongados, uma fila ramificada, um gadget para o dummy e caminhos de reserva, ajustados à pontuação. Não reapresentamos essa análise: a PSPACE-dificuldade segue de TRON-PONTUAÇÃO e do Lema do primeiro bloqueio, que transfere a resposta para o mesmo grafo não direcionado sob a regra de sobrevivência.

## 5.3 Busca adversarial e garantia de qualidade

A determinação exata do vencedor pode ser feita por minimax. Utilizamos sua formulação Negamax, com valores na perspectiva do jogador da vez: $+1$ representa vitória forçada e $-1$, derrota. Em uma busca de profundidade limitada, folhas não terminais são estimadas por $h(s)\in[-1,1]$.

```text
ALGORITMO NegamaxAlfaBeta(s, d, alfa, beta)
    // Pré: s é válida, d ≥ 0 e h(s) ∈ [-1,1].
    // Pós: valor na perspectiva do jogador da vez.
    L ← MovimentosLegais(s)
    se L = ∅:
        retorne -1                         // Derrota.
    se d = 0:
        retorne Avaliar(s)                 // Folha heurística.

    melhor ← -∞
    para m em OrdenarMovimentos(s, L):
        filho ← Aplicar(s, m)
        valor ← -NegamaxAlfaBeta(filho, d-1, -beta, -alfa)
        melhor ← max(melhor, valor)
        alfa ← max(alfa, melhor)
        se alfa ≥ beta:
            interrompa                     // Poda dos ramos restantes.

    retorne melhor
```

A chamada inicial usa $\alpha=-\infty$ e $\beta=+\infty$. Sem poda, a correção segue por indução em $d$: os casos terminal e $d=0$ são imediatos; para $d>0$, a hipótese aplicada aos filhos fornece a recorrência

$$
V_d(s)=\max_{m\in L(s)}\{-V_{d-1}(\operatorname{Aplicar}(s,m))\}.
$$

Para justificar a poda, usamos o invariante da janela: se o valor estiver entre $\alpha$ e $\beta$, ele é retornado exatamente; valores menores ou iguais a $\alpha$ produzem *fail-low*, e valores maiores ou iguais a $\beta$ produzem *fail-high*. O invariante vale nas folhas e é preservado pela negação da janela nos filhos. Quando $\texttt{melhor}\geq\beta$, o valor maximizador da posição já é $\geq\beta$; portanto, o ancestral minimizador não escolherá esse ramo, e os filhos restantes não podem alterar a decisão na raiz. Se não houver corte, todos os filhos são avaliados. Por indução, a poda preserva o valor minimax de profundidade limitada; se todos os terminais forem alcançados, preserva também o resultado exato do jogo.

### 5.3.1 Avaliação por espaço alcançável

Para uma posição não terminal, calculamos independentemente os vértices disponíveis que cada marcador pode alcançar. Sejam $A_t(s)$ e $A_o(s)$ essas quantidades para o jogador da vez e para o adversário. Definimos

$$
h(s)=\frac{A_t(s)-A_o(s)}{A_t(s)+A_o(s)}.
$$

Como a posição é não terminal, $A_t(s)\geq1$ e o denominador é positivo. Na implementação, as contagens são feitas por duas DFSs, em tempo $O(n+m)$. Na ordenação heurística, priorizamos vitórias imediatas e depois os movimentos com maior avaliação. Para fator de ramificação $b$ e profundidade $d$, a busca visita $O(b^d)$ nós no pior caso; a poda melhora a execução prática, mas não elimina esse limite exponencial.

A avaliação possui uma garantia de erro, embora fraca. Como $A_t,A_o\geq0$, temos $-1\leq h(s)\leq1$. Se $v(s)\in\{-1,+1\}$ é o valor verdadeiro da posição, então

$$
|h(s)-v(s)|\leq1+|h(s)|\leq2.
$$

De fato, se $h(s)\geq0$, o maior erro ocorre quando $v(s)=-1$ e vale $1+h(s)$; quando $v(s)=+1$, o erro é $1-h(s)$. O caso $h(s)<0$ é simétrico. Além disso, posições terminais são avaliadas exatamente pelo Negamax, sem usar $h$.

Esse limitante **não** assegura que a jogada escolhida sob profundidade limitada seja ótima. As regiões contadas podem se sobrepor, e o número de vértices alcançáveis não determina a duração de um caminho nem quem chegará primeiro a um gargalo. Assim, $h$ não é interpretada como probabilidade de vitória nem como avaliação admissível. A garantia exata vale quando a busca termina em posições terminais; fora desse caso, vale apenas o limite de erro demonstrado.

## 5.4 Experimentos

O simulador foi validado na posição da Seção 5.1.2 e em 15 testes automatizados. As demais instâncias são grafos conexos gerados com sementes fixas, com arestas e posições iniciais registradas nos CSVs. A comparação exata usa ordenação lexicográfica; os experimentos de profundidade e as partidas usam ordenação heurística. Tempos e profundidades obtidas sob orçamento dependem do computador e da carga de execução.

**Busca exata e poda.** Foram usados quatro grafos para cada $n\in\{5,6,7,8,10,12,14,16\}$, totalizando 32 instâncias e 64 buscas. As duas implementações retornaram o mesmo valor em todas as posições. O total de nós visitados caiu de 622.613 sem poda para 44.330 com poda, uma redução de 92,9%. O ganho foi mais acentuado nas instâncias maiores: para $n=16$, as médias foram 137.551,75 e 9.017,25 nós, respectivamente. A Figura 3 usa escala logarítmica para apresentar conjuntamente valores de magnitudes muito diferentes.

![**Figura 3.** Número médio de nós visitados pela busca exata, com e sem poda alfa-beta, em função de $n$, com escala logarítmica no eixo vertical.](experimentos/comparacao_poda.svg){width=100%}

**Profundidade sob orçamento.** Foram usados dois grafos para cada $n\in\{12,24,48,96\}$, três repetições e orçamentos de 0,005 a 2 s, totalizando 240 execuções. Registramos apenas a última profundidade totalmente concluída antes do prazo, descartando chamadas interrompidas; profundidade zero significa que nem a primeira iteração foi concluída. A ordem das variantes foi alternada entre repetições.

| Orçamento (s) | Sem poda | Com poda |
|---:|---:|---:|
| 0,005 | 1,29 | 1,67 |
| 0,02 | 2,13 | 2,63 |
| 0,1 | 3,75 | 4,50 |
| 0,5 | 4,29 | 5,25 |
| 2,0 | 5,00 | 6,25 |

A poda aumentou a profundidade média em todos os orçamentos. O maior excedente de tempo foi 28,125 ms, observado em uma execução com $n=96$ e orçamento de 0,005 s; ele decorre da verificação do prazo entre operações e está registrado no CSV.

![**Figura 4.** Profundidade média completamente explorada em função do orçamento de tempo, com escala logarítmica no eixo horizontal.](experimentos/profundidade_tempo.svg){width=100%}

A separação por tamanho mostra o custo do aumento do grafo. Com poda e orçamento de 2 s, as profundidades médias foram 10 para $n=12$, 8,50 para $n=24$, 4,50 para $n=48$ e 2 para $n=96$. Para $n=12$, todas as execuções atingiram o teto a partir de 0,5 s, de modo que valores posteriores não representam ganho adicional. Para $n=96$, nenhuma iteração terminou com 0,005 ou 0,02 s. Assim, o resultado agregado deve ser interpretado junto com a saturação e os zeros registrados nos dados.

![**Figura 5.** Profundidade média com poda, separada pelo número de vértices e pelo orçamento de tempo.](experimentos/profundidade_vertices.svg){width=100%}

**Taxa de vitória.** Foram usados seis grafos para cada $n\in\{8,12,16,20\}$, duas configurações de posições iniciais e os dois lados para a busca. Cada par profundidade–adversário disputou 96 partidas; com profundidades 3, 4 e 5 e dois adversários, foram 576 partidas. As configurações são emparelhadas por grafo, posições e semente, mas não são observações totalmente independentes.

| Profundidade | Adversário | Vitórias — taxa geral | Como A | Como B |
|---:|---|---:|---:|---:|
| 3 | Aleatório | 73/96 — 76,0% | 79,2% | 72,9% |
| 3 | Guloso | 71/96 — 74,0% | 83,3% | 64,6% |
| 4 | Aleatório | 81/96 — 84,4% | 91,7% | 77,1% |
| 4 | Guloso | 81/96 — 84,4% | 91,7% | 77,1% |
| 5 | Aleatório | 84/96 — 87,5% | 95,8% | 79,2% |
| 5 | Guloso | 77/96 — 80,2% | 87,5% | 72,9% |

Contra o agente aleatório, a taxa geral aumentou em todas as profundidades. Contra o guloso, passou de 74,0% na profundidade 3 para 84,4% na 4, mas recuou para 80,2% na 5. Portanto, profundidade maior melhorou o desempenho médio nesse conjunto, sem produzir ganho monotônico em todos os adversários. As taxas como $A$ foram superiores às obtidas como $B$ nas seis configurações, evidenciando a influência do lado nesses emparelhamentos.

![**Figura 6.** Taxa de vitória geral da busca em função da profundidade, contra os agentes aleatório e guloso.](experimentos/taxas_vitoria.svg){width=100%}

Os experimentos ilustram o comportamento da implementação, mas não constituem prova de qualidade da heurística. A família de grafos gerados, os dois baselines e os orçamentos de até 2 s limitam a generalização. Os dados, as sementes e o protocolo completo estão em `experimentos/`; `experimentos.py` recria os CSVs e as figuras, incluindo uma visualização suplementar das vitórias por lado em `taxas_vitoria_lado.svg`.

## Referências

- BODLAENDER, H. L.; KLOKS, A. J. J. **Fast Algorithms for the TRON Game on Trees**. Relatório técnico RUU-CS-90-11, Department of Computer Science, Utrecht University, 1990. Disponível em: https://ics-archive.science.uu.nl/research/techreps/repo/CS-1990/1990-11.pdf.
- GAREY, M. R.; JOHNSON, D. S. **Computers and Intractability: A Guide to the Theory of NP-Completeness**. New York: W. H. Freeman, 1979.
- MILTZOW, T. **Tron, a combinatorial Game on abstract Graphs**. In: *Fun with Algorithms (FUN 2012)*. LNCS 7288, p. 293–304, 2012. DOI: https://doi.org/10.1007/978-3-642-30347-0_29.
- MILTZOW, T. **Geometric and Combinatorial Problems of Matching and Partitioning in Theoretical Computer Science**. Tese de doutorado, Freie Universität Berlin, 2015. Capítulo 3, especialmente Seção 3.4.1, *Normal Play*. Disponível em: https://refubium.fu-berlin.de/handle/fub188/6892.
- SIPSER, M. **Games, Generalized Geography**. 18.404J — *Theory of Computation*, Lecture 19, MIT OpenCourseWare, 2020. Disponível em: https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/lecture-notes/.

## Apêndice A — Declaração de uso de IA na Parte II

Os prompts abaixo são resumos das tarefas, não transcrições literais. A dupla permanece responsável pela verificação e pela redação aprovada.

| Data e ferramenta | Tarefa e prompt resumido | O que a IA gerou | Verificação humana |
|---|---|---|---|
| 03/12 — Kimi K3.1 Pro, OpenCode | Pesquisar fontes primárias sobre Tron e jogos de formação de caminhos, distinguindo sobrevivência e pontuação. | Referências e condições de aplicação dos resultados. | Leitura das fontes e estudos próprios; a atribuição da regra de sobrevivência foi conferida no relatório de Bodlaender–Kloks. |
| 03–04/12 — Kimi K3.1 Pro, OpenCode | Reescrever contextualização, regras, exemplo e organização da Parte II. | Revisão textual e adaptação do exemplo à figura. | Regras e exemplo definidos pelo grupo; os ramos da partida foram conferidos também por força bruta. |
| 04/12 — Kimi K3.1 Pro, OpenCode | Implementar simulador Python/Tkinter e Docker a partir das regras fornecidas. | Código do simulador e da interface. | O grupo observou a correspondência com as regras; a versão atual passou em 15 testes da lógica e no teste da GUI no Docker. |
| 04–05/12 — Gemini Notebook LM, modelo não identificado | Explicar conceitos e revisar exemplos sobre provas PSPACE e PSPACE-dificuldade. | Explicações e revisão conceitual. | Seleção das fontes que alimentaram a ferramenta, leitura e estudos próprios. |
| 05/12 — Kimi K3.1 Pro, OpenCode | Transcrever as provas fornecidas pelo autor, padronizando notação e Markdown, sem acrescentar argumentos. | Formatação da pertinência a PSPACE e da redução identidade. | Algoritmo, indução, análise de espaço, lema e redução elaborados pelo autor; sugestões revisadas antes da incorporação. |
| 06–07/12 — Kimi K3.1 Pro, OpenCode | Reformular o texto para TRON-SOBREVIVÊNCIA, remover a antiga abstração de TNT Run e condensar os gadgets. | Nova contextualização, padronização da nomenclatura e ajustes bibliográficos. | O grupo escolheu estudar diretamente Tron; as demonstrações fornecidas foram preservadas. A construção de Miltzow é citada, não reivindicada como própria. |
| 07–08/12 — Kimi K3.1 Pro, OpenCode | Implementar e revisar experimentos, testar o simulador e corrigir problemas apontados por revisores. | Negamax com prazo, ordenação heurística, CSVs, figuras, testes e correções metodológicas. | Foram executados 15 testes, o teste da GUI, 156 instâncias da construção dirigida e todos os experimentos; os totais do artigo foram conferidos nos CSVs. |
| 08/12 — Kimi K3.1 Pro, OpenCode | Cortar duplicações, trocar gráficos de barra por linhas quando apropriado e revisar a apresentação final. | Gráficos de linha com marcadores, condensação do texto e DOCX formatado. | Dados experimentais preservados; a aprovação final do texto e das figuras cabe à dupla. |
| 08/12 — Kimi K3.1 Pro, OpenCode | Ampliar os experimentos com mais vértices, maiores orçamentos e novas profundidades; refazer os gráficos e os resultados. | Busca exata até $n=16$, profundidade até $n=96$ e 2 s, 576 partidas nas profundidades 3–5 e novas figuras. | Foram conferidos 64 buscas exatas, 240 execuções sob orçamento e 576 partidas; totais, saturação, excedente de prazo e taxas foram recalculados dos CSVs. |
| 08/12 — Kimi K3.1 Pro, OpenCode | Completar a justificativa de correção da busca e estabelecer uma garantia formal possível para $h$. | Prova pelo invariante da janela alfa-beta e limitante $|h-v|\leq1+|h|\leq2$. | Não se afirmou otimalidade nem admissibilidade da heurística; a demonstração deve ser compreendida e verificada pela dupla antes da defesa. |

**Declaração de autoria e uso negativo.** Não utilizamos IA para criar o algoritmo VENCE, a indução de sua correção, a análise de espaço, o Lema do primeiro bloqueio ou a redução identidade: o raciocínio e a redação inicial dessas etapas são próprios. A IA foi usada posteriormente para transcrição, revisão conceitual e condensação editorial, conforme a tabela. A construção dos gadgets pertence à literatura citada. A prova do invariante alfa-beta e a garantia de erro da função $h$ receberam apoio de IA nesta revisão e, portanto, não estão incluídas nessa declaração negativa.
