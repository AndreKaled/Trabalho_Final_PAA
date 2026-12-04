Tema: De Problemas Reais a Problemas Complexos/Difíceis: Modelagem, NP-Completude e Além

** Trabalho em grupo (MÁXIMO 5)
** Deadline 09/12/2026 (defesa 10/12/2026)


Objetivo geral:
O aluno deve demonstrar domínio completo da cadeia metodológica vista em sala — **(a) modelagem de um problema real como problema de decisão clássico; (b) prova de pertinência a NP via verificador; (c) prova de NP-dificuldade via redução polinomial com as duas direções; (d) projeto de heurística com certificado de qualidade; (e) análise de complexidade de jogos** — aplicando-a a **um cenário de aplicação real** (Parte I) e a **um jogo combinatório** (Parte II).

A espinha dorsal é exatamente o "Roteiro" da Aula 1: *verificador (X ∈ NP) + redução com prova (⇒ e ⇐)*, e o alerta da Aula 7: **reduza do problema conhecido para o novo (Y ≤ₚ X), nunca o contrário.**

---

Parte I — Aplicação real modelada como problema clássico

Item (1) — Contextualização, instância e equivalência ao problema clássico

**Tarefa.** Escolher uma aplicação real (preferencialmente do contexto amazônico/regional ou de engenharia de software) e:

- **(1a) Contextualizar** o problema em 1–2 parágrafos: quem sofre, quais decisões são tomadas, quais restrições existem, por que a escala torna a força bruta inviável.
- **(1b) Apresentar uma instância de exemplo concreta e pequena** (dados explícitos: grafo, tabela de distâncias, grade de horários etc.) resolvida **à mão**, mostrando a resposta SIM/NÃO.
- **(1c) Demonstrar formalmente a equivalência** a um problema clássico: definir entrada/pergunta no formato da Aula 10/16/20, exibir a função de tradução (mapa instância-real → instância-clássica) e provar que a resposta é preservada. Se for **variação** (ex.: "Cobertura de Rádio com orçamento"), provar que a variação é **pelo menos tão difícil** quanto o clássico (redução do clássico para a variação).

**Problemas clássicos permitidos** (dos 9 das notas de aula): 3-SAT, Conjunto Independente, Clique, Cobertura de Vértices, 3-Coloração, Soma de Subconjuntos, Ciclo Hamiltoniano Dirigido, Ciclo Hamiltoniano, Caixeiro Viajante. **Outros são permitidos** (ex.: Programação de Grades, Escalonamento em Máquinas Paralelas, Particionamento), desde que a NP-completude seja provada no próprio trabalho (e já exista na literatura... referenciem tudo sempre).

**Sugestões de aplicação real** (cada dupla deve justificar a escolha):

| Aplicação | Modelagem sugerida | Observação |
| Alocação de disciplinas/salas em uma grade de horários | 3-Coloração ou Cobertura de Vértices | conflitos = arestas |
| Instalação de antenas/torres de rádio em Manaus | Cobertura de Vértices (ou variação com orçamento) | cobertura de bairros |
| Escolha de disciplinas optativas com créditos mínimos | Soma de Subconjuntos | pesos inteiros |
| Roteirização de entrega fluvial em comunidades ribeirinhas | Caixeiro Viajante / Ciclo Hamiltoniano | distâncias = tempo de barco |
| Planejamento de auditoria de código (módulos com acoplamento) | Conjunto Independente | módulos acoplados = arestas |
| Montagem de grade de disciplinas com restrições de pré-requisito | 3-SAT | variáveis = disciplinas em horários |

Item (2) — Prova de NP-completude (os quatro passos da Aula 7)

Estruturar conforme a Aula 7 e a Aula 8 (e literatura):

**Passo 1 — X ∈ NP (Aula 8).**
- (i) Dizer qual é o **certificado** e mostrar $|c| \le p(|x|)$.
- (ii) Escrever o **verificador** $V(x,c)$ em pseudocódigo **comentado** (ver Seção 5) e mostrar tempo polinomial **em bits**.
- (iii) Provar **correção nas duas direções** ($x \in X \Rightarrow \exists c$ aceito; $V(x,c)=SIM \Rightarrow x \in X$).
- (iv) **Atenção obrigatória da Aula 8:** o verificador deve **rejeitar certificados mal formados** (vértices repetidos, fora de $V$, tamanho errado); exibir explicitamente esse tratamento no pseudocódigo e um caso de teste que o exercita.

