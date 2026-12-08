# 5 Parte II — Tron generalizado por sobrevivência: complexidade e busca adversarial

## 5.1 Tron e formulação combinatória

O Tron combinatório é um jogo de dois jogadores estudado por Bodlaender e Kloks (1990). Cada participante controla um marcador e, em turnos alternados, desloca-o para um vértice adjacente ainda não visitado. Os jogadores percorrem caminhos próprios, mas compartilham o conjunto de vértices visitados: uma posição utilizada anteriormente por qualquer participante torna-se indisponível para ambos. Perde o primeiro jogador que, em seu turno, não possuir um movimento legal.

Neste trabalho, consideramos a variante generalizada em grafos não direcionados com posições iniciais dadas. O tabuleiro é descrito por um grafo $G=(V,E)$: cada vértice representa uma posição, e cada aresta indica um deslocamento permitido. Ambos os jogadores conhecem o estado completo do jogo antes de cada decisão.

O grafo e as posições iniciais fazem parte da entrada. Assim, o problema não se restringe a um tabuleiro fixo, cujo vencedor poderia ser precomputado, mas abrange famílias de grafos de tamanho arbitrário. A condição de vitória é exclusivamente a sobrevivência, não havendo pontuação nem empate.

## 5.1.1 Regras formais

Sejam $A$ e $B$ os jogadores, com $A$ iniciando a partida. Uma instância contém $G=(V,E)$ e os vértices iniciais distintos $a,b\in V$, ocupados respectivamente por $A$ e $B$. Uma posição é representada por

$$
s=(G,R,p_A,p_B,t),
$$

em que $R\subseteq V$ é o conjunto de vértices disponíveis como destino, $p_A$ e $p_B$ são as posições dos marcadores e $t\in\{A,B\}$ indica o jogador da vez. Uma posição é considerada válida quando $p_A,p_B\in V\setminus R$, $p_A\neq p_B$ e $t\in\{A,B\}$. Inicialmente,

$$
R=V\setminus\{a,b\},\qquad p_A=a,\qquad p_B=b,\qquad t=A.
$$

Os vértices iniciais já são considerados utilizados e, por isso, não pertencem a $R$. Os movimentos legais em $s$ são

$$
L(s)=N_G(p_t)\cap R,
$$

onde $N_G(p_t)$ denota a vizinhança de $p_t$. Ao escolher $v\in L(s)$, o jogador move seu marcador para $v$ e o turno passa ao adversário. A nova configuração satisfaz

$$
R'=R\setminus\{v\},\qquad p'_t=v,\qquad t'=\operatorname{oponente}(t),
$$

enquanto a posição do outro marcador permanece inalterada. O vértice deixado para trás continua fora de $R$, o que impede qualquer retorno.

Se $L(s)=\varnothing$, o jogador da vez é eliminado e o adversário vence. Cada movimento remove exatamente um vértice de $R$; portanto, uma partida a partir de $s$ possui no máximo $|R|$ movimentos. O jogo é finito, determinístico, de informação perfeita e sempre termina com um vencedor. Por indução sobre $|R|$, toda posição válida é vencedora para exatamente um dos jogadores. Assim, dizer que um jogador não possui estratégia vencedora equivale a dizer que ele está em uma posição perdedora.

A escolha de PSPACE decorre da estrutura do jogo: há dois jogadores em turnos alternados, de modo que a existência de uma estratégia vencedora combina escolhas existenciais e respostas universais. Além disso, cada movimento consome um vértice, limitando uma partida a no máximo $n-2$ movimentos. Assim, a árvore de jogo pode ser percorrida em profundidade, com retrocesso e sem armazenamento integral, utilizando espaço polinomial. Não estamos no cenário de jogos com número exponencial de movimentos associado a EXPTIME.

## 5.1.2 Exemplo de posição

Considere o caminho $v-u-A-w-x-y-B$. O losango azul representa o jogador $A$, que realiza o primeiro movimento, e o círculo vermelho representa o adversário $B$. Os vértices cinza compõem a parte jogável do tabuleiro, enquanto os vértices brancos já foram utilizados. As posições iniciais dos dois marcadores também são consideradas utilizadas e, portanto, não podem ser escolhidas como destino.

![Grafo do exemplo: o losango azul representa o jogador A e o círculo vermelho representa o adversário B.](tron_toy.svg)

Na figura, os deslocamentos ocorrem somente na vertical e na horizontal; na formulação geral, as adjacências são determinadas pelas arestas de $E$. Inicialmente, $R=\{v,u,w,x,y\}$, e $A$ tem duas alternativas:

- **Ramo perdedor para $A$:** após $A\to u$, $B$ é obrigado a jogar $B\to y$. Em seguida, $A\to v$ e $B\to x$. O jogador $A$ fica sem qualquer vértice disponível adjacente e $B$ vence.
- **Ramo vencedor para $A$:** após $A\to w$, $B$ novamente só pode jogar $B\to y$. Agora, entretanto, $A$ responde $w\to x$. Como $x$ era o único movimento legal restante para $B$, o adversário fica sem jogada e $A$ vence.

