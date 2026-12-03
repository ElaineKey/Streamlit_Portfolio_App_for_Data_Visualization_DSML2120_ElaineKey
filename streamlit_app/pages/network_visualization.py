import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms.community import greedy_modularity_communities

COLORS = ["#6B8E5A", "#C8782A", "#8C5A3C", "#3F6C7A", "#D4A94A", "#A8483A", "#4A4036"]

BG = COLORS[6]
EDGE = COLORS[4] 
CREAM = "#F3EAD7"
GROUP_COLORS = [COLORS[0], COLORS[1], COLORS[3], COLORS[5], COLORS[4]]

EDGES = [
    ("Alice", "Bob"), ("Alice", "Charlie"), ("Bob", "Charlie"), ("Charlie", "Diana"),
    ("Diana", "Eve"), ("Bob", "Diana"), ("Frank", "Eve"), ("Eve", "Ian"),
    ("Diana", "Ian"), ("Ian", "Grace"), ("Grace", "Hannah"), ("Hannah", "Jack"),
    ("Grace", "Jack"), ("Charlie", "Frank"), ("Alice", "Eve"), ("Bob", "Jack"),
]

st.header("Class Friendship Network Visualization")

#Creating the graph for visualization
G = nx.Graph(EDGES)
pos = nx.spring_layout(G, seed=42)

groups = greedy_modularity_communities(G)
color_of = {n: GROUP_COLORS[i % len(GROUP_COLORS)] for i, g in enumerate(groups) for n in g}

node_colors = [color_of[n] for n in G.nodes()]
sizes = [600 + 350 * G.degree(n) for n in G.nodes()]  # more friends = bigger node

fig, ax = plt.subplots(figsize=(8, 5.5))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

nx.draw_networkx_edges(G, pos, ax=ax, edge_color=EDGE, width=1.5, alpha=0.5)
nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=sizes,
                       edgecolors=CREAM, linewidths=1.5)
nx.draw_networkx_labels(G, pos, ax=ax, font_size=10,
                        font_weight="bold", font_color=CREAM,
                        font_family="Arial")

ax.axis("off")
fig.tight_layout()
st.pyplot(fig)

st.caption("Node size reflects number of friends. Node color shows friendship group.")
