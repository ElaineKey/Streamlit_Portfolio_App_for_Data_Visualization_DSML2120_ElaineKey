import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

EDGES = [
    ("Alice", "Bob"), ("Alice", "Charlie"), ("Bob", "Charlie"), ("Charlie", "Diana"),
    ("Diana", "Eve"), ("Bob", "Diana"), ("Frank", "Eve"), ("Eve", "Ian"),
    ("Diana", "Ian"), ("Ian", "Grace"), ("Grace", "Hannah"), ("Hannah", "Jack"),
    ("Grace", "Jack"), ("Charlie", "Frank"), ("Alice", "Eve"), ("Bob", "Jack"),
]

st.header("Class Friendship Network Visualization")

G = nx.Graph(EDGES)
pos = nx.spring_layout(G, seed=42)

fig, ax = plt.subplots(figsize=(7, 5))
nx.draw_networkx(G, pos, ax=ax, node_color="#8ecae6", node_size=900,
                 edge_color="#800", font_size=10, font_weight="bold")
ax.axis("off")
st.pyplot(fig)

st.markdown(
    "(Alice, Bob, Charlie, Diana, Eve) and a separate triangle "
    "(Grace, Hannah, Jack) linked to it through Ian and Bob."
)
