# Protocolo e resultados

Execute na raiz do projeto:

```bash
python3 experimentos.py
```

O script usa apenas a biblioteca padrão e recria os CSVs e as figuras SVG deste diretório. As sementes dos grafos e das partidas são registradas nos dados. Tempos e profundidades obtidas sob orçamento dependem do computador e da carga de execução; os valores abaixo correspondem a uma execução específica.

O parâmetro `density=0.25` significa que cada aresta adicional tem probabilidade 0,25 de ser incluída **depois que um caminho inicial já foi criado**. Ele não representa densidade final de 25%.

## Busca exata com e sem poda

Foram usados quatro grafos conexos para cada \(n\in\{5,6,7,8\}\), com ordenação lexicográfica. Os dois algoritmos retornaram o mesmo valor em todas as posições.

| \(n\) | Nós sem poda (média) | Nós com poda (média) |
|---:|---:|---:|
| 5 | 5,50 | 5,50 |
| 6 | 8,25 | 8,25 |
| 7 | 19,25 | 17,50 |
| 8 | 33,25 | 22,75 |

No total, a poda reduziu os nós visitados de 265 para 216, uma redução de aproximadamente 18,5%.

Arquivos: `comparacao_poda.csv` e `comparacao_poda.svg`.

## Profundidade sob orçamento de tempo

Foram usados dois grafos para cada \(n\in\{12,16,20\}\), com três repetições por configuração. A ordem das variantes é alternada entre repetições para reduzir viés de execução.

A profundidade registrada é a última busca **totalmente concluída antes do prazo**. Chamadas interrompidas são descartadas. `nos_iteracoes_concluidas` e `podas_iteracoes_concluidas` excluem o trabalho da iteração abortada, enquanto `segundos` inclui todo o tempo transcorrido. Pequenos excedentes de tempo decorrem das verificações de prazo entre operações; nesta execução, o maior excedente foi aproximadamente 1,1 ms.

| Orçamento (s) | Sem poda | Com poda |
|---:|---:|---:|
| 0,001 | 1,28 | 1,50 |
| 0,005 | 2,56 | 3,28 |
| 0,02 | 3,83 | 5,11 |
| 0,05 | 4,89 | 6,94 |
| 0,1 | 6,00 | 7,61 |

A tabela apresenta a profundidade média sobre todas as instâncias e repetições. O arquivo `profundidade_resumo.csv` também separa média, mínimo, máximo e quantidade de execuções que atingiram o teto por \(n\). Em 0,1 s, todas as seis execuções com poda para \(n=12\) atingiram o teto, o que não deve ser interpretado como ganho adicional de profundidade.

Arquivos: `profundidade_tempo.csv`, `profundidade_resumo.csv` e `profundidade_tempo.svg`.

## Taxa de vitória

A busca com profundidade 3 e ordenação heurística enfrentou agentes aleatório e guloso. Foram seis grafos para cada \(n\in\{6,8,10\}\), com duas configurações de posições iniciais e a busca atuando tanto como A quanto como B. Há 72 partidas por adversário.

| Adversário | Vitórias da busca | Partidas | Taxa geral | Como A | Como B |
|---|---:|---:|---:|---:|---:|
| Aleatório | 55 | 72 | 76,4% | 72,2% | 80,6% |
| Guloso | 47 | 72 | 65,3% | 66,7% | 63,9% |

Os resultados são apresentados por lado para não confundir desempenho com a vantagem de iniciar. O arquivo `taxas_vitoria.csv` também separa os resultados por \(n\). As configurações de um mesmo grafo são emparelhadas e não devem ser tratadas como observações totalmente independentes.

Arquivos: `partidas.csv`, `taxas_vitoria.csv` e `taxas_vitoria.svg`.

## Limitações

Os experimentos ilustram o comportamento da implementação e não constituem prova de qualidade da heurística. Instâncias pequenas, orçamentos curtos e grafos gerados aleatoriamente podem favorecer determinados comportamentos. As provas formais permanecem no artigo.
