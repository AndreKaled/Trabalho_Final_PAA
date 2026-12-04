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

Considere o caminho $A-u-x-B-v-w-c$, no qual os marcadores são $x$ e $c$, com $x$ iniciando. Os vértices $A$ e $B$ são apenas nomes de pontos do grafo. Na representação abaixo, `*` indica um bloco disponível e `#`, um espaço indisponível ou já utilizado. Na figura, os deslocamentos ocorrem somente na vertical e na horizontal; na formulação geral, as adjacências são determinadas pelas arestas de $E$:

```text
###c#
###*#
#A#*#
#*xB#
#####
```

As conexões jogáveis formam a sequência $A-u-x-B-v-w-c$; os demais quadrados não pertencem a esse caminho. Inicialmente, $R=\{A,u,B,v,w\}$, e $x$ tem duas alternativas:

- **Ramo perdedor para $x$:** após $x\to u$, $c$ é obrigado a jogar $c\to w$. Em seguida, $x\to A$ e $c\to v$. O marcador $x$ fica sem qualquer bloco disponível adjacente e $c$ vence.
- **Ramo vencedor para $x$:** após $x\to B$, $c$ novamente só pode jogar $c\to w$. Agora, entretanto, $x$ responde $B\to v$. Como $v$ era o único movimento legal restante para $c$, o adversário fica sem jogada e $x$ vence.

Assim, a escolha inicial $x\to B$ é decisiva: permite que $x$ consuma o último bloco acessível a $c$, enquanto a alternativa em direção a $A$ conduz ao próprio isolamento.

**Figura para a versão final:** representar a mesma arena em TikZ, destacando a sequência vencedora $x\to B\to v$ e as respostas obrigatórias de $c$.

Esse exemplo mostra que não basta contar quantos blocos ainda existem. Também é preciso observar quais blocos cada jogador consegue alcançar e quem conseguirá utilizar primeiro uma passagem importante. A jogada vencedora não é a que simplesmente produz o maior caminho, mas a que deixa o adversário sem movimento.

## 5.1.3 Estratégia vencedora e problema de decisão

Uma estratégia especifica o movimento escolhido em cada posição em que um jogador deve agir. Ela é vencedora se garantir a eliminação do adversário para todas as sequências de respostas possíveis. Em outras palavras, uma posição é vencedora para o jogador da vez quando existe um movimento que a transforma em uma posição perdedora para o outro jogador.

**TNT-RUN-SOBREVIVÊNCIA**

**Entrada:** um grafo não direcionado $G=(V,E)$ e vértices iniciais distintos $a,b\in V$.  
**Pergunta:** $A$ possui estratégia vencedora a partir de $(G,V\setminus\{a,b\},a,b,A)$?

Durante a busca, a mesma pergunta é aplicada a posições intermediárias arbitrárias $(G,R,p_A,p_B,t)$, sempre sob a perspectiva do jogador da vez.

## 5.1.4 Relação com outros jogos

Esse modelo se aproxima de outros jogos estudados em grafos. No *Generalized Geography*, os jogadores movimentam um único marcador e não podem revisitar determinados elementos do grafo (SCHAEFER, 1978; SIPSER, 2020). No TNT Run modelado neste trabalho, existem dois marcadores, e cada jogador se desloca a partir da última posição ocupada por ele. Assim, apesar da semelhança com o consumo progressivo do tabuleiro, o *Geography* não deve ser tratado como o mesmo jogo.

O modelo também se aproxima do Tron combinatório, no qual dois jogadores formam caminhos sem reutilizar vértices (BODLAENDER, 1993; MILTZOW, 2011). Entretanto, adotamos aqui exclusivamente a vitória por sobrevivência: perde o primeiro jogador que não consegue se mover. Não utilizamos a contagem de vértices percorridos como critério de pontuação. Essa diferença é importante porque os resultados conhecidos para uma variante não podem ser transferidos automaticamente para a outra.

Versões computacionais de Tron também usam a sobrevivência como objetivo e motivam heurísticas baseadas no espaço livre alcançável. Contudo, essas versões costumam empregar grades e movimentos simultâneos, enquanto nosso modelo utiliza grafos arbitrários e turnos alternados (DEN TEULING; WINANDS, 2012).

