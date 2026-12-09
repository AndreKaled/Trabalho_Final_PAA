# Declaração de uso de inteligência artificial

**Trabalho:** Trabalho Final de Projeto e Análise de Algoritmos

**Autores:** André Kaled Duarte Coutinho Andrade e Alexandre Pereira de Souza Junior

**Período dos usos:** 03–09/12/2026

**Situação:** minuta consolidada para revisão dos autores antes da entrega.

Declaramos que ferramentas de IA foram utilizadas como apoio à pesquisa, revisão, implementação, formatação e produção de experimentos. Os prompts abaixo são **resumos das tarefas**, não transcrições literais. Os autores são responsáveis pelo conteúdo final, pela compreensão das demonstrações e pela verificação dos resultados apresentados.

## Parte I — Sensores de qualidade do ar em Manaus

| Tarefa | Ferramenta e data | Prompt ou tarefa resumida | O que a IA gerou ou auxiliou | Verificação humana |
|---|---|---|---|---|
| Formulação, verificador e exemplo 1b | Sem IA | Modelar o problema, escrever o verificador e resolver o exemplo pequeno. | Nenhuma geração: etapa manual. | Formulação, verificador, análise e exemplo elaborados por Alexandre. |
| Estudo da redução e das provas | Gemini Notebook, modelo não identificado, 03–05/12 | Explicar conceitos das aulas e revisar coerência das provas. | Explicações e correções pontuais de sinal e notação. | Demonstrações elaboradas por Alexandre após estudo; sugestões revisadas por ele. |
| Redução e gadget | Claude Opus 5.5, 05/12 | Revisar redação e coerência de VERTEX-COVER ≤p SENSORES-MANAUS e apresentar o gadget. | Revisão textual, formatação e figuras de referência do gadget e do exemplo. | Construção com vértices z_uv e provas nas duas direções elaboradas por Alexandre; figuras e sugestões revisadas por ele. |
| Dados e viabilidade experimental | Claude Opus 5.5, 03/12 | Obter malha viária e focos do INPE e testar alternativas de modelagem. | Downloads e testes descartáveis de OSM/Geofabrik e INPE; sugestões de Conjunto Dominante e raio de cobertura. | Escolha dos dados, recorte e decisão de modelagem por Alexandre. |
| Código e texto dos experimentos | Claude Opus 5.5, 03–05/12 | Implementar experimentos com guloso, PLI e grafos; produzir o texto dos resultados. | Código e redação dos experimentos, a pedido de Alexandre. | Resultados, configurações e texto revisados por Alexandre. |
| Razão de aproximação e inaproximabilidade | Gemini Notebook e Claude Opus 5.5, 05/12 | Revisar coerência e apresentação da prova gulosa e da barreira de inaproximabilidade. | Correções pontuais de notação e formatação da seção. | Algoritmo, análise amortizada e demonstração da razão elaborados por Alexandre e revisados por ele. |
| LaTeX SBC, condensação, Resumo e Abstract | Claude Opus 5.5, 08/12 | Formatar a Parte I no modelo SBC, condensar o texto e escrever os resumos. | Formatação, condensação e redação proposta. | Revisão pelos dois autores. |
| Slides e figuras | Claude Opus 5.5, 08/12 | Criar design dos slides e ilustrações em código. | Layout e figuras gerados por código. | Textos e escolhas visuais revisados pelos dois autores. |

## Parte II — Tron generalizado por sobrevivência