Assim, a escolha inicial $A\to w$ é decisiva: permite que $A$ consuma o último vértice acessível a $B$, enquanto a alternativa em direção a $u$ conduz ao próprio isolamento.

**Figura para a versão final:** utilizar `tron_toy.svg` como referência para a figura em TikZ, destacando a sequência vencedora $A\to w\to x$ e as respostas obrigatórias de $B$.

Esse exemplo mostra que não basta contar quantos vértices ainda existem. Também é preciso observar quais vértices cada jogador consegue alcançar e quem conseguirá utilizar primeiro uma passagem importante. A jogada vencedora não é a que simplesmente produz o maior caminho, mas a que deixa o adversário sem movimento.

## 5.1.3 Estratégia vencedora e problema de decisão

Uma estratégia especifica o movimento escolhido em cada posição em que um jogador deve agir. Ela é vencedora se garantir a eliminação do adversário para todas as sequências de respostas possíveis. Em outras palavras, uma posição é vencedora para o jogador da vez quando existe um movimento que a transforma em uma posição perdedora para o outro jogador.

**TRON-SOBREVIVÊNCIA**

**Entrada:** um grafo não direcionado $G=(V,E)$ e vértices iniciais distintos $a,b\in V$.  
**Pergunta:** $A$ possui estratégia vencedora a partir de $(G,V\setminus\{a,b\},a,b,A)$?

Durante a busca, a mesma pergunta é aplicada a posições intermediárias arbitrárias $(G,R,p_A,p_B,t)$, sempre sob a perspectiva do jogador da vez.

## 5.2 Complexidade computacional

Neste trabalho, adotamos a variante por sobrevivência de Tron, em que perde o primeiro jogador incapaz de mover (BODLAENDER; KLOKS, 1990). Para a demonstração de PSPACE-dificuldade, utilizamos como problema auxiliar a variante por pontuação analisada por Miltzow, na qual os dois caminhos são completados e a resposta é SIM quando $A$ pode garantir uma quantidade estritamente maior de vértices visitados. O resultado utilizado vale para grafos não direcionados com posições iniciais dadas (MILTZOW, 2015, Teorema 3.20). A relação entre as duas condições terminais é estabelecida na Seção 5.2.2. Empregamos “sobrevivência” para evitar ambiguidade com a expressão *normal play* utilizada por Miltzow para a variante por pontuação.

### 5.2.1 Pertinência a PSPACE

**Teorema.** TRON-SOBREVIVÊNCIA pertence a PSPACE.

**Demonstração.** Exibimos uma DFS com *backtracking* que decide $\operatorname{VENCE}(s)$ usando espaço polinomial. Seja $n=|V|$. A entrada $\langle G,a,b\rangle$ é representada pela matriz de adjacência $M$ de $G$, com $n^2$ bits, e pelos vértices iniciais, com $O(\log n)$ bits, totalizando $O(n^2)$ bits. A função recebe uma posição válida $s=(G,R,p_A,p_B,t)$ e gera $L(s)=N_G(p_t)\cap R$ sob demanda:

```text
ALGORITMO VENCE(s = (G, R, p_A, p_B, t))
    para v := 1 até n:
        se M[p_t][v] = 1 e v ∈ R:  // verifica se v ∈ L(s)
            se t = A:
                s' := (G, R \ {v}, v, p_B, B)
            senão:
                s' := (G, R \ {v}, p_A, v, A)

            se ¬VENCE(s'):
                retorne VERDADEIRO

    retorne FALSO
```

Para decidir a instância original $\langle G,a,b\rangle$, chamamos $\operatorname{VENCE}(s_0)$ a partir da posição inicial

$$
s_0=(G,V\setminus\{a,b\},a,b,A).
$$

**Correção por indução forte em $|R|$.** Para toda posição válida $s$, $\operatorname{VENCE}(s)$ é VERDADEIRO se, e somente se, o jogador da vez tem estratégia vencedora. Se $|R|=0$, então $L(s)=\varnothing$, o jogador da vez perde e o laço retorna FALSO.

**Hipótese de indução.** Para $k\geq1$, suponha a correção para toda posição com menos de $k$ vértices disponíveis. Seja $|R|=k$.

Se $L(s)=\varnothing$, o jogador da vez perde e o laço retorna FALSO. Caso contrário, cada filho $s'$ satisfaz $|R'|=k-1$, e a hipótese se aplica.

**($\Rightarrow$)** Se $t$ tem estratégia vencedora, existe $v^*\in L(s)$ que deixa o adversário em posição perdedora. A chamada correspondente retorna FALSO pela hipótese de indução, e o laço retorna VERDADEIRO ao alcançar $v^*$.

