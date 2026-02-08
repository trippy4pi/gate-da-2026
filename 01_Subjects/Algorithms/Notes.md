# 💻 Day 5: DSA & Algorithms (GATE DA)

> **Weightage**: ~10-12 Marks | **Key Focus**: Sorting, Hashing, Trees

---

## 1. Data Structures
*   **Arrays/Linked Lists**: Basic storage.
*   **Stacks ($LIFO$)**: Used in Recursion, DFS.
*   **Queues ($FIFO$)**: Used in BFS.
*   **Trees**:
    *   **BST (Binary Search Tree)**: Left < Root < Right. Search $O(h)$.
    *   **Heap**: Complete Binary Tree.
        *   **Max-Heap**: Root $\ge$ Children. $O(1)$ max.
*   **Hashing**: Map keys to values. Collision resolution (Chaining, Open Addressing).

---

## 2. Algorithms
### Sorting
| Algo | Best | Average | Worst | Stable? |
| :--- | :--- | :--- | :--- | :--- |
| **Quick Sort** | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ | No |
| **Merge Sort** | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | Yes |
| **Heap Sort** | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | No |
| **Insertion** | $O(n)$ | $O(n^2)$ | $O(n^2)$ | Yes |

### Graph Algorithms
*   **BFS**: Shortest path in unweighted graph. Use Queue.
*   **DFS**: Cycle detection, Topological Sort. Use Stack/Recursion.
*   **Dijkstra**: Shortest path in weighted graph (Non-negative edges). Priority Queue ($O(E \log V)$).

---

## 3. Complexity Analysis
*   **Big-O ($O$)**: Upper Bound (Worst Case).
*   **Omega ($\Omega$)**: Lower Bound (Best Case).
*   **Theta ($\Theta$)**: Tight Bound (Exact).

**Master Theorem**: Used for recurrences $T(n) = a T(n/b) + f(n)$.
1.  If $f(n)$ is smaller (polynomially), $T(n) = \Theta(n^{\log_b a})$.
2.  If $f(n)$ is similar, $T(n) = \Theta(n^{\log_b a} \log n)$.
3.  If $f(n)$ is larger, $T(n) = \Theta(f(n))$.

---
### 🧪 Practice Question Tip
**Q**: Worst case time complexity to build a Heap from $n$ elements?
**Sol**: **$O(n)$**, NOT $O(n \log n)$. (Using optimized build-heap, not item-by-item insertion).
