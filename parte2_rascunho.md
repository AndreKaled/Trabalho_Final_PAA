# 5 Parte II — TNT Run generalizado: complexidade e busca adversarial

## 5.1 TNT Run e formulação combinatória

O TNT Run é um minigame de Minecraft ambientado em uma arena formada por camadas de blocos. Os blocos pelos quais um jogador passa desaparecem após um breve intervalo, de modo que o piso disponível diminui continuamente. Quando um participante perde o apoio, cai para a camada inferior e prossegue enquanto houver outra superfície que o sustente. Ao cair da última camada, porém, é lançado ao vazio e eliminado. Vence o último jogador que permanece na arena.

Na última camada, a escolha de uma rota tem duas consequências imediatas: os blocos utilizados deixam de oferecer uma passagem de retorno e o espaço restante passa a determinar por quanto tempo o jogador ainda poderá se mover. Como a destruição também afeta os caminhos disponíveis ao adversário, antecipar sua rota pode ser tão importante quanto preservar a própria. A partida termina quando um participante já não encontra piso para continuar.

Neste trabalho, isolamos precisamente essa situação final. Consideramos dois jogadores em uma única camada, representando a última, e substituímos os comandos contínuos do videogame por turnos alternados. Um turno corresponde ao deslocamento para um bloco adjacente. O bloco deixado para trás desaparece, e o bloco recém-ocupado não poderá ser utilizado por outro marcador. Não representamos saltos, colisões físicas, o atraso na destruição dos blocos nem a possibilidade de queda para outra camada. Ambos os jogadores conhecem o estado completo da arena antes de cada decisão.

A arena é descrita por um grafo não direcionado $G=(V,E)$. Cada vértice representa um bloco, e uma aresta indica um deslocamento permitido entre dois blocos. Os marcadores percorrem caminhos próprios, mas compartilham o mesmo conjunto de blocos restantes: uma posição visitada por um jogador torna-se indisponível para os dois. Essa representação conserva a mecânica analisada — caminhos irreversíveis em um território comum que desaparece — sem incorporar aspectos da execução em tempo real que não serão objeto do estudo.

O grafo e as posições iniciais fazem parte da entrada. Assim, o problema não se restringe a uma arena fixa, cujo vencedor poderia ser precomputado, mas abrange famílias de arenas de tamanho arbitrário. A condição de vitória é exclusivamente a sobrevivência: perde o primeiro jogador que, em seu turno, não possui um bloco disponível adjacente. Não há pontuação por distância percorrida nem empate.

## 5.1.1 Regras formais

Sejam $A$ e $B$ os jogadores, com $A$ iniciando a partida. Uma instância contém $G=(V,E)$ e os vértices iniciais distintos $a,b\in V$, ocupados respectivamente por $A$ e $B$. Uma posição é representada por

$$
s=(G,R,p_A,p_B,t),
$$

em que $R\subseteq V$ é o conjunto de blocos disponíveis como destino, $p_A$ e $p_B$ são as posições dos marcadores e $t\in\{A,B\}$ indica o jogador da vez. Inicialmente,

$$
R=V\setminus\{a,b\},\qquad p_A=a,\qquad p_B=b,\qquad t=A.
$$

Os blocos iniciais já são considerados utilizados e, por isso, não pertencem a $R$. Os movimentos legais em $s$ são

$$
L(s)=N_G(p_t)\cap R,
$$

onde $N_G(p_t)$ denota a vizinhança de $p_t$. Ao escolher $v\in L(s)$, o jogador move seu marcador para $v$ e o turno passa ao adversário. A nova configuração satisfaz

$$
R'=R\setminus\{v\},\qquad p'_t=v,\qquad t'=\operatorname{oponente}(t),
$$

enquanto a posição do outro marcador permanece inalterada. O vértice deixado para trás continua fora de $R$, o que impede qualquer retorno.

Se $L(s)=\varnothing$, o jogador da vez é eliminado e o adversário vence. Cada movimento remove exatamente um vértice de $R$; portanto, uma partida a partir de $s$ possui no máximo $|R|$ movimentos. O jogo é finito, determinístico, de informação perfeita e sempre termina com um vencedor.

