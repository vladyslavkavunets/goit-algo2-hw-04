def bfs(residual_graph, source, sink, parent, path):
    visited = {source}
    queue = [source]
    while queue:
        u = queue.pop(0)
        for v in residual_graph[u]:
            if v not in visited and residual_graph[u][v] > 0:
                queue.append(v)
                visited.add(v)
                parent[v] = u
                if v == sink:
                    curr = v
                    while curr != source:
                        path.insert(0, curr)
                        curr = parent[curr]
                    path.insert(0, source)
                    return True
    return False


def edmonds_karp(graph, source, sink):
    residual = {u: {v: w for v, w in edges.items()} for u, edges in graph.items()}
    for u in graph:
        for v in graph[u]:
            if u not in residual[v]:
                residual[v][u] = 0

    max_flow = 0
    flow_allocation = {}

    while True:
        parent = {}
        path = []
        if not bfs(residual, source, sink, parent, path):
            break

        path_flow = float("Inf")
        s = sink
        while s != source:
            path_flow = min(path_flow, residual[parent[s]][s])
            s = parent[s]

        max_flow += path_flow

        terminal = None
        store = None
        for node in path:
            if "Термінал" in node:
                terminal = node
            if "Магазин" in node:
                store = node

        if terminal and store:
            if terminal not in flow_allocation:
                flow_allocation[terminal] = {}
            if store not in flow_allocation[terminal]:
                flow_allocation[terminal][store] = 0
            flow_allocation[terminal][store] += path_flow

        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = parent[v]

    return max_flow, flow_allocation


def main():
    graph = {
        "Source": {"Термінал 1": float("inf"), "Термінал 2": float("inf")},
        "Термінал 1": {"Склад 1": 25, "Склад 2": 20, "Склад 3": 15},
        "Термінал 2": {"Склад 3": 15, "Склад 4": 30, "Склад 2": 10},
        "Склад 1": {"Магазин 1": 15, "Магазин 2": 10, "Магазин 3": 20},
        "Склад 2": {"Магазин 4": 15, "Магазин 5": 10, "Магазин 6": 25},
        "Склад 3": {"Магазин 7": 20, "Магазин 8": 15, "Магазин 9": 10},
        "Склад 4": {
            "Магазин 10": 20,
            "Магазин 11": 10,
            "Магазин 12": 15,
            "Магазин 13": 5,
            "Магазин 14": 10,
        },
    }

    for i in range(1, 15):
        graph[f"Магазин {i}"] = {"Sink": float("inf")}

    for i in range(1, 15):
        if f"Магазин {i}" not in graph:
            graph[f"Магазин {i}"] = {}
    graph["Sink"] = {}

    max_flow, flow_allocation = edmonds_karp(graph, "Source", "Sink")

    print(f"Максимальний потік: {max_flow}\n")
    print(f"{'Термінал':<15} | {'Магазин':<15} | {'Фактичний Потік (одиниць)'}")
    print("-" * 55)

    for terminal, stores in sorted(flow_allocation.items()):
        for store, flow in sorted(stores.items(), key=lambda x: int(x[0].split()[1])):
            print(f"{terminal:<15} | {store:<15} | {flow}")


if __name__ == "__main__":
    main()
