# Análise de Rede Social — Facebook (SNAP ego-Facebook)

Análise e visualização de uma rede social real, aplicando teoria dos grafos, centralidade, detecção de comunidades e visualização de dados.

## Motivação

Aplicar na prática conceitos vistos na faculdade (Grafos e Redes Sociais, Mineração de Dados, Estatística) em cima de dados reais, respondendo perguntas concretas: quem são as pessoas mais influentes de uma rede? Ela se divide em grupos? Popularidade e posição estratégica são a mesma coisa?

## Dataset

- **Fonte:** [SNAP Stanford — ego-Facebook](https://snap.stanford.edu/data/ego-Facebook.html)
- **Descrição:** rede de amizades do Facebook, combinando 10 redes egocêntricas anonimizadas
- **Tamanho:** 4.039 nós (usuários) e 88.234 arestas (conexões)
- **Tipo:** não-direcionado, sem peso
- **Densidade:** 0.0108 | **Conectividade:** grafo totalmente conectado

## Metodologia

1. **Carregamento e validação** — leitura das arestas com pandas, construção do grafo com NetworkX, checagem de conectividade e densidade.
2. **Centralidade** — cálculo de *degree* (popularidade local), *closeness* (posicionamento central) e *betweenness* (ponte entre grupos).
3. **Detecção de comunidades** — algoritmo de Louvain, maximizando modularidade.
4. **Visualização** — gráficos analíticos (pandas/matplotlib) e grafo interativo (pyvis) da vizinhança do nó mais influente.

## Resultado das métricas

![Top 5 por métrica de centralidade](img_df_metricas.png)

## Principais achados

- **O nó 107 lidera as três métricas simultaneamente** — mais popular, mais central e maior ponte da rede. Sobreposição incomum: normalmente cada métrica destaca pessoas diferentes.
- **Popularidade e posição de ponte não são a mesma coisa.** A maioria dos usuários não se destaca em nenhuma métrica, enquanto poucos nós concentram ambas — e alguns, como o nó 58, têm proximidade alta com poucas conexões diretas.
- **A rede se organiza em 15 comunidades** de tamanhos bem desiguais (a maior com mais de 500 usuários, a menor com menos de 20), refletindo como grupos reais de amizade (família, trabalho, escola) se sobrepõem de forma desigual.

## Visualizações

- ![Tamanho das 15 comunidades](img_grafico_1.png) — tamanho das 15 comunidades
- ![Tamanho das 15 comunidades](img_grafico_2.png) — popularidade vs. posição de ponte, com destaque para os nós mais estratégicos
- ![Tamanho das 15 comunidades](img_grafo.png) — grafo interativo do nó 107 e seus 50 vizinhos mais centrais, colorido por comunidade

## Tecnologias

Python · pandas · NetworkX · python-louvain · matplotlib · pyvis

## Como rodar

```bash
pip install pandas networkx python-louvain matplotlib pyvis
python scripts.py
```

Baixe o `facebook_combined.txt` em [snap.stanford.edu/data/ego-Facebook.html](https://snap.stanford.edu/data/ego-Facebook.html) e coloque na mesma pasta do script.

## Autor

Projeto de portfólio desenvolvido durante a graduação em Ciência de Dados e Inteligência Artificial.