## 5.1.2 Exemplo de posição

Considere o caminho $v-u-A-w-x-y-B$. O losango azul representa o jogador $A$, que realiza o primeiro movimento, e o círculo vermelho representa o adversário $B$. Os blocos cinza compõem a parte jogável da arena, enquanto os blocos brancos já foram utilizados. As posições iniciais dos dois marcadores também são consideradas utilizadas e, portanto, não podem ser escolhidas como destino.

![Arena do exemplo toy: o losango azul representa o jogador A e o círculo vermelho representa o adversário B.](tnt_toy.svg)

Na figura, os deslocamentos ocorrem somente na vertical e na horizontal; na formulação geral, as adjacências são determinadas pelas arestas de $E$. Inicialmente, $R=\{v,u,w,x,y\}$, e $A$ tem duas alternativas:

- **Ramo perdedor para $A$:** após $A\to u$, $B$ é obrigado a jogar $B\to y$. Em seguida, $A\to v$ e $B\to x$. O jogador $A$ fica sem qualquer bloco disponível adjacente e $B$ vence.
- **Ramo vencedor para $A$:** após $A\to w$, $B$ novamente só pode jogar $B\to y$. Agora, entretanto, $A$ responde $w\to x$. Como $x$ era o único movimento legal restante para $B$, o adversário fica sem jogada e $A$ vence.

Assim, a escolha inicial $A\to w$ é decisiva: permite que $A$ consuma o último bloco acessível a $B$, enquanto a alternativa em direção a $u$ conduz ao próprio isolamento.

**Figura para a versão final:** utilizar `tnt_toy.svg` como referência para a figura em TikZ, destacando a sequência vencedora $A\to w\to x$ e as respostas obrigatórias de $B$.

Esse exemplo mostra que não basta contar quantos blocos ainda existem. Também é preciso observar quais blocos cada jogador consegue alcançar e quem conseguirá utilizar primeiro uma passagem importante. A jogada vencedora não é a que simplesmente produz o maior caminho, mas a que deixa o adversário sem movimento.

## 5.1.3 Estratégia vencedora e problema de decisão

Uma estratégia especifica o movimento escolhido em cada posição em que um jogador deve agir. Ela é vencedora se garantir a eliminação do adversário para todas as sequências de respostas possíveis. Em outras palavras, uma posição é vencedora para o jogador da vez quando existe um movimento que a transforma em uma posição perdedora para o outro jogador.

**TNT-RUN-SOBREVIVÊNCIA**

**Entrada:** um grafo não direcionado $G=(V,E)$ e vértices iniciais distintos $a,b\in V$.  
**Pergunta:** $A$ possui estratégia vencedora a partir de $(G,V\setminus\{a,b\},a,b,A)$?

Durante a busca, a mesma pergunta é aplicada a posições intermediárias arbitrárias $(G,R,p_A,p_B,t)$, sempre sob a perspectiva do jogador da vez.

## 5.2 Complexidade computacional

A convenção adotada é a de jogo normal: o primeiro jogador incapaz de mover perde. Ela difere da formulação de Miltzow (2011), na qual os dois caminhos são completados e a quantidade de vértices percorridos determina o resultado. Apesar dessa diferença, a paridade dos turnos permite relacionar as duas condições de vitória: no primeiro bloqueio, o jogador da vez já determina se $A$ poderá terminar com uma pontuação estritamente maior. Esse argumento é formalizado na Seção 5.2.2 e possibilita empregar o resultado de PSPACE-completude para grafos não direcionados com posições iniciais dadas (MILTZOW, 2015, Teorema 3.20) sem confundir as duas regras terminais.

### 5.2.1 Pertinência a PSPACE

**Teorema.** TNT-RUN-SOBREVIVÊNCIA pertence a PSPACE.