**Passo 2 — Escolha de Y.** Um problema já provado NP-completo (SAT, 3-SAT, ou outro já provado — justificar a proveniência e a cadeia de reduções via árvore de Karp, Aula 14).

**Passo 3 — Construção da redução $Y \le_p X$.** Função $f$ computável em tempo polinomial, com **pseudocódigo comentado**, análise de tamanho ($|f(y)| \le q(|y|)$) e tempo.

**Passo 4 — Prova da equivalência (as duas direções!), Aula 7, item 4:**
- $(\Rightarrow)$ $y \in Y \Rightarrow f(y) \in X$;
- $(\Leftarrow)$ $f(y) \in X \Rightarrow y \in Y$.
- Se usar *gadgets* (como a cadeia da Aula 18, R1: SAT ≤ₚ 3-SAT), **desenhar os gadgets** e explicar por que cada um "força" a propriedade desejada.
- **Ponto de atenção avaliado:** declarar explicitamente *"reduzimos $Y \le_p X$ — do conhecido para o novo"*, como alerta a Aula 7. Reduzir $X \le_p Y$ anula a prova.

**Conclusão:** $X \in NP$ **e** $X \in NP$-difícil $\Rightarrow X$ é NP-completo. Fechar com a observação da Aula 4: *"se X ∈ P, então P = NP."*

Item (3) — Heurística e certificado de qualidade

**Tarefa.** Projetar uma heurística (gulosa, busca local, etc.) para a **versão de otimização** do problema (ex.: menor cobertura, maior conjunto independente, menor número de cores).

**Exigências:**
- **(3a) Especificar a heurística** em pseudocódigo comentado, com estruturas de dados e análise de complexidade.
- **(3b) Exibir a razão de aproximação** $\rho$ formal: provar $\text{HEUR}(I) \le \rho \cdot \text{OPT}(I)$ (ou $\ge$, conforme o caso) para **toda instância** $I$, com a demonstração completa (não basta citar).
- **(3c) Certificado de qualidade:** provar (ou citar e explicar) *limite inferior de inaproximabilidade* do problema clássico correspondente (ex.: Clique não admite $\rho = n^{1-\epsilon}$ salvo se P = NP; Cobertura de Vértices admite fator 2 e não menos que 1,36 salvo P = NP), posicionando a heurística entre o ótimo e a barreira de inaproximabilidade.
- **(3d) Experimento computacional:** instâncias pequenas (resolvíveis por força bruta/inteiro exato) para medir a razão empírica heurística/ótimo; gráfico de razão × tamanho; discussão do pior caso (guloso pode ser ruim — exibir um exemplo).
- **(3e) Algoritmo exato de referência** (branch-and-bound ou programação inteira) para as instâncias pequenas, com justificativa de corretude.

---

Parte II — Indo Além das Classes de Complexidade Clássica (ex: jogos combinatórios ou complexidade quântica)

Item (1) — Descrição do jogo e exemplo

**Tarefa.** Escolher **um jogo de tabuleiro/raciocínio finito, determinístico, com informação perfeita e dois jogadores** (xadrez, damas, go, Hex, Sokoban, Sudoku como jogo de um jogador estendido, Nim, jogos de coloração em grafo, etc.). Descrever:

- regras completas e formais (estado, movimentos legais, condições de vitória/empate);
- **um exemplo de partida/posição** com tabuleiro desenhado (figura própria), mostrando um lance decisivo;
- a noção de **estratégia vencedora** e a pergunta de decisão: *"o jogador da vez tem estratégia vencedora a partir desta posição?"*

Item (2) — Prova de PSPACE / PSPACE-completude (e/ou EXPTIME)

**Tarefa.** Provar a complexidade do jogo escolhido:

