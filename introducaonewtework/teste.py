import networkx as nx 
import matplotlib.pyplot as plt

G = nx.MultiDiGraph()

G.add_edge("Lucas", "UFCG")
G.add_edge("UFCG", "Lucas")
G.add_edge("Lucas", "Python")
G.add_edge("Lucas", "Lucas")


print("Nós de grafos:" , G.nodes())
print("Conexôes: " , G.edges())

pos = nx.spring_layout(G)

nx.draw(G,pos, with_labels=True, node_color='skyblue', node_size=2000 ,font_weight= 'bold')

plt.show()
