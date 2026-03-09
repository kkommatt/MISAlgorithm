# Maximum Independent Set in a Tree (MIS)

## Description

This project implements an algorithm for finding the **Maximum Independent Set (MIS)** in a **tree** using **dynamic programming on trees**.

An **independent set** is a set of vertices in a graph such that **no two vertices are adjacent**.

The goal is to find the **largest possible independent set**.

The implementation follows the formula:

```
I[u] = max(
    1 + Σ I[w] for w ∈ grandchildren(u),
    Σ I[w] for w ∈ children(u)
)
```

Where:

* `I[u]` – size of the maximum independent set in the subtree rooted at `u`
* If we **take vertex u**, we cannot take its children but can take its **grandchildren**
* If we **skip vertex u**, we may take its **children**

The program also reconstructs the vertices that belong to the MIS.

---

# Features

* Find **Maximum Independent Set in a tree**
* Tree can be **randomly generated**
* Tree can be **read from a file**
* ASCII visualization of the tree structure
* Display of **children and grandchildren relationships**
* Step-by-step demonstration of the algorithm
* Reconstruction of vertices included in the MIS

---

# Project Structure

```
.
├── main.py
├── tree_small.txt
├── tree_medium.txt
├── tree_big.txt
└── README.md
```

---

# Input Formats

## 1. Random Tree Generation

The program can generate a random tree with `n` vertices.

Example:

```
1 - Generate random tree
2 - Read tree from file
Choose option: 1
Number of vertices: 10
```

---

## 2. Reading Tree From File

Tree is represented as:

```
n
u1 v1
u2 v2
...
u(n-1) v(n-1)
```

Where:

* `n` – number of vertices
* each line represents an **edge**

Example file:

```
7
0 1
0 2
1 3
1 4
2 5
2 6
```

---

# Example Trees

## tree_small.txt

```
7
0 1
0 2
1 3
1 4
2 5
2 6
```

Structure:

```
0
├──1
│  ├──3
│  └──4
└──2
   ├──5
   └──6
```

---

## tree_medium.txt

```
12
0 1
0 2
1 3
1 4
2 5
2 6
3 7
3 8
4 9
6 10
6 11
```

---

## tree_big.txt

```
18
0 1
0 2
0 3
1 4
1 5
2 6
2 7
3 8
3 9
4 10
4 11
6 12
6 13
7 14
8 15
9 16
9 17
```

---

# Example Output

```
Tree structure (ASCII):

└── 0
    ├── 1
    │   ├── 3
    │   └── 4
    └── 2
        ├── 5
        └── 6
```

Algorithm steps:

```
Processing vertex 0
take = 1 + I[3] + I[4] + I[5] + I[6]
skip = I[1] + I[2]
```

Final result:

```
MIS size: 5
Vertices in MIS: [0, 3, 4, 5, 6]
```

---

# Algorithm Complexity

Time Complexity:

```
O(V)
```

Memory Complexity:

```
O(V)
```

Where `V` is the number of vertices.

---

# How to Run

```
python main.py
```

Then choose:

```
1 - Generate random tree
2 - Read tree from file
```

---

# Requirements

* Python **3.8+**
* No external libraries required