**($\Leftarrow$)** Se o laço retorna VERDADEIRO, algum filho retornou FALSO. Pela hipótese, o adversário não tem estratégia vencedora nesse filho. Pela determinacia do jogo, o movimento correspondente força a vitória de $t$.

Logo, por indução forte, $\operatorname{VENCE}(s_0)$ decide corretamente TRON-SOBREVIVÊNCIA.

**Análise de complexidade de espaço em bits.** Como o algoritmo realiza uma busca em profundidade e reutiliza a memória de trabalho após o retrocesso de cada ramo explorado, o espaço total utilizado é limitado pelo espaço da entrada somado ao produto entre a profundidade máxima da pilha de recursão e o espaço ocupado por um único quadro de ativação.

- **Matriz de adjacência $M$:** mantida globalmente, por referência e apenas para leitura durante toda a execução, ocupando $O(n^2)$ bits; o grafo não é copiado nos quadros da recursão.
- **Profundidade da pilha de recursão:** ao longo de qualquer caminho descendente na árvore de chamadas, cada nível recursivo corresponde a um movimento válido e remove exatamente um elemento de $R$, isto é, $|R'|=|R|-1$, enquanto o retrocesso restaura o estado antes de explorar os ramos irmãos. Como inicialmente $|R|=n-2$ e a recursão encerra quando $L(s)=\varnothing$, a profundidade máxima da pilha é $O(n)$.
- **Espaço por quadro de ativação:** como os vizinhos legais são gerados sob demanda, sem armazenar o conjunto $L(s)$ explicitamente, cada nível da pilha armazena apenas:
  - o conjunto $R$ atual, representado por um vetor de bits de comprimento $n$, ocupando $O(n)$ bits;
  - as posições $p_A$ e $p_B$, que são índices em $\{1,\ldots,n\}$ e ocupam $O(\log n)$ bits cada;
  - o jogador da vez $t\in\{A,B\}$, representado por 1 bit;
  - o iterador do laço $v\in\{1,\ldots,n\}$, representado com $O(\log n)$ bits.

Portanto, cada quadro da pilha consome $O(n+\log n)=O(n)$ bits. O espaço total é

$$
S(n)=O(n^2)+O(n)\cdot O(n)=O(n^2)\text{ bits}.
$$

Como $O(n^2)$ é polinomial no tamanho da entrada, conclui-se que TRON-SOBREVIVÊNCIA pertence a PSPACE. $\square$

### 5.2.2 PSPACE-dificuldade

Nas duas variantes de Tron consideradas, os movimentos são os mesmos até o primeiro bloqueio. O primeiro jogador preso determina tanto o vencedor por sobrevivência quanto se a resposta do problema por pontuação é SIM ou NÃO.

Reduzimos o problema **TRON-PONTUAÇÃO** ao TRON-SOBREVIVÊNCIA. A entrada de TRON-PONTUAÇÃO é formada por um grafo não direcionado $G=(V,E)$ e por vértices iniciais distintos $a,b\in V$. Como na variante por sobrevivência, $A$ e $B$ começam respectivamente em $a$ e $b$, $A$ joga primeiro e um movimento consiste em deslocar o próprio marcador para um vértice adjacente ainda não visitado. Os vértices iniciais contam como visitados e não podem ser reutilizados. Se um jogador não tiver movimento legal, ele permanece em sua posição, enquanto o adversário continua se movendo; a partida termina quando nenhum dos dois puder se mover.

Sejam $s_A$ e $s_B$ os números de vértices visitados por $A$ e $B$, incluindo seus vértices iniciais. A resposta é SIM se $A$ possui uma estratégia que garanta $s_A>s_B$ ao final do jogo, contra todas as respostas de $B$. Empates e vitórias de $B$ correspondem à resposta NÃO.

O resultado conhecido é que TRON-PONTUAÇÃO é PSPACE-completo em grafos não direcionados com posições iniciais dadas (MILTZOW, 2015; MILTZOW, 2011). Em particular,

$$
\mathrm{TQBF}\leq_p\mathrm{TRON\text{-}PONTUAÇÃO}.
$$

Até alguém ficar preso, os dois jogos têm exatamente os mesmos movimentos. A diferença surge somente depois:

- no Tron por sobrevivência, quem fica preso primeiro perde imediatamente;
- no Tron por pontuação, quem fica preso para de jogar, mas o outro continua somando pontos.

A pergunta é: **quem fica preso primeiro já revela quem venceria por pontuação?**

**Lema do primeiro bloqueio.** Considere uma partida de TRON-PONTUAÇÃO e o primeiro turno em que o jogador da vez não possui movimento legal. Esse jogador é denominado o primeiro bloqueado, mesmo que o adversário também não tenha movimentos disponíveis.