**Demonstração.** Para provar que TNT-RUN-SOBREVIVÊNCIA pertence a PSPACE, exibimos um algoritmo determinístico recursivo $\operatorname{VENCE}(s)$, baseado em busca em profundidade com *backtracking*, que decide se o jogador da vez possui uma estratégia vencedora a partir de uma posição $s=(G,R,p_A,p_B,t)$, utilizando uma quantidade polinomial de memória, em bits, em relação ao tamanho da entrada.

Seja $n=|V|$ o número de vértices do grafo $G=(V,E)$, rotulados de $1$ a $n$. Assumimos que a instância $\langle G,a,b\rangle$ é codificada por meio da matriz de adjacência $M$ de $G$, ocupando $n^2$ bits, seguida pelos índices binários dos vértices iniciais $a$ e $b$, cada um ocupando $O(\log n)$ bits. Assim, o tamanho total da entrada é $O(n^2)$ bits.

Definimos uma função recursiva $\operatorname{VENCE}(s)$, que recebe uma posição válida $s=(G,R,p_A,p_B,t)$ e gera os movimentos legais $L(s)=N_G(p_t)\cap R$ sob demanda, ao percorrer os vértices de $1$ a $n$:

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

**Correção por indução forte em $|R|$.** Provamos por indução forte sobre o número de blocos disponíveis $r=|R|$ que, para toda posição válida $s=(G,R,p_A,p_B,t)$ com $|R|=r$, $\operatorname{VENCE}(s)$ retorna VERDADEIRO se, e somente se, o jogador da vez $t$ possui uma estratégia vencedora a partir de $s$.

**Caso base ($r=0$).** Quando $|R|=0$, temos $R=\varnothing$, o que implica $L(s)=N_G(p_t)\cap R=\varnothing$. Pela regra do jogo, o jogador $t$ não possui movimentos legais e perde imediatamente, não havendo estratégia vencedora. No algoritmo, a condição $v\in R$ é falsa para todo $v\in\{1,\ldots,n\}$; nenhuma chamada recursiva ocorre e o procedimento retorna FALSO, conforme esperado.

**Hipótese de indução.** Seja $k\geq 1$ um inteiro. Suponha que, para toda posição válida $s'$ com $|R'|<k$ blocos disponíveis, $\operatorname{VENCE}(s')$ retorna VERDADEIRO se, e somente se, o jogador da vez em $s'$ possui uma estratégia vencedora.

**Passo indutivo ($r=k$).** Considere uma posição válida $s=(G,R,p_A,p_B,t)$ com $|R|=k$.

Caso $L(s)=\varnothing$, mesmo com $|R|=k>0$, o jogador $t$ não possui vizinhos disponíveis em $R$ e é eliminado. No algoritmo, o teste da linha 2 falha para todo $v$, não há chamadas recursivas e retorna-se FALSO.

Caso $L(s)\neq\varnothing$, para cada movimento legal $v\in L(s)$, a posição sucessora $s'$ possui $R'=R\setminus\{v\}$, de modo que $|R'|=k-1<k$. Pela hipótese de indução, $\operatorname{VENCE}(s')$ decide corretamente se $\operatorname{oponente}(t)$ possui estratégia vencedora a partir de $s'$. Provamos as duas direções da equivalência.

**($\Rightarrow$) Se $t$ possui estratégia vencedora em $s$, então $\operatorname{VENCE}(s)$ retorna VERDADEIRO.** Pela definição de estratégia vencedora, existe ao menos um movimento legal $v^*\in L(s)$ que conduz a uma posição $s^*$ na qual $\operatorname{oponente}(t)$ não possui estratégia vencedora. Como $|R^*|=k-1$, a hipótese de indução garante que $\operatorname{VENCE}(s^*)$ retorna FALSO e, portanto, $\neg\operatorname{VENCE}(s^*)$ é verdadeiro. Ao percorrer $v$ de $1$ a $n$, o laço alcança $v^*$, ou algum outro movimento vencedor anterior, e retorna VERDADEIRO.

