import networkx as nx
import matplotlib.pyplot as plt

G = nx.read_graphml("results/contract_graph.graphml")

pos = nx.spring_layout(G, seed=42)

colors = []
labels = {}

for node, data in G.nodes(data=True):
    node_type = data.get("type", "")
    labels[node] = node_type.capitalize() if node_type == "contract" else (
        "Investor" if node_type == "investor" else node
    )

    if node_type == "contract":
        colors.append("orange")
    elif node_type == "investor":
        colors.append("skyblue")
    else:
        colors.append("lightgreen")

plt.figure(figsize=(12, 8))
nx.draw(
    G, pos,
    labels=labels,
    node_color=colors,
    node_size=2200,
    font_size=9,
    font_weight="bold",
    arrows=True,
    arrowsize=20,
    with_labels=True
)

plt.title("PonziGuard - Local Transaction Behavior Graph")
plt.axis("off")
plt.tight_layout()
plt.savefig("results/transaction_graph.png", dpi=300)
plt.show()

print("Graph saved to results/transaction_graph.png")