1. Se $A$ é o primeiro jogador bloqueado, então a pontuação final satisfaz $s_A\leq s_B$.
2. Se $B$ é o primeiro jogador bloqueado, então a pontuação final satisfaz $s_A>s_B$.

Inicialmente, $s_A=s_B=1$: os dois começam com um ponto, pois seus vértices iniciais já contam como visitados. Enquanto nenhum jogador for bloqueado, os movimentos se alternam, começando por $A$. Portanto, no início de cada turno de $A$, ambos realizaram o mesmo número de movimentos e $s_A=s_B$; no início de cada turno de $B$, $A$ realizou exatamente um movimento a mais e $s_A=s_B+1$.

Se $A$ é bloqueado primeiro, chegou seu turno e ele não tem mais movimento. Vale $s_A=s_B$ nesse instante. A partir daí, $A$ não visita mais nenhum vértice, enquanto a pontuação de $B$ só pode aumentar. Logo, ao final, $s_A\leq s_B$, provando o item (1).

Se $B$ é bloqueado primeiro, chegou seu turno logo depois de uma jogada de $A$. Vale $s_A=s_B+1$. A pontuação de $B$ permanece fixa, enquanto a de $A$ só pode aumentar. Consequentemente, ao final, $s_A>s_B$, provando o item (2).

No Tron por sobrevivência, $A$ vence imediatamente. No jogo por pontuação, $B$ não ganha mais pontos, enquanto $A$ pode continuar aumentando os seus. Assim, a vantagem de $A$ nunca desaparece e, no final, $s_A>s_B$. Logo, se $B$ fica preso primeiro, $A$ vence nos dois critérios.

A situação pode ser resumida pela tabela:

| Quem fica preso primeiro? | Pontuação nesse instante | Resultado por sobrevivência | Resultado final por pontuação |
|---|---|---|---|
| $A$ | $s_A=s_B$ | $A$ perde | $A$ empata no melhor caso e perde nos demais |
| $B$ | $s_A=s_B+1$ | $A$ vence | $A$ vence |

Exibimos, então, uma redução polinomial:

$$
\mathrm{TRON\text{-}PONTUAÇÃO}\leq_p\mathrm{TRON\text{-}SOBREVIVÊNCIA}.
$$

Dada uma instância $\langle G,a,b\rangle$ de TRON-PONTUAÇÃO, a transformação devolve a mesma instância. Seja $N$ o tamanho da entrada em bits:

```text
ALGORITMO ReducaoTronPontuacaoParaSobrevivencia(G, a, b)
    // Pré: G é não direcionado e a, b são vértices distintos de G.
    // Pós: a resposta para A é preservada ao trocar pontuação por sobrevivência.
    retorne (G, a, b)
    // Complexidade: O(N) para copiar a entrada; saída com N bits.
```

A transformação executa em tempo $O(N)$ e produz uma saída com $N$ bits, sendo polinomial. Como cada movimento consome um vértice, toda partida é finita e um primeiro bloqueio necessariamente deve ocorrer. A redução pode ser simplesmente copiar a entrada porque o Lema do primeiro bloqueio mostra que a resposta SIM/NÃO não muda quando trocamos a regra terminal. Os jogos não são idênticos, pois diferem depois do primeiro bloqueio, mas a resposta ao problema de decisão já está determinada nesse instante. Por isso, não se faz necessário acrescentar novos vértices, arestas ou gadgets.

**Prova por ida: pontuação $\Rightarrow$ sobrevivência.** Se $\langle G,a,b\rangle$ é uma instância SIM de TRON-PONTUAÇÃO, então $A$ possui estratégia vencedora por sobrevivência. Seja $\omega$ uma estratégia que garante $s_A>s_B$ no jogo por pontuação. Usamos a mesma estratégia no TRON-SOBREVIVÊNCIA até o primeiro bloqueio. Toda linha de respostas de $B$ no jogo por sobrevivência também é uma linha válida no jogo por pontuação, que admite continuação após o bloqueio. Pelo item (1) do lema, o primeiro bloqueado não pode ser $A$, pois nesse caso nenhuma continuação do jogo por pontuação terminaria com $s_A>s_B$, contradizendo a escolha de $\omega$. Logo, $B$ é o primeiro jogador sem movimento legal e perde imediatamente pela regra da sobrevivência. Assim, $\omega$ é uma estratégia vencedora para $A$ no Tron por sobrevivência, contra todas as respostas de $B$.