## 5.2 Complexidade computacional

A convenção adotada é a de jogo normal: o primeiro jogador incapaz de mover perde. Ela difere da formulação de Miltzow (2011), na qual os dois caminhos são completados e a quantidade de vértices percorridos determina o resultado. Por essa razão, a análise da redução deve usar diretamente a condição de eliminação definida neste artigo; a Seção 3.4.1 da dissertação de Miltzow (2015), dedicada ao jogo normal, é a referência pertinente para a comparação.

### 5.2.1 Pertinência a PSPACE

**[Demonstração manual a inserir]** Apresentar a busca em profundidade com retrocesso e provar que o espaço necessário é polinomial no tamanho da entrada em bits, considerando a representação do estado e a profundidade máxima da recursão.

### 5.2.2 PSPACE-dificuldade

**[Demonstração manual a inserir]** Para um problema PSPACE-completo $Y$, construir $Y\leq_p\text{TNT-RUN-SOBREVIVÊNCIA}$, apresentar os gadgets próprios e o pseudocódigo da transformação, analisar seu tempo e tamanho e provar as duas direções da equivalência, preservando a vitória exclusivamente por sobrevivência.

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

**Ferramenta:** OpenCode, modelo Kimi K3.1 Pro (Moonshot AI), em 03–04/12/2026. Os prompts são **resumos editados e consolidados das instruções**, não transcrições literais. O registro será atualizado após a revisão do grupo.

**P1 — Pesquisa**
> Pesquise fontes primárias sobre complexidade e busca adversarial em Tron e jogos de formação de caminhos relacionados ao TNT Run. Distinga vitória por sobrevivência e pontuação, tipos de grafos e posições iniciais. Aponte as condições necessárias para reutilizar cada resultado. Não gere provas ou reduções.

**P2 — Reescrita do artigo**
> Reescreva a Parte II em estilo de artigo científico, com contextualização clara e específica do TNT Run. Explique as camadas, a destruição do piso, a eliminação na última camada e o que a abstração preserva. Use dois jogadores, turnos alternados e vitória apenas por sobrevivência. Continue com regras formais, exemplo decisivo, problema de decisão, busca alfa-beta, heurística e protocolo experimental. Evite generalidades e comparações desnecessárias. Não produza provas, reduções, gadgets ou resultados experimentais.

**P3 — Explicação do exemplo e relação com a literatura**
> Explique o exemplo toy e a noção de estratégia vencedora em linguagem simples e intuitiva. Apresente a pergunta de decisão e relacione o modelo a Geography e Tron, deixando claras as diferenças de movimentação e de critério de vitória. Inclua referências verificáveis. Preserve o texto existente e não produza provas, reduções ou gadgets.

| Tarefa | Prompt | O que a IA gerou | Verificação humana |
|---|---|---|---|
| Pesquisa | P1 | Fontes e distinções entre critérios de vitória. | **Pendente:** ler e conferir as fontes. |
| Reescrita do artigo | P2 | Contextualização, organização e revisão do texto. | **Pendente:** revisar e aprovar a redação final. |
| Modelagem e exemplo | P2 | Regras, problema de decisão e exemplo. | **Pendente:** validar e produzir a figura; o exemplo foi conferido por força bruta. |
| Intuição do exemplo e bibliografia | P3 | Explicação intuitiva, relação com Geography e Tron e referências complementares. | **Pendente:** revisar a redação e ler as fontes citadas. |
| Busca e protocolo | P2 | Negamax, avaliação e desenho dos experimentos. | **Pendente:** revisar, implementar e testar. |
| Redução, gadgets e provas | — | Nenhuma prova ou resultado inventado. | **Manual obrigatório**, com declaração negativa no trabalho final. |

**Declaração negativa — usar apenas se corresponder à conduta do grupo:**
> Declaramos que não utilizamos IA para a redução, os gadgets, as provas de PSPACE, correção ou qualidade. O raciocínio e a redação dessas etapas são próprios; o uso de IA ficou restrito às tarefas da tabela e foi revisado pelo grupo.