- **(2a) Jogo ∈ PSPACE:** exibir o algoritmo em espaço polinomial (busca em profundidade na árvore de jogos com **retrocesso/backtracking** e sem armazenar a árvore inteira) e provar que o espaço é polinomial em $n$.
- **(2b) PSPACE-dificuldade:** redução de um problema **PSPACE-completo conhecido** (TQBF — *True Quantified Boolean Formula* —, NFA-Universality, Geography generalizado, etc.) **para o jogo** ($Y \le_p X$, mesma disciplina direcional da Aula 7). Construir o *gadget* de "fio/cruzamento/variável" e provar as duas direções.
- **(2c) Se o jogo for EXPTIME-completo** (ex.: xadrez, damas, go generalizados), provar **EXPTIME-dificuldade** com redução de um problema EXPTIME-completo e exibir o algoritmo em tempo exponencial (árvore de jogo de tamanho $2^{O(n)}$), explicando por que a hierarquia de complexidade espacial/temporal se aplica.
- **(2d) Distinguir com clareza:** jogos de **um jogador** (puzzles como Sokoban) tendem a NP/PSPACE; jogos de **dois jogadores com alternância** tendem a PSPACE; jogos com **número de movimentos exponencial** (xadrez/generalizado) tendem a EXPTIME. Justificar a classe escolhida com base na estrutura.

Item (3) — Heurística para o jogo e prova de qualidade

**Tarefa.** Projetar uma heurística de **busca** (minimax com poda alfa-beta + função de avaliação heurística; ou MCTS/UCT) e:

- especificar em pseudocódigo comentado (minimax, alfa-beta, função de avaliação, MCTS com seleção UCB1);
- **provar propriedades de qualidade:** (i) corretude do minimax/alga-beta (podas preservam o valor); (ii) **garantia de aproximação** da função de avaliação — ex.: se a função de avaliação $h$ é uma *admissível* (nunca superestima a vantagem), provar um limite de erro entre o valor retornado e o valor verdadeiro; (iii) para MCTS, discutir a convergência (UCT → minimax com amostragem infinita) e a garantia de consistência;
- **experimento:** medir taxa de vitória e profundidade alcançada em função do tempo, com e sem poda.

---

Metodologia e entregáveis

- Artigo no formato SBC

**Estrutura obrigatória** (formato SBC — *Sociedade Brasileira de Computação*, template oficial `sbc-template`):

1. **Título, autores, filiação, e-mail** (formato SBC).
2. **Resumo** (≤ 150 palavras) + **palavras-chave**.
3. **Abstract** + keywords (versão em inglês).
4. **1 Introdução** — contextualização, motivação, contribuições, organização.
5. **2 Fundamentação Teórica** — P, NP, NP-difícil, NP-completo, redução polinomial, verificadores (Aulas 4–8); complexidade de jogos (PSPACE/EXPTIME).
6. **3 Parte I — Aplicação real** — 3.1 contextualização e instância; 3.2 equivalência ao clássico; 3.3 $X \in NP$ (certificado + verificador + correção nas duas direções); 3.4 redução $Y \le_p X$ (construção + pseudocódigo + prova ⇔); 3.5 conclusão de NP-completude.
7. **4 Heurística e Certificado de Qualidade** — especificação, pseudocódigo, prova da razão de aproximação, barreira de inaproximabilidade, experimentos e gráficos.
8. **5 Parte II — Jogo combinatório** — 5.1 regras e exemplo; 5.2 prova de PSPACE/EXPTIME (pertinência + dificuldade); 5.3 heurística de busca + prova de qualidade; 5.4 experimentos.
9. **6 Discussão** — o que a teoria garante e o que a heurística entrega; limitações; o que a IA ajudou a fazer e o que não pode substituir.
10. **7 Conclusão**.
11. **Referências** (ABNT/SBC; incluir Cook 1971, Levin 1973, Karp 1972, Garey & Johnson 1979, Papadimitriou 1994, e o material da disciplina).
12. **Apêndice A — Declaração de uso de IA** (obrigatório, ver Seção 6).

**Regras de formatação SBC:** fonte Times, 10 pt, margens do template, colunas duplas exceto título/resumo/abstract, figuras com legenda numerada, tabelas no padrão SBC, equações numeradas. **Originalidade:** o artigo deve citar as notas de aula da disciplina e, no máximo, parafrasear provas clássicas — a **construção da redução e o gadget do problema escolhido devem ser próprios** (inspirados, não copiados).

- Apresentação (Defesa)