**Prova por volta: pontuação $\Leftarrow$ sobrevivência.** Se $A$ possui uma estratégia vencedora por sobrevivência, então $\langle G,a,b\rangle$ é uma instância SIM de TRON-PONTUAÇÃO. Seja $\omega$ uma estratégia vencedora para $A$ no TRON-SOBREVIVÊNCIA. A estratégia por pontuação segue $\omega$ até o primeiro bloqueio e, a partir daí, adota qualquer continuação legal determinística previamente fixada; por exemplo, sempre que $A$ puder se mover, escolhe o vértice livre de menor índice adjacente à sua posição. Contra qualquer linha de respostas de $B$, o primeiro bloqueado não pode ser $A$, pois isso daria a $B$ uma linha de resposta vencedora contra $\omega$ no jogo de sobrevivência. Portanto, $B$ é bloqueado primeiro. Pelo item (2) do lema, toda continuação legal termina com $s_A>s_B$. Logo, essa estratégia garante vitória estrita por pontuação contra todas as respostas de $B$.

**Exemplo.** Considere a posição representada pelo caminho abaixo:

![A se move para o vértice central u e deixa B sem movimentos legais; A vence por sobrevivência e também por pontuação.](tron_exemplo_final.png)

Com $A$ estando em $a$ e $B$ estando em $b$, inicialmente somente $u$ está disponível como destino para ambos. $A$ se move para $u$ e $B$ não tem mais para onde ir, ficando preso primeiro. No Tron por sobrevivência, $A$ vence imediatamente. Na pontuação, $A$ visitou dois vértices e $B$ visitou apenas seu vértice inicial, de modo que $s_A=2>1=s_B$; portanto, $A$ também vence por pontuação.

Considere agora o grafo com apenas os vértices $a$ e $b$ iniciais e nenhuma aresta, novamente com $A$ em $a$ e $B$ em $b$:

![A e B começam sem movimentos legais e com um ponto cada; o resultado por pontuação é empate, portanto resposta NÃO.](tron_exemplo_empate.png)

$A$ já começa preso e os dois têm um ponto. $A$ perde por sobrevivência e apenas empata por pontuação. Como a vitória por pontuação exige desigualdade estrita, o empate também é resposta NÃO.

A cadeia de reduções obtida é:

$$
\mathrm{TQBF}\leq_p\mathrm{TRON\text{-}PONTUAÇÃO}
\leq_p\mathrm{TRON\text{-}SOBREVIVÊNCIA}.
$$

A primeira redução é o resultado de Miltzow, e a segunda é a identidade cuja correção foi demonstrada. Como TQBF é PSPACE-completo, TRON-SOBREVIVÊNCIA é PSPACE-difícil. Miltzow já provou o resultado para o jogo por pontuação; nossa redução mostra que mudar a regra terminal para sobrevivência preserva a resposta SIM/NÃO. A redução não transforma o grafo porque o primeiro bloqueio já determina a resposta ao problema de decisão nos dois jogos.

**Corolário.** TRON-SOBREVIVÊNCIA é PSPACE-completo.

**Demonstração.** A pertinência a PSPACE foi demonstrada na Seção 5.2.1, e a PSPACE-dificuldade foi demonstrada acima. $\square$

### 5.2.3 Gadgets da construção dirigida

Para ilustrar a origem da dificuldade, apresentamos apenas os gadgets essenciais da construção dirigida atribuída por Miltzow a Bodlaender. Dada uma TQBF $\psi$, cada variável $x_i$ é representada por um losango. O jogador dono da variável escolhe um ramo; o adversário percorre um vértice forçado, mantendo a sincronia. Para tornar $x_i$ verdadeira, o jogador atravessa $\neg x_i$, deixando $x_i$ livre.

```text
          u_i
         /   \
      x_i     ¬x_i
         \   /
          w_i
```

Terminadas as atribuições, $A$ percorre uma fila de $k-1$ vértices e $B$ percorre outros $k-1$ vértices de um ciclo de $k$ cláusulas, deixando apenas $c^*$ livre. Cada cláusula tem arcos para seus literais e para um *dummy* sem saída. $A$ entra em $c^*$, $B$ toma o dummy e $A$ só se move se houver um literal verdadeiro livre. Assim, $A$ vence exatamente quando $\psi$ é verdadeira.

**Verificação computacional.** Em `verifica_reducao_dirigida.py`, comparamos a busca exaustiva com o valor da fórmula em 156 instâncias sintáticas com $n=2$ e $k\in\{2,3\}$: 32 verdadeiras e 124 falsas, sem divergências. O teste não cobre $n>2$, toda a classe 3-CNF nem a versão não direcionada.

A versão não direcionada de Miltzow (2012, Teorema 2) adiciona caminhos alongados, uma fila ramificada, um gadget para o dummy e caminhos de reserva, ajustados à pontuação. Não reapresentamos essa análise: a PSPACE-dificuldade segue de TRON-PONTUAÇÃO e do Lema do primeiro bloqueio, que transfere a resposta para o mesmo grafo não direcionado $G'_\psi$.

## 5.3 Busca adversarial

A determinação exata do vencedor pode ser feita por minimax. Utilizamos sua formulação Negamax, com valores interpretados na perspectiva do jogador da vez: $+1$ representa vitória forçada e $-1$, derrota. Como a perspectiva se alterna, o valor retornado por cada filho é negado antes de ser comparado pelo pai.

