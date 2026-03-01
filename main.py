from graph.core import Graph


def build_sample_graph():
    g = Graph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")
    g.add_edge("D", "E")
    return g


def main():
    g = build_sample_graph()
    print("Sommets :", g.vertices())
    print("Voisins de A :", g.neighbors("A"))
    print("Voisins de D :", g.neighbors("D"))
    print("BFS depuis A : ", g.bfs("A"))


if __name__ == "__main__":
    main()