**($\Leftarrow$) Se $\operatorname{VENCE}(s)$ retorna VERDADEIRO, então $t$ possui estratégia vencedora em $s$.** Se $\operatorname{VENCE}(s)$ retorna VERDADEIRO, a execução necessariamente encontrou algum $v\in L(s)$ para o qual a chamada recursiva retornou FALSO. Como $|R'|=k-1$, a hipótese de indução assegura que $\operatorname{oponente}(t)$ não possui estratégia vencedora a partir de $s'$. Como o jogo é finito, determinístico e de informação perfeita, escolher $v$ força a vitória de $t$, constituindo uma estratégia vencedora a partir de $s$.

Logo, por indução forte, $\operatorname{VENCE}(s_0)$ decide corretamente TNT-RUN-SOBREVIVÊNCIA.

**Análise de complexidade de espaço em bits.** Como o algoritmo realiza uma busca em profundidade e reutiliza a memória de trabalho após o retrocesso de cada ramo explorado, o espaço total utilizado é limitado pelo espaço da entrada somado ao produto entre a profundidade máxima da pilha de recursão e o espaço ocupado por um único quadro de ativação.

- **Matriz de adjacência $M$:** mantida apenas para leitura durante toda a execução, ocupando $O(n^2)$ bits.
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

Como $O(n^2)$ é polinomial no tamanho da entrada, conclui-se que TNT-RUN-SOBREVIVÊNCIA pertence a PSPACE. $\square$

### 5.2.2 PSPACE-dificuldade

Nos dois jogos, Tron e TNT Run, tudo é igual até alguém ficar preso: o primeiro jogador preso já determina tanto o vencedor por sobrevivência quanto o resultado final por pontuação.

Reduzimos o problema **TRON-PONTUAÇÃO** ao TNT-RUN-SOBREVIVÊNCIA. A entrada de TRON-PONTUAÇÃO é formada por um grafo não direcionado $G=(V,E)$ e por vértices iniciais distintos $a,b\in V$. Como no TNT Run, $A$ e $B$ começam respectivamente em $a$ e $b$, $A$ joga primeiro e um movimento consiste em deslocar o próprio marcador para um vértice adjacente ainda não visitado. Os vértices iniciais contam como visitados e não podem ser reutilizados. Se um jogador não tiver movimento legal, ele permanece em sua posição, enquanto o adversário pode continuar se movendo; a partida termina quando nenhum dos dois puder se mover.

Sejam $s_A$ e $s_B$ os números de vértices visitados por $A$ e $B$, incluindo seus vértices iniciais. A resposta é SIM se $A$ possui uma estratégia que garanta $s_A>s_B$ ao final do jogo, contra todas as respostas de $B$. Empates e vitórias de $B$ correspondem à resposta NÃO.

O resultado conhecido é que TRON-PONTUAÇÃO é PSPACE-completo em grafos não direcionados com posições iniciais dadas (MILTZOW, 2015; MILTZOW, 2011). Em particular,

$$
\mathrm{TQBF}\leq_p\mathrm{TRON\text{-}PONTUAÇÃO}.
$$

Até alguém ficar preso, os dois jogos têm exatamente os mesmos movimentos. A diferença surge somente depois:

- no TNT Run, quem fica preso primeiro perde imediatamente;
- no Tron por pontuação, quem fica preso para de jogar, mas o outro continua somando pontos.

A pergunta é: **quem fica preso primeiro já revela quem venceria por pontuação?**

**Lema do primeiro bloqueio.** Considere uma partida de TRON-PONTUAÇÃO e o primeiro momento em que um jogador não possui movimento legal.

1. Se $A$ é o primeiro jogador bloqueado, então a pontuação final satisfaz $s_A\leq s_B$.
2. Se $B$ é o primeiro jogador bloqueado, então a pontuação final satisfaz $s_A>s_B$.

Inicialmente, $s_A=s_B=1$: os dois começam com um ponto, pois seus vértices iniciais já contam como visitados. Enquanto nenhum jogador for bloqueado, os movimentos se alternam, começando por $A$. Portanto, no início de cada turno de $A$, ambos realizaram o mesmo número de movimentos e $s_A=s_B$; no início de cada turno de $B$, $A$ realizou exatamente um movimento a mais e $s_A=s_B+1$.

