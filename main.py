import sys
import random

sys.setrecursionlimit(100000)


def generate_tree(n):
    edges = []
    for i in range(1, n):
        parent = random.randint(0, i - 1)
        edges.append((parent, i))
    return edges


def build_tree(n, edges):
    adj = [[] for _ in range(n)]

    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    tree = [[] for _ in range(n)]
    visited = [False] * n

    def dfs(u):
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                tree[u].append(v)
                dfs(v)

    dfs(0)
    return tree


def print_tree(tree, node=0, prefix="", is_last=True):
    connector = "└── " if is_last else "├── "
    print(prefix + connector + str(node))

    prefix += "    " if is_last else "│   "

    for i, child in enumerate(tree[node]):
        last = i == len(tree[node]) - 1
        print_tree(tree, child, prefix, last)


def print_relations(tree):
    print("\nRelations (children / grandchildren)\n")

    for u in range(len(tree)):

        children = tree[u]

        grandchildren = []
        for c in children:
            grandchildren.extend(tree[c])

        print(f"Vertex {u}")
        print("  children:", children)
        print("  grandchildren:", grandchildren)
        print()


def mis(u, tree, memo):
    if memo[u] != -1:
        return memo[u]

    print(f"\nProcessing vertex {u}")

    take = 1
    print("  take =", u)

    for child in tree[u]:
        for g in tree[child]:
            val = mis(g, tree, memo)
            print(f"    + I[{g}] = {val}")
            take += val

    skip = 0
    print("  skip =", u)

    for child in tree[u]:
        val = mis(child, tree, memo)
        print(f"    + I[{child}] = {val}")
        skip += val

    memo[u] = max(take, skip)

    print(f"  RESULT I[{u}] = max({take}, {skip}) = {memo[u]}")

    return memo[u]


def restore(u, tree, memo, result):
    take = 1
    for child in tree[u]:
        for g in tree[child]:
            take += memo[g]

    skip = 0
    for child in tree[u]:
        skip += memo[child]

    if take >= skip:

        print(f"Choose vertex {u}")
        result.append(u)

        for child in tree[u]:
            for g in tree[child]:
                restore(g, tree, memo, result)

    else:

        print(f"Skip vertex {u}")

        for child in tree[u]:
            restore(child, tree, memo, result)


def read_tree_from_file(filename):
    with open(filename) as f:
        n = int(f.readline().strip())
        edges = []

        for line in f:
            if line.strip():
                u, v = map(int, line.split())
                edges.append((u, v))

    return n, edges


def main():

    print("1 - Generate random tree")
    print("2 - Read tree from file")

    mode = input("Choose option: ")

    if mode == "1":

        n = int(input("Number of vertices: "))
        edges = generate_tree(n)

    elif mode == "2":

        filename = input("Enter filename: ")
        n, edges = read_tree_from_file(filename)

    else:
        print("Wrong option")
        return

    print("\nEdges:")
    for e in edges:
        print(e)

    tree = build_tree(n, edges)

    print("\nTree structure (ASCII):\n")
    print_tree(tree)

    print_relations(tree)

    memo = [-1] * n

    print("\n===== MIS CALCULATION =====")
    size = mis(0, tree, memo)

    result = []

    print("\n===== RESTORE SOLUTION =====")
    restore(0, tree, memo, result)

    print("\n===== RESULT =====")
    print("MIS size:", size)
    print("Vertices in MIS:", result)


if __name__ == "__main__":
    main()