Para limitar o custo da busca, a profundidade pode ser fixada em $d$ e as folhas não terminais podem ser estimadas por uma função $h(s)\in[-1,1]$. A poda alfa-beta elimina ramos que não podem alterar a decisão na raiz, preservando o valor minimax.

```text
ALGORITMO NegamaxAlfaBeta(s, d, alfa, beta)
    // Pré: s é válida e h(s) pertence a [-1,1].
    // Pós: retorna o valor de s na perspectiva do jogador da vez.
    L <- MovimentosLegais(s)

    if L = vazio:
        return -1                    // O jogador da vez foi eliminado.
    if d = 0:
        return Avaliar(s)            // Folha heurística.

    melhor <- -infinito
    for m in OrdenarMovimentos(s, L):
        filho <- Aplicar(s, m)       // Atualiza vértices, marcador e turno.
        valor <- -NegamaxAlfaBeta(filho, d - 1, -beta, -alfa)
        melhor <- max(melhor, valor)
        alfa <- max(alfa, melhor)

        if alfa >= beta:
            break                    // Poda dos movimentos restantes.

    return melhor
```

A chamada inicial utiliza $\alpha=-2$ e $\beta=2$. Se a profundidade for suficiente para alcançar todos os terminais, a avaliação heurística não é acionada e o resultado é exato.

**[Demonstração manual a inserir]** Provar a correção do minimax e a preservação do valor pela poda alfa-beta.

### 5.3.1 Avaliação por espaço alcançável

Para avaliar uma posição não terminal, calculamos independentemente os vértices disponíveis que cada marcador pode alcançar. Sejam $A_t(s)$ e $A_o(s)$ essas quantidades para o jogador da vez e para o adversário, respectivamente. Definimos

$$
h(s)=\frac{A_t(s)-A_o(s)}{A_t(s)+A_o(s)}.
$$

Valores próximos de $+1$ indicam mais espaço alcançável para o jogador da vez; valores próximos de $-1$ favorecem o adversário. Na implementação, as contagens são feitas por busca em profundidade. No modo de ordenação heurística, priorizamos vitórias imediatas e, em seguida, os movimentos são ordenados por essa avaliação.

A medida é heurística porque as regiões contadas podem se sobrepor e porque o número de vértices alcançáveis não determina a duração de um caminho. Uma região grande pode conter apenas uma rota curta ou permitir que o adversário consuma seu ponto de acesso primeiro.

**[Demonstração manual a inserir]** Apresentar a garantia formal de qualidade da avaliação escolhida ou substituí-la por MCTS/UCT e justificar sua convergência.

## 5.4 Protocolo experimental

O simulador foi validado inicialmente na posição da Seção 5.1.2. As demais instâncias são grafos conexos gerados com sementes fixas, com arestas e posições iniciais registradas nos arquivos CSV. A comparação exata usa ordenação lexicográfica; os experimentos de profundidade e as partidas usam a ordenação heurística.

A avaliação experimental terá três partes. Primeiro, o minimax exato sem poda e o Negamax com alfa-beta serão comparados nas mesmas posições pequenas quanto ao vencedor, ao tempo e ao número de estados visitados. Segundo, sob limites de tempo iguais, será medida a profundidade completamente explorada por cada implementação. Terceiro, a busca com profundidade limitada enfrentará agentes aleatório e guloso em partidas repetidas, com troca das posições iniciais quando aplicável, para medir a taxa de vitória.

Cada execução registrará grafo, posições iniciais, profundidade, ordenação, limite de tempo, semente e resultado. Esses dados permitirão reproduzir os experimentos e construir os gráficos de desempenho.

**Resultados preliminares.** Na comparação exata, foram usados quatro grafos para cada $n\in\{5,6,7,8\}$. As duas implementações retornaram o mesmo valor em todas as posições. A poda reduziu o total de nós visitados de 265 para 216, aproximadamente 18,5%.

![Comparação do número médio de nós visitados pela busca exata com e sem poda alfa-beta.](experimentos/comparacao_poda.svg)

Para medir a profundidade, foram usados dois grafos para cada $n\in\{12,16,20\}$, três repetições por configuração e alternância da ordem de execução das variantes. Registramos apenas a última profundidade totalmente concluída antes do prazo, descartando chamadas interrompidas. A média com poda foi superior em todos os orçamentos: a 0,001 s, foram 1,50 contra 1,28 níveis; a 0,005 s, 3,28 contra 2,56; a 0,02 s, 5,11 contra 3,83; a 0,05 s, 6,94 contra 4,89; e a 0,1 s, 7,61 contra 6,00. As execuções que atingiram o número máximo de movimentos são identificadas nos dados para evitar interpretar saturação como ganho de profundidade. Os tempos dependem do computador e das condições de execução.