Se $A$ é bloqueado primeiro, chegou seu turno e ele não tem mais movimento. Vale $s_A=s_B$ nesse instante. A partir daí, $A$ não visita mais nenhum vértice, enquanto a pontuação de $B$ só pode aumentar. Logo, ao final, $s_A\leq s_B$, provando o item (1).

Se $B$ é bloqueado primeiro, chegou seu turno logo depois de uma jogada de $A$. Vale $s_A=s_B+1$. A pontuação de $B$ permanece fixa, enquanto a de $A$ só pode aumentar. Consequentemente, ao final, $s_A>s_B$, provando o item (2).

No TNT Run, $A$ vence imediatamente. No jogo por pontuação, $B$ não ganha mais pontos, enquanto $A$ pode continuar aumentando os seus. Assim, a vantagem de $A$ nunca desaparece e, no final, $s_A>s_B$. Logo, se $B$ fica preso primeiro, $A$ vence nos dois critérios.

A situação pode ser resumida pela tabela:

| Quem fica preso primeiro? | Pontuação nesse instante | Resultado por sobrevivência | Resultado final por pontuação |
|---|---|---|---|
| $A$ | $s_A=s_B$ | $A$ perde | $A$ empata no melhor caso e perde nos demais |
| $B$ | $s_A=s_B+1$ | $A$ vence | $A$ vence |

Exibimos, então, uma redução polinomial:

$$
\mathrm{TRON\text{-}PONTUAÇÃO}\leq_p\mathrm{TNT\text{-}RUN\text{-}SOBREVIVÊNCIA}.
$$

Dada uma instância $\langle G,a,b\rangle$ de TRON-PONTUAÇÃO, a transformação devolve a mesma instância. Seja $N$ o tamanho da entrada em bits:

```text
ALGORITMO ReducaoTronPontuacaoParaSobrevivencia(G, a, b)
    // Pré: G é não direcionado e a, b são vértices distintos de G.
    // Pós: a resposta para A é preservada ao trocar pontuação por sobrevivência.
    retorne (G, a, b)
    // Complexidade: O(N) para copiar a entrada; saída com N bits.
```

A transformação executa em tempo $O(N)$ e produz uma saída com $N$ bits, sendo polinomial. Como cada movimento consome um vértice, toda partida é finita e um primeiro bloqueio necessariamente deve ocorrer. A redução pode ser simplesmente copiar a entrada porque o Lema do primeiro bloqueio mostra que a resposta estratégica não muda quando trocamos a regra terminal. Os jogos não são idênticos, pois diferem depois do primeiro bloqueio, mas neste instante o resultado já está decidido nos dois critérios. Por isso, não se faz necessário acrescentar novos vértices, arestas ou gadgets.

**Prova por ida: pontuação $\Rightarrow$ sobrevivência.** Se $\langle G,a,b\rangle$ é uma instância SIM de TRON-PONTUAÇÃO, então $A$ possui estratégia vencedora por sobrevivência. Seja $\omega$ uma estratégia que garante $s_A>s_B$ no jogo por pontuação. Usando a mesma estratégia no TNT-RUN-SOBREVIVÊNCIA até o primeiro bloqueio, pelo item (1) do lema, o primeiro bloqueado não pode ser $A$, pois nesse caso nenhuma continuação do jogo por pontuação terminaria com $s_A>s_B$, contradizendo a escolha de $\omega$. Logo, $B$ é o primeiro jogador sem movimento legal e perde imediatamente pela regra da sobrevivência. Assim, $\omega$ é uma estratégia vencedora para $A$ no TNT Run.

De outras palavras, suponha que $A$ tenha uma estratégia que garanta $s_A>s_B$. Essa estratégia não pode permitir que $A$ fique preso primeiro, pois, pela tabela, isso resultaria em empate ou derrota por pontuação. Portanto, ela obriga $B$ a ficar preso primeiro. Quando isso acontece no TNT Run, $A$ vence imediatamente. Uma estratégia que sempre vence por pontuação também sempre sobrevive.

