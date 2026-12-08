# Protocolo e resultados

Execute na raiz do projeto:

```bash
python3 experimentos.py
```

O script usa apenas a biblioteca padrão e recria os CSVs e as figuras SVG deste diretório. As sementes dos grafos e das partidas são registradas nos dados. Tempos e profundidades obtidas sob orçamento dependem do computador e da carga de execução; os valores abaixo correspondem à execução usada na versão atual do artigo.

O parâmetro `density=0.25` significa que cada aresta adicional tem probabilidade 0,25 de ser incluída **depois que um caminho inicial já foi criado**. Ele não representa densidade final de 25%.

## Busca exata com e sem poda

Foram usados quatro grafos conexos para cada \(n\in\{5,6,7,8,10,12,14,16\}\), com ordenação lexicográfica: 32 instâncias e 64 buscas. Os dois algoritmos retornaram o mesmo valor em todas as posições.

| \(n\) | Nós sem poda (média) | Nós com poda (média) |
|---:|---:|---:|
| 5 | 5,50 | 5,50 |
| 6 | 9,00 | 9,00 |
| 7 | 39,00 | 27,00 |
| 8 | 53,75 | 30,50 |
| 10 | 278,75 | 107,50 |
| 12 | 858,00 | 282,50 |
| 14 | 16.857,50 | 1.603,25 |
| 16 | 137.551,75 | 9.017,25 |

No total, a poda reduziu os nós visitados de 622.613 para 44.330, uma redução de aproximadamente 92,9%. Esse total é influenciado principalmente pelas instâncias maiores.

Arquivos: `comparacao_poda.csv` e `comparacao_poda.svg`. O gráfico usa linhas com marcadores e escala logarítmica no eixo vertical.

## Profundidade sob orçamento de tempo

Foram usados dois grafos para cada \(n\in\{12,24,48,96\}\), três repetições e cinco orçamentos, totalizando 240 execuções. A ordem das variantes é alternada entre repetições para reduzir viés de execução.

A profundidade registrada é a última busca **totalmente concluída antes do prazo**. Chamadas interrompidas são descartadas; profundidade zero significa que nem a primeira iteração terminou. `nos_iteracoes_concluidas` e `podas_iteracoes_concluidas` excluem o trabalho da iteração abortada, enquanto `segundos` inclui todo o tempo transcorrido.

| Orçamento (s) | Sem poda | Com poda |
|---:|---:|---:|
| 0,005 | 1,29 | 1,67 |
| 0,02 | 2,13 | 2,63 |
| 0,1 | 3,75 | 4,50 |
| 0,5 | 4,29 | 5,25 |
| 2,0 | 5,00 | 6,25 |

A tabela apresenta a profundidade média sobre todas as instâncias e repetições. A média com poda, separada por tamanho, é:

| \(n\) | 0,005 s | 0,02 s | 0,1 s | 0,5 s | 2 s |
|---:|---:|---:|---:|---:|---:|
| 12 | 4,17 | 6,50 | 10,00 | 10,00 | 10,00 |
| 24 | 2,00 | 3,00 | 5,00 | 6,50 | 8,50 |
| 48 | 0,50 | 1,00 | 2,00 | 3,50 | 4,50 |
| 96 | 0,00 | 0,00 | 1,00 | 1,00 | 2,00 |

Para \(n=12\), todas as seis execuções com poda atingiram o teto a partir de 0,1 s; sem poda, isso ocorreu a partir de 0,5 s. Para \(n=96\), nenhuma iteração terminou com 0,005 ou 0,02 s. Saturação e zeros precisam acompanhar a interpretação das médias.

Pequenos excedentes decorrem das verificações de prazo entre operações. O maior foi 28,125 ms, em uma execução com \(n=96\) e orçamento de 0,005 s, e está registrado no CSV.

Arquivos: `profundidade_tempo.csv`, `profundidade_resumo.csv`, `profundidade_tempo.svg` e `profundidade_vertices.svg`. Os gráficos usam escala logarítmica no eixo dos orçamentos.

## Taxa de vitória

Foram usados seis grafos para cada \(n\in\{8,12,16,20\}\), duas configurações de posições iniciais e a busca atuando tanto como A quanto como B. Cada par profundidade–adversário disputou 96 partidas. Com profundidades 3, 4 e 5 e dois adversários, foram 576 partidas.

| Profundidade | Adversário | Vitórias — taxa geral | Como A | Como B |
|---:|---|---:|---:|---:|
| 3 | Aleatório | 73/96 — 76,0% | 79,2% | 72,9% |
| 3 | Guloso | 71/96 — 74,0% | 83,3% | 64,6% |
| 4 | Aleatório | 81/96 — 84,4% | 91,7% | 77,1% |
| 4 | Guloso | 81/96 — 84,4% | 91,7% | 77,1% |
| 5 | Aleatório | 84/96 — 87,5% | 95,8% | 79,2% |
| 5 | Guloso | 77/96 — 80,2% | 87,5% | 72,9% |

Contra o agente aleatório, a taxa aumentou em todas as profundidades. Contra o guloso, a profundidade 4 foi a melhor neste conjunto; portanto, não houve ganho monotônico para todos os adversários. As taxas como A foram superiores às obtidas como B nas seis configurações.

As configurações de um mesmo grafo são emparelhadas por posições e semente e não devem ser tratadas como observações totalmente independentes. O arquivo `taxas_vitoria.csv` também separa os resultados por \(n\).

Arquivos: `partidas.csv`, `taxas_vitoria.csv`, `taxas_vitoria.svg` e `taxas_vitoria_lado.svg`. O primeiro gráfico apresenta as taxas gerais por profundidade; o segundo separa adversário e lado.

## Limitações

Os experimentos ilustram o comportamento da implementação e não constituem prova de qualidade da heurística. A família de grafos gerados, os dois baselines e os orçamentos de até 2 s limitam a generalização. As provas formais permanecem no artigo.