- **Duração:** 15–20 min (definir por turma) + 5 min de perguntas.
- **Ferramenta:** **Google Apresentações** (exportar `.pptx` **e** PDF) **ou** **LaTeX/Beamer** (entregar `.tex` + PDF).
- **Roteiro sugerido (≈ 15 slides):** título → motivação → P/NP/redução em 1 slide → Parte I (contexto + instância, 2 slides) → prova $X\in NP$ (1–2) → redução $Y\le_p X$ com gadget (2–3, desenhar) → heurística + razão (1–2) → experimentos (1) → Parte II (regras + exemplo, 2) → prova PSPACE/EXPTIME (2) → heurística de jogo (1) → conclusões → referências → slide "Uso de IA".
- **Fontes obrigatórias:** `artigo.tex`/`artigo.pdf`, `slides.tex`/`slides.pdf` ou `slides.pptx`, **pseudocódigos comentados** em arquivo separado (`.txt` ou `.tex`), e **declaração de IA**.

Cronograma sugerido (ajustável)

| Dia | Entrega parcial |
|---|---|
| 1 | Escolha do problema real e do jogo + bibliografia |
| 2 | Instância de exemplo + verificador + prova $X\in NP$ |
| 3 | Redução + gadget + prova ⇔ |
| 4 | Heurística Parte I + experimentos |
| 5 | Parte II: regras + prova PSPACE/EXPTIME |
| 6 | Heurística Parte II + experimentos |
| 7 | Artigo completo + slides + declaração de IA |

---

Especificação dos pseudocódigos (entregável separado)

Todos os algoritmos devem estar em **pseudocódigo comentado**, no estilo das Aulas 11 e 17 (linhas numeradas, comentários `//` explicando o invariante de cada laço, pré/pós-condições, complexidade em cabeçalho). Mínimo exigido:

```
ALGORITMO VerificadorX(x, c)            // Aula 8: certificado + verificador
    // Pré: x instância, c certificado candidato
    // Pós: SIM sse c é certificado válido para x
    ...                                  // rejeitar c mal formado explicitamente
    // Complexidade: O(|x|)

ALGORITMO ReducaoYparaX(y)              // Aula 7/18: f em tempo polinomial
    // Pré: y instância de Y (conhecido NP-completo)
    // Pós: x instância de X tal que y ∈ Y ⇔ x ∈ X
    ...
    // Complexidade: O(poly(|y|))  |f(y)| ≤ q(|y|)

ALGORITMO HeuristicaParteI(G, k)        // razão de aproximação
    ...
    // Garantia: HEUR ≤ ρ·OPT  (prova na Seção 4 do artigo)

ALGORITMO MinimaxAlfaBeta(estado, d)    // Parte II: busca
ALGORITMO MCTS(estado, N)               // UCB1 = wi/ni + C·sqrt(ln n / ni)
```

**Rubrica de código:** invariantes documentados; sem "caixa preta"; toda heurística tem um exemplo de instância em que é subótima (pior caso exibido).

---

 Política e declaração de uso de IA (obrigatória)

A IA é **ferramenta auxiliar**, nunca substituta da prova. O aluno é integralmente responsável pelo conteúdo. É **exigido** um documento (e uma seção no artigo/apresentação) declarando:

**(6a) Para cada tarefa, indique:** ferramenta usada (nome e versão), prompt/tarefa, o que foi obtido, o que foi **verificado/alterado/rejeitado** manualmente. Modelo de tabela:

| Tarefa | Ferramenta | Prompt (resumo) | O que a IA gerou | Verificação humana |
|---|---|---|---|---|
| Especificação do trabalho | — | — | — | — |
| Contextualização da aplicação | ChatGPT/Gemini | "sugira aplicações de Cobertura de Vértices em Manaus" | 5 ideias | escolhemos 1; escrevemos o texto final |
| Prova $X\in NP$ | Claude | "revise a prova de correção nas duas direções" | correções de linguagem | reescrevemos; conferimos a direção ⇐ |
| Redução/gadget | — | — | — | **feito manualmente (obrigatório)** |
| Prova da razão de aproximação | — | — | — | **feita manualmente (obrigatório)** |
| Pseudocódigo | Copilot | "comente este pseudocódigo" | comentários | revisados linha a linha |
| Texto/LaTeX SBC | Overleaf AI | "ajuste o template" | formatação | conferido no PDF |
| Figuras/tabelas/gráficos | Python+IA | "gere gráfico razão × n" | script | dados gerados por nós |
| Slides | Gamma/Beamer | "estrutura de 15 slides" | esqueleto | conteúdo reescrito |
| Código experimental | Copilot | "implemente branch-and-bound" | esqueleto | testado e corrigido |