**Prova por volta: pontuação $\Leftarrow$ sobrevivência.** Se $A$ possui uma estratégia vencedora por sobrevivência, então $\langle G,a,b\rangle$ é uma instância SIM de TRON-PONTUAÇÃO. Seja $\omega$ uma estratégia vencedora para $A$ no TNT-RUN-SOBREVIVÊNCIA. A estratégia por pontuação segue $\omega$ até o primeiro bloqueio e, a partir daí, adota qualquer continuação legal determinística previamente fixada; por exemplo, sempre que $A$ puder se mover, escolhe o vértice livre de menor índice adjacente à sua posição. O primeiro bloqueado não pode ser $A$, pois isso daria a $B$ uma linha de resposta vencedora contra $\omega$ no jogo de sobrevivência. Portanto, $B$ é bloqueado primeiro. Pelo item (2) do lema, toda continuação legal termina com $s_A>s_B$. Logo, essa estratégia garante vitória estrita por pontuação.

De outras palavras, suponha que $A$ tenha uma estratégia vencedora no TNT Run. Essa estratégia precisa obrigar $B$ a ficar preso primeiro. Mas, pela tabela, quando $B$ fica preso primeiro, $A$ já está um ponto à frente de $B$. No jogo por pontuação, basta $A$ continuar fazendo qualquer movimento legal restante: $B$ nunca mais recupera essa diferença. Logo, a mesma estratégia, completada de qualquer forma determinística depois do bloqueio, também garante vitória por pontuação. Uma estratégia que sempre sobrevive também termina com mais pontos.

**Exemplo.** Considere o caminho abaixo, que representa um instante no jogo TNT Run:

![A se move para o vértice central u e deixa B sem movimentos legais; A vence por sobrevivência e também por pontuação.](tnt_run_exemplo_final.png)

Com $A$ estando em $a$ e $B$ estando em $b$, inicialmente somente $u$ está disponível como destino para ambos. $A$ se move para $u$ e $B$ não tem mais para onde ir, ficando preso primeiro. No TNT Run, $A$ vence imediatamente. Na pontuação, $A$ visitou dois vértices e $B$ visitou apenas seu vértice inicial, de modo que $s_A=2>1=s_B$; portanto, $A$ também vence por pontuação.

Considere agora o grafo com apenas os vértices $a$ e $b$ iniciais e nenhuma aresta, novamente com $A$ em $a$ e $B$ em $b$:

![A e B começam sem movimentos legais e com um ponto cada; o resultado por pontuação é empate, portanto resposta NÃO.](tnt_run_exemplo_empate.png)

$A$ já começa preso e os dois têm um ponto. $A$ perde por sobrevivência e apenas empata por pontuação. Como a vitória por pontuação exige desigualdade estrita, o empate também é resposta NÃO.

A cadeia de reduções obtida é:

$$
\mathrm{TQBF}\leq_p\mathrm{TRON\text{-}PONTUAÇÃO}
\leq_p\mathrm{TNT\text{-}RUN\text{-}SOBREVIVÊNCIA}.
$$

A primeira redução é o resultado de Miltzow, e a segunda é a identidade cuja correção foi demonstrada. Como TQBF é PSPACE-completo, TNT-RUN-SOBREVIVÊNCIA é PSPACE-difícil. Miltzow já provou o resultado para o jogo por pontuação; nossa redução mostra que mudar a regra terminal para sobrevivência preserva a resposta. A redução não transforma o grafo porque quem fica preso primeiro já determina o resultado nos dois jogos.

**Corolário.** TNT-RUN-SOBREVIVÊNCIA é PSPACE-completo.

**Demonstração.** A pertinência a PSPACE foi demonstrada na Seção 5.2.1, e a PSPACE-dificuldade foi demonstrada acima. $\square$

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
        filho <- Aplicar(s, m)       // Atualiza blocos, marcador e turno.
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