| Tarefa | Ferramenta e data | Prompt ou tarefa resumida | O que a IA gerou ou auxiliou | Verificação humana |
|---|---|---|---|---|
| Pesquisa bibliográfica | Kimi K3.1 Pro, OpenCode, 03/12 | Localizar fontes primárias sobre Tron, distinguindo sobrevivência e pontuação. | Referências e condições de aplicação dos resultados. | Leitura das fontes e conferência da regra de sobrevivência no relatório de Bodlaender–Kloks. |
| Estudo de PSPACE e PSPACE-dificuldade | Gemini Notebook LM, modelo não identificado, 04–05/12 | Explicar conceitos e revisar exemplos de demonstrações. | Explicações e revisão conceitual. | Seleção das fontes, leitura e estudo próprio de André. |
| Prova de pertinência a PSPACE | Kimi K3.1 Pro, OpenCode, 05–08/12 | Transcrever a demonstração fornecida por André e revisar notação e apresentação. | Transcrição, revisão conceitual e condensação editorial de VENCE, indução e análise de espaço. | Algoritmo e demonstração inicial elaborados por André; revisão e compreensão por ele. |
| Lema do primeiro bloqueio e redução identidade | Kimi K3.1 Pro, OpenCode, 05–08/12 | Formatar a demonstração fornecida por André, preservando seus argumentos. | Formatação, revisão e condensação da redução TRON-PONTUAÇÃO ≤p TRON-SOBREVIVÊNCIA. | Lema, redução e provas nas duas direções elaborados inicialmente por André; revisão e compreensão por ele. |
| Simulador e interface | Kimi K3.1 Pro, OpenCode, 04–08/12 | Implementar Python/Tkinter e Docker a partir das regras fornecidas. | Código do simulador, CLI, GUI e correções de terminal, prazo e ordenação. | Regras fornecidas por André; 15 testes da lógica, teste da GUI no Docker e observação da correspondência com as regras. |
| Gadgets e verificação da construção | Kimi K3.1 Pro, OpenCode, 06–08/12 | Condensar a apresentação dos gadgets e verificar a construção dirigida. | Figura do gadget e script de verificação. | A construção de Miltzow foi identificada como literatura, não como autoria própria; 156 instâncias verificadas, com 32 verdadeiras, 124 falsas e 0 divergências. |
| Negamax e alfa-beta | Kimi K3.1 Pro, OpenCode, 07–08/12 | Implementar a busca e auxiliar a justificativa formal da poda. | Implementação e auxílio na formalização do invariante da janela e da prova alfa-beta. | Concordância entre buscas com e sem poda, testes e revisão/compreensão de André. |
| Avaliação de qualidade h | Kimi K3.1 Pro, OpenCode, 08–09/12 | Estabelecer uma garantia formal possível para a avaliação por área. | Auxílio na formalização da proposição sobre h e de sua demonstração. | Revisão e compreensão de André; o texto não apresenta h como probabilidade ou avaliação admissível. |
| Experimentos | Kimi K3.1 Pro, OpenCode, 07–08/12 | Implementar e ampliar experimentos, gerar CSVs, gráficos e análise preliminar. | 64 buscas exatas, 240 execuções de profundidade, 576 partidas, figuras e correções metodológicas. | Configuração das variáveis de entrada e análise revisadas por André; totais e taxas conferidos nos CSVs. |
| Texto LaTeX e condensação da Parte II | Kimi K3.1 Pro, OpenCode, 06–09/12 | Reformular para Tron, cortar duplicações e produzir a versão LaTeX. | Nomenclatura, condensação, tabelas, figuras e fragmentos LaTeX. | Reescrita e revisão final de André; formatação das tabelas e escolha dos cortes revisadas por ele. |
| Guia de defesa | Kimi K3.1 Pro, OpenCode, 09/12 | Resumir os pontos que o autor precisa compreender na apresentação. | Organização de defesa_parte2.md. | Conteúdo a revisar e compreender por André antes da defesa. |
| Slides e figuras | Claude Opus 5.5, 08/12 | Criar design dos slides e ilustrações em código. | Layout e figuras gerados por código. | Textos e escolhas visuais revisados pelos dois autores. |

## Declaração negativa e distinção de autoria

Para as etapas abaixo, **não utilizamos IA para criar o raciocínio ou a redação inicial**; o trabalho foi manual. Eventuais usos posteriores de IA estão discriminados nas tabelas e não são apresentados como ausência total de IA.

- Formulação de SENSORES-MANAUS, verificador, análise do verificador e exemplo 1b.
- Construção inicial da redução VERTEX-COVER ≤p SENSORES-MANAUS, do gadget z_uv, das provas de correção e da razão de aproximação da Parte I.
- Algoritmo VENCE, indução de correção, análise de espaço, Lema do primeiro bloqueio e redução identidade da Parte II.

**Exceções explícitas:** a prova do invariante alfa-beta e a proposição sobre a avaliação h receberam auxílio de IA na formalização e, portanto, **não estão incluídas na declaração negativa**. O código do simulador, os experimentos e parte da formatação também foram produzidos com IA, conforme as tabelas.

A construção dos gadgets de Tron atribuída a Miltzow e Bodlaender pertence à literatura citada e **não é reivindicada como gadget original dos autores**. A contribuição própria da Parte II é a relação estabelecida pelo Lema do primeiro bloqueio e pela redução identidade.

## Responsabilidade e revisão final

Os autores declaram ser responsáveis pela conferência das fontes, pela compreensão das provas e pela validação dos resultados. A apresentação de qualquer argumento na defesa exige compreensão própria; a IA não substitui essa responsabilidade.

Esta consolidação foi preparada com apoio do **Kimi K3.1 Pro, no OpenCode, em 09/12/2026**, e permanece sujeita à **revisão final dos dois autores antes da entrega**.
