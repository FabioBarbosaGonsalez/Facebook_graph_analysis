import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import community as community_louvain
from collections import Counter
from pyvis.network import Network

df = pd.read_csv("facebook_combined.txt", sep=" ", names=["origem", "destino"])
grafo = nx.from_pandas_edgelist(df, source="origem", target="destino")
#teste
print("\n     TESTE      ")
print(f"grafo conectado: {nx.is_connected(grafo)}")
print(f"densidade (0-1): {round(nx.density(grafo), 4)}\n")

centralidade_grau = nx.degree_centrality(grafo)
proximidade = nx.closeness_centrality(grafo)
intermediacao = nx.betweenness_centrality(grafo)

dic_centralidade_grau = pd.Series(data=centralidade_grau, name="centralidade_grau")
dic_proximidade = pd.Series(data=proximidade, name="proximidade")
dic_intermediacao = pd.Series(data=intermediacao, name="intermediacao")

dic_to_df = {
    "centralidade_grau": dic_centralidade_grau,
    "proximidade": dic_proximidade,
    "intermediacao": dic_intermediacao
}

df_metricas = pd.DataFrame(dic_to_df)
top_5_centralidade_grau = df_metricas.nlargest(5, "centralidade_grau")
top_5_proximidade = df_metricas.nlargest(5, "proximidade")
top_5_intermediacao = df_metricas.nlargest(5, "intermediacao")

print(f"top 5 degree centrality:\n{top_5_centralidade_grau}\n")
print(f"top 5 closeness centrality:\n{top_5_proximidade}\n")
print(f"top 5 betweenness centrality:\n{top_5_intermediacao}\n")

comunidades = community_louvain.best_partition(grafo, random_state=42)
numero_comunidades = len(set(comunidades.values()))
print(f"número de comunidades: {numero_comunidades}")

tam_comunidades = Counter(comunidades.values())
print(f"tamanho das comunidades: {tam_comunidades.most_common(4)}")


#graficos
pd.Series(data=tam_comunidades, name="tamanho_comunidades").sort_values(ascending=False).plot(kind="bar", title="Tamanho das Comunidades")
plt.xlabel("Comunidade")
plt.ylabel("Tamanho")
plt.show()

plt.figure(figsize=(10, 7))
plt.scatter(df_metricas["centralidade_grau"], df_metricas["intermediacao"], alpha=0.4)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Centralidade de Grau (popularidade) - escala log")
plt.ylabel("Intermediação (ponte) - escala log")
plt.title("Popularidade vs. Posição de Ponte")

top_nos = df_metricas.nlargest(6, "intermediacao")
for no_id, linha in top_nos.iterrows():
    plt.annotate(str(no_id), (linha["centralidade_grau"], linha["intermediacao"]),
                 textcoords="offset points", xytext=(5, 5), fontsize=9, fontweight="bold")

plt.show()

vizinhos_107 = list(grafo.neighbors(107))
vizinhos_top50 = df_metricas.loc[vizinhos_107].nlargest(50, "centralidade_grau").index.tolist()
nos_amostra = [107] + vizinhos_top50

subgrafo = nx.ego_graph(grafo, 107, radius=1)
subgrafo = subgrafo.subgraph(nos_amostra)

print(f"amostra: {subgrafo.number_of_nodes()} nós, {subgrafo.number_of_edges()} arestas")
net = Network(height="800px", width="100%", notebook=False)

net.set_options("""
var options = {
  "physics": {
    "stabilization": {
      "enabled": true,
      "iterations": 300
    },
    "barnesHut": {
      "gravitationalConstant": -8000,
      "springLength": 120,
      "springConstant": 0.04,
      "damping": 0.5
    }
  }
}
""")

for no in subgrafo.nodes():
    net.add_node(no, label=str(no), group=comunidades[no])

for origem, destino in subgrafo.edges():
    net.add_edge(origem, destino)

net.show("grafo_facebook_amostra.html", notebook=False)