Para avaliar uma posição não terminal, calculamos independentemente os blocos disponíveis que cada marcador pode alcançar. Sejam $A_t(s)$ e $A_o(s)$ essas quantidades para o jogador da vez e para o adversário, respectivamente. Definimos

$$
h(s)=\frac{A_t(s)-A_o(s)}{A_t(s)+A_o(s)}.
$$

Valores próximos de $+1$ indicam mais espaço alcançável para o jogador da vez; valores próximos de $-1$ favorecem o adversário. As contagens são feitas por buscas em largura e também servem para ordenar os movimentos após a priorização de vitórias imediatas.

A medida é heurística porque as regiões contadas podem se sobrepor e porque o número de vértices alcançáveis não determina a duração de um caminho. Uma região grande pode conter apenas uma rota curta ou permitir que o adversário consuma seu ponto de acesso primeiro.

**[Demonstração manual a inserir]** Apresentar a garantia formal de qualidade da avaliação escolhida ou substituí-la por MCTS/UCT e justificar sua convergência.

## 5.4 Protocolo experimental

O simulador será validado inicialmente na posição da Seção 5.1.2. As demais instâncias incluirão caminhos, ciclos, árvores e grafos conexos gerados com sementes fixas, com posições iniciais registradas.

A avaliação experimental terá três partes. Primeiro, o minimax exato sem poda e o Negamax com alfa-beta serão comparados nas mesmas posições pequenas quanto ao vencedor, ao tempo e ao número de estados visitados. Segundo, sob limites de tempo iguais, será medida a profundidade completamente explorada por cada implementação. Terceiro, a busca com profundidade limitada enfrentará agentes aleatório e guloso em partidas repetidas, com troca das posições iniciais quando aplicável, para medir a taxa de vitória.

Cada execução registrará grafo, posições iniciais, profundidade, ordenação, limite de tempo, semente e resultado. Esses dados permitirão reproduzir os experimentos e construir os gráficos de desempenho.

**[Resultados a inserir]** Tabelas, gráficos e análise das posições em que a avaliação por espaço alcançável produz decisões incorretas.

## Referências

