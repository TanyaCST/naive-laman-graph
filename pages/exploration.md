# Exploration: Theoretically Optimal Laman Verification Algorithm

## Gabow and Westermann's algorithm: O(n * sqrt(nlog(n)) + m)
This paper *Forests, Frames, and Games: Algorithms for Matroid Sums and Applications* by Harold N. Gabow and Herbert H. Westermann is the foundation of the following paper. In this paper, Gabow and Westermann proposes that the Laman graph verification problem, defined as generic independence problem in this paper, can be solve with O(n * sqrt(nlog(n)) + m) complexity using matriod sum and the concept of clumpless, where n stands for the number of vertices, and m stands for the number of edges.

There are papers referring to Gabow and Westermann's theorem, but after skimming through them, I think the reason why all these algorithms are not widely implemented is in common.

### Some definitions
- Matroid
    - A matroid is a structure that abstracts and generalizes the notion of linear independence in vector spaces. The paper uses the definition of matroid in terms of independent set
    - In this paper, we discuss about graphic matroid. A graphic matroid of a graph G has elements the edges of G. Given that G is a finite undirected graph, its independent sets are the forest of G.
- Matroid Sum
    - For natroids $M_i$ where $i = 1, ... k$, on the same set S, the matroid sum of all M_i where $i = 1,...,k$ is a matroid M in S whose independent set is the union of all the independent sets of M_i where $i = 1,...,k$.
- Clump
    - A set L is is the clump of matroid M if it can be partitioned into sets $L_i$ where $i = 1,...,k$, with $L_i$ independent in $M_i$ and $L \subset span(L_i, M)$.


### Logic of their algorithm

Gabow and Westermann proposes that A set A is generic independent if and only if it is clumpless for the matroid sum of G $G \vee G$. 

To summarize it into a 
- Partition G into 2 forests
    - Find a partition of G into 2 forest
    - Find augmenting path to rearrange the partition if the previous partition is not desired.
        - The augmenting path is found in the order of cyclic scanning, which is similar with breadth-first scanning (BFS) but slightly more efficient.
- Check whether any clumps exist in this partition

## Daescu and Kurdia's Algorithm: O(Tst(n) + n log n)

Daescu and Kurdia's Algorithm is developed based on Gabow and Westermann's algorithm. In their work, they proposed a O(Tst(n) + n log n) time algorithm. Tst(n) is the time complexity for an algorithm to extract two edge disjoint spanning trees from a graph with n vertices and 2n−2 edges, or decide that no such trees exist.

### Logic of their algorithm

- Decompose the graph G into 2 disjoint spanning trees with a black box algorithm. 
    - This algorithm can be any algorithm that can divide a graph into 2 spanning tree
- Check whether the partitioned trees follow red black hierarchy (RBH).
    - Red black hierarchy satisfies that
        - The root of the tree has exactly two children
        - A vertex is the only child of its parent if and only if it is a leaf
        - For any cross edge (the edge that connects different parts of the hierarchy), its endpoints have the same grandparent but diﬀerent parents in the tree
        - Cross edges connect all grandchildren of a vertex and form a tree
    - RBH can be completed in O(nlog(n)) time by using DFS to traverse through each tree and segment tree
        - The graph G is decomposed into 2 trees, 1 red, 1 black.
        - DFS is used to traverse one of the trees and marks the start and finishing time for each vertex.
        - Then, segment tree is used to identify cross edges based on the start and finishing time of vertices in red tree and the list of vertices in black tree.
- If 2 spanning trees are sharing all vertices but not edges, it is a Laman graph

## Why aren't these algorithm widely implemented?

Based on my understanding of these algorithms, Gabow and Westermann's algorithm includes a lot of advanced mathematical concepts, such as matroid, matroid sum, and clumps that are difficult to convey in terms of programming. Indeed the concepts themselves are difficult to understand, and it is challenging for the programmers to choose the appropriate data structure for implementation. Complex data structure might also cause potential issues in maintainence and hence making this algorithm undesireable for implementation. Daescu and Kurdia's Algorithm seems more approachable, but the complexity for optimal spanning tree decomposition algorithm, based on the paper is $O(n^{\frac{3}{2}})$ at that time (2008). The total complexity $O(n^{\frac{3}{2}}+ n log n)$ might not achieve better computational performance in real-life application.