![Profundidade média completamente explorada em função do orçamento de tempo, com e sem poda.](experimentos/profundidade_tempo.svg)

Por fim, a busca com profundidade 3 disputou 72 partidas contra cada baseline, alternando os lados A e B. Ela venceu 55 partidas contra o agente aleatório (76,4%) e 47 contra o agente guloso (65,3%). Contra o agente aleatório, as taxas foram 72,2% como A e 80,6% como B; contra o guloso, 66,7% como A e 63,9% como B. Os resultados são apresentados por lado para não confundir desempenho com a vantagem de iniciar, mas continuam sendo evidência apenas preliminar, não uma garantia formal da avaliação heurística.

![Taxa de vitória da busca com profundidade 3 contra os agentes aleatório e guloso.](experimentos/taxas_vitoria.svg)

Os dados, as sementes e o protocolo completo estão em `experimentos/`; `experimentos.py` recria todos os CSVs e as figuras SVG sem dependências externas.

## Referências

- SIPSER, M. **Games, Generalized Geography**. 18.404J — *Theory of Computation*, Lecture 19, MIT OpenCourseWare, 2020. [Notas de aula](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/lecture-notes/).
- GAREY, M. R.; JOHNSON, D. S. **Computers and Intractability: A Guide to the Theory of NP-Completeness**. New York: W. H. Freeman, 1979.
- BODLAENDER, H. L.; KLOKS, A. J. J. **Fast Algorithms for the TRON Game on Trees**. Relatório técnico RUU-CS-90-11, Department of Computer Science, Utrecht University, 1990. [PDF](https://ics-archive.science.uu.nl/research/techreps/repo/CS-1990/1990-11.pdf).
- MILTZOW, T. **Tron, a combinatorial Game on abstract Graphs**. arXiv:1110.3211, 2011; versão publicada em *Fun with Algorithms (FUN 2012)*, LNCS 7288, p. 293–304. [arXiv](https://arxiv.org/abs/1110.3211). [DOI da versão publicada](https://doi.org/10.1007/978-3-642-30347-0_29).
- MILTZOW, T. **Geometric and Combinatorial Problems of Matching and Partitioning in Theoretical Computer Science**. Tese de doutorado, Freie Universität Berlin, 2015. Capítulo 3, especialmente Seção 3.4.1, *Normal Play*. [Link](https://refubium.fu-berlin.de/handle/fub188/6892).

## Apêndice A — Uso de IA na Parte II

**Ferramenta:** OpenCode, modelo Kimi K3.1 Pro (Moonshot AI), em 03–07/12/2026. Os prompts são **resumos editados e consolidados das instruções**, não transcrições literais. O registro será atualizado após a revisão do grupo.

**P1 — Pesquisa**
> Pesquise fontes primárias sobre complexidade e busca adversarial em Tron e jogos de formação de caminhos relacionados ao TNT Run. Distinga vitória por sobrevivência e pontuação, tipos de grafos e posições iniciais. Aponte as condições necessárias para reutilizar cada resultado. Não gere provas ou reduções.

**P2 — Reescrita do artigo**
> Reescreva a Parte II em estilo de artigo científico, com contextualização clara e específica do TNT Run. Explique as camadas, a destruição do piso, a eliminação na última camada e o que a abstração preserva. Use dois jogadores, turnos alternados e vitória apenas por sobrevivência. Continue com regras formais, exemplo decisivo, problema de decisão, busca alfa-beta, heurística e protocolo experimental. Evite generalidades e comparações desnecessárias. Não produza provas, reduções, gadgets ou resultados experimentais.

**P3 — Explicação do exemplo e relação com a literatura**
> Explique o exemplo toy e a noção de estratégia vencedora em linguagem simples e intuitiva. Apresente a pergunta de decisão e relacione o modelo a Geography e Tron, deixando claras as diferenças de movimentação e de critério de vitória. Inclua referências verificáveis. Preserve o texto existente e não produza provas, reduções ou gadgets.

**P4 — Adaptação do exemplo à figura**
> Ajuste o texto do exemplo toy à figura `tron_toy.svg`. O jogador A é representado pelo losango azul e o adversário B pelo círculo vermelho. Preserve as regras e descreva os ramos vencedor e perdedor sem produzir provas, reduções ou gadgets.

**P5 — Transcrição da prova de pertinência a PSPACE**
> Insira no rascunho a prova de pertinência a PSPACE fornecida integralmente pelo autor, preservando seu algoritmo e seus argumentos. Apenas formate o texto em Markdown e padronize a notação matemática; não gere ou complemente a demonstração.

**P6 — Transcrição da prova de PSPACE-dificuldade**
> Insira no rascunho a versão de PSPACE-dificuldade fornecida pelo autor, preservando suas demonstrações, explicações e exemplos. Apenas formate o texto e registre as figuras; não acrescente argumentos à demonstração.

**P7 — Reformulação para Tron por sobrevivência**
> Reescreva a Parte II para estudar TRON-SOBREVIVÊNCIA, removendo a contextualização de TNT Run do corpo do texto. Preserve as demonstrações e o histórico de IA, inclua a Seção 5.2.3 fornecida pelo autor e atualize as referências.

**P8 — Refatoração do simulador**
> Revise e refactor o simulador para manter somente a nomenclatura de Tron e os jogadores A e B, alinhe o exemplo computacional ao caminho v-u-A-w-x-y-B do artigo, atualize a documentação e preserve o comportamento da busca. Execute os testes da lógica e da GUI.

**P9 — Execução dos experimentos**
> Implemente experimentos reproduzíveis para comparar a busca com e sem poda, medir profundidade totalmente concluída sob orçamentos de tempo e calcular taxas de vitória contra baselines. Gere CSVs e figuras SVG, documente o protocolo e registre os resultados no rascunho sem apresentá-los como prova de qualidade.

**P10 — Revisão independente e correções**
> Valide as provas, o simulador, os experimentos, a heurística e a construção dirigida com revisores independentes. Corrija os problemas encontrados, preserve o significado das demonstrações e repita os testes. Refaça a metodologia experimental para registrar lados, repetições, sementes e saturação.

**P11 — Corte de excessos**
> Remova duplicações e conteúdo acessório, preserve os requisitos da especificação e mantenha os experimentos necessários. Condense a apresentação dos gadgets, as explicações repetidas e as referências não utilizadas, sem remover os elementos exigidos para a defesa.

| Tarefa | Prompt | O que a IA gerou | Verificação humana |
|---|---|---|---|
| Pesquisa | P1 | Fontes e distinções entre critérios de vitória. | **Pendente:** ler e conferir as fontes. |
| Reescrita do artigo | P2 | Contextualização, organização e revisão do texto. | **Pendente:** revisar e aprovar a redação final. |
| Modelagem e exemplo | P2 | Regras, problema de decisão e exemplo. | **Pendente:** validar e produzir a figura; o exemplo foi conferido por força bruta. |
| Intuição do exemplo e bibliografia | P3 | Explicação intuitiva, relação com Geography e Tron e referências complementares. | A seção “Relação com outros jogos” foi **rejeitada e removida pelo grupo** para manter o escopo exigido; demais pontos pendentes de revisão. |
| Adaptação da figura | P4 | Texto do exemplo ajustado aos marcadores e aos vértices de `tron_toy.svg`. | **Pendente:** conferir visualmente a figura e validar os dois ramos da partida. |
| Pertinência a PSPACE | P5 | Transcrição e formatação Markdown da demonstração fornecida pelo autor; nenhum argumento novo gerado. | Algoritmo, indução e análise de espaço elaborados pelo autor; **pendente:** revisar a apresentação final. |
| Versão de PSPACE-dificuldade | P6 | Formatação da versão fornecida pelo autor e registro das figuras, sem acrescentar argumentos à demonstração. | Organização, explicações, exemplos e figuras fornecidos pelo autor; **pendente:** revisão final. |
| Reformulação para Tron por sobrevivência | P7 | Nova contextualização, substituição da nomenclatura, inserção da Seção 5.2.3 fornecida pelo autor e ajustes bibliográficos. | O grupo decidiu estudar somente Tron; as demonstrações foram preservadas. O script fornecido pelo grupo foi incluído e executado: 156 fórmulas, nenhuma divergência. **Pendente:** revisão final. |
| Refatoração do simulador | P8 | Renomeação de arquivos, padronização de A/B, alinhamento do exemplo ao artigo e atualização da documentação. | 9 testes da lógica, teste da GUI no Docker e 156 fórmulas verificadas, todos com sucesso. **Pendente:** revisão final pelo grupo. |
| Experimentos | P9 | Orçamento de tempo, aprofundamento iterativo, partidas contra baselines, CSVs, figuras e resultados preliminares. | 11 testes da lógica, build no Docker, 156 fórmulas e todos os experimentos executados com sucesso. **Pendente:** revisar dados e redação final. |
| Validação e correções | P10 | Revisão formal, correção de terminal e deadline, profundidade dos botões, ordenação heurística, novos experimentos e revisão metodológica. | 15 testes da lógica, 156 fórmulas, experimentos refeitos e verificação das fontes; **pendente:** revisão final pelo grupo. |
| Corte de excessos | P11 | Condensação de provas e gadgets, remoção de explicações duplicadas, referências não usadas e comando experimental legado. | Elementos exigidos preservados; **pendente:** revisão final de concisão. |
| Busca e protocolo | P2 | Negamax, avaliação e desenho dos experimentos. | **Pendente:** revisar, implementar e testar. |
| Redução, gadgets e demais provas | — | Nenhuma prova ou resultado inventado. | **Manual obrigatório**, com declaração negativa no trabalho final. |