- SCHAEFER, T. J. **On the Complexity of Some Two-Person Perfect-Information Games**. *Journal of Computer and System Sciences*, v. 16, n. 2, p. 185–225, 1978. [DOI](https://doi.org/10.1016/0022-0000(78)90045-4).
- SIPSER, M. **Games, Generalized Geography**. 18.404J — *Theory of Computation*, Lecture 19, MIT OpenCourseWare, 2020. [Notas de aula](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/lecture-notes/).
- BODLAENDER, H. L. **Complexity of path-forming games**. *Theoretical Computer Science*, v. 110, n. 1, p. 215–245, 1993. [DOI](https://doi.org/10.1016/0304-3975%2893%2990357-Y).
- MILTZOW, T. **Tron, a combinatorial Game on abstract Graphs**. arXiv:1110.3211, 2011; versão publicada em *Fun with Algorithms (FUN 2012)*, LNCS 7288, p. 293–304. [arXiv](https://arxiv.org/abs/1110.3211). [DOI da versão publicada](https://doi.org/10.1007/978-3-642-30347-0_29).
- MILTZOW, T. **Geometric and Combinatorial Problems of Matching and Partitioning in Theoretical Computer Science**. Tese de doutorado, Freie Universität Berlin, 2015. Capítulo 3, especialmente Seção 3.4.1, *Normal Play*. [Link](https://refubium.fu-berlin.de/handle/fub188/6892).
- PARNES, M. **Variations of the Combinatorial Game Tron**. Dissertação de mestrado, Montclair State University, 2013. [Link](https://digitalcommons.montclair.edu/etd/945).
- DEN TEULING, N. G. P.; WINANDS, M. H. M. **Monte-Carlo Tree Search for the Simultaneous Move Game Tron**. Computer Games Workshop, 2012. [Link](https://dke.maastrichtuniversity.nl/m.winands/documents/Tronpaper.pdf).
- DESPICAL. **TNT Run**: documentação de uma implementação do minigame. [Repositório](https://github.com/Despical/TNTRun).

## Apêndice A — Uso de IA na Parte II

**Ferramenta:** OpenCode, modelo Kimi K3.1 Pro (Moonshot AI), em 03–05/12/2026. Os prompts são **resumos editados e consolidados das instruções**, não transcrições literais. O registro será atualizado após a revisão do grupo.

**P1 — Pesquisa**
> Pesquise fontes primárias sobre complexidade e busca adversarial em Tron e jogos de formação de caminhos relacionados ao TNT Run. Distinga vitória por sobrevivência e pontuação, tipos de grafos e posições iniciais. Aponte as condições necessárias para reutilizar cada resultado. Não gere provas ou reduções.

**P2 — Reescrita do artigo**
> Reescreva a Parte II em estilo de artigo científico, com contextualização clara e específica do TNT Run. Explique as camadas, a destruição do piso, a eliminação na última camada e o que a abstração preserva. Use dois jogadores, turnos alternados e vitória apenas por sobrevivência. Continue com regras formais, exemplo decisivo, problema de decisão, busca alfa-beta, heurística e protocolo experimental. Evite generalidades e comparações desnecessárias. Não produza provas, reduções, gadgets ou resultados experimentais.

**P3 — Explicação do exemplo e relação com a literatura**
> Explique o exemplo toy e a noção de estratégia vencedora em linguagem simples e intuitiva. Apresente a pergunta de decisão e relacione o modelo a Geography e Tron, deixando claras as diferenças de movimentação e de critério de vitória. Inclua referências verificáveis. Preserve o texto existente e não produza provas, reduções ou gadgets.

**P4 — Adaptação do exemplo à figura**
> Ajuste o texto do exemplo toy à figura `tnt_toy.svg`. O jogador A é representado pelo losango azul e o adversário B pelo círculo vermelho. Preserve as regras e descreva os ramos vencedor e perdedor sem produzir provas, reduções ou gadgets.

**P5 — Transcrição da prova de pertinência a PSPACE**
> Insira no rascunho a prova de pertinência a PSPACE fornecida integralmente pelo autor, preservando seu algoritmo e seus argumentos. Apenas formate o texto em Markdown e padronize a notação matemática; não gere ou complemente a demonstração.


| Tarefa | Prompt | O que a IA gerou | Verificação humana |
|---|---|---|---|
| Pesquisa | P1 | Fontes e distinções entre critérios de vitória. | **Pendente:** ler e conferir as fontes. |
| Reescrita do artigo | P2 | Contextualização, organização e revisão do texto. | **Pendente:** revisar e aprovar a redação final. |
| Modelagem e exemplo | P2 | Regras, problema de decisão e exemplo. | **Pendente:** validar e produzir a figura; o exemplo foi conferido por força bruta. |
| Intuição do exemplo e bibliografia | P3 | Explicação intuitiva, relação com Geography e Tron e referências complementares. | A seção “Relação com outros jogos” foi **rejeitada e removida pelo grupo** para manter o escopo exigido; demais pontos pendentes de revisão. |
| Adaptação da figura | P4 | Texto do exemplo ajustado aos marcadores e aos vértices de `tnt_toy.svg`. | **Pendente:** conferir visualmente a figura e validar os dois ramos da partida. |
| Pertinência a PSPACE | P5 | Transcrição e formatação Markdown da demonstração fornecida pelo autor; nenhum argumento novo gerado. | Algoritmo, indução e análise de espaço elaborados pelo autor; **pendente:** revisar a apresentação final. |
| Versão de PSPACE-dificuldade | P6 | Formatação da versão fornecida pelo autor e registro das figuras, sem acrescentar argumentos à demonstração. | Organização, explicações, exemplos e figuras fornecidos pelo autor; **pendente:** revisão final. |
| Busca e protocolo | P2 | Negamax, avaliação e desenho dos experimentos. | **Pendente:** revisar, implementar e testar. |
| Redução, gadgets e demais provas | — | Nenhuma prova ou resultado inventado. | **Manual obrigatório**, com declaração negativa no trabalho final. |