**(6b) Declaração negativa explícita:** para as tarefas marcadas **"feito manualmente"** (construção da redução, gadget, prova de correção, prova da razão de aproximação, prova PSPACE/EXPTIME) o aluno deve escrever: *"não utilizei IA para esta etapa; o raciocínio e a redação são próprios."*

**(6c) Limites:** é **proibido** apresentar prova, redução ou gadget gerado por IA sem compreensão e verificação; a banca pode arguir qualquer passo. Plágio de provas de terceiros (mesmo via IA) é falta grave. **Toda citação de IA deve indicar a ferramenta e a data.**

**(6d) Onde a IA foi usada, no artigo:** incluir a frase-padrão na Seção 6 e o Apêndice A; nos slides, um slide final "Uso de IA" com a mesma tabela resumida.

---

Critérios de avaliação (rubrica, 0–10 por item)

| Critério | Peso | Excelente (9–10) | Insuficiente (< 5) |
|---|---|---|---|
| Modelagem/equivalência (Parte I.1) | 1,5 | instância concreta, equivalência formal, resposta à mão | modelagem vaga |
| Prova $X\in NP$ (Parte I.2) | 1,5 | certificado + verificador + ⇔ + rejeição de malformados | só afirma "é claro que está em NP" |
| Redução $Y\le_p X$ (Parte I.2) | 2,0 | construção + pseudocódigo + as duas direções + gadget desenhado; direção correta | reduz na direção errada (Aula 7) |
| Heurística + razão (Parte I.3) | 1,5 | prova de $\rho$ + barreira de inaproximabilidade + experimentos | só descreve heurística, sem prova |
| Jogo + prova PSPACE/EXPTIME (Parte II) | 2,0 | pertinência + dificuldade + exemplo de posição | confunde as classes |
| Heurística de jogo + qualidade | 1,0 | minimax/alfa-beta/MCTS + garantia + experimento | sem prova de qualidade |
| Artigo SBC | 0,5 | template, estrutura, referências, clareza | fora do formato |
| Apresentação + fontes + pseudocódigos | 0,5 | slides claros, fontes completas, código comentado | faltam fontes |
| **Declaração de IA** | **obrigatória** | tabela completa + declaração negativa | ausente ⇒ **trabalho não avaliado** |

**Bônus (+0,5):** aplicação real com dados amazônicos reais (dados abertos de Manaus/AM) **ou** gadget original não presente na literatura clássica.

---

 Checklist final de entrega

- [ ] `artigo.tex` + `artigo.pdf` no template **SBC** (8–10 páginas, 2 colunas).
- [ ] `slides.pdf` + fontes (`slides.tex` **ou** `slides.pptx` + PDF) — 15–20 slides.
- [ ] `pseudocodigos.txt`/`.tex` com **todos** os algoritmos comentados (verificador, redução, heurística I, minimax/alfa-beta/MCTS, heurística II).
- [ ] `experimentos/` com scripts e dados (gráficos reprodutíveis).
- [ ] **`declaracao_ia.md`** (ou seção no artigo + apêndice) com a tabela da Seção 6 e a declaração negativa.
- [ ] Instância de exemplo **resolvida à mão** .
- [ ] Declaração de que as provas de redução/gadget/razão/PSPACE foram feitas **sem IA**.

RESUMO do que será avaliado

> **Parte I** = *modelar (real → clássico) → provar $X\in NP$ → reduzir $Y\le_p X$ nas duas direções → heurística com prova de aproximação e barreira de inaproximabilidade*. **Parte II** = *regras do jogo + exemplo → prova PSPACE/EXPTIME (pertinência + dificuldade) → heurística de busca com prova de qualidade*. **Entrega** = *artigo SBC + slides com fontes + pseudocódigos comentados + declaração de IA etapa por etapa.*