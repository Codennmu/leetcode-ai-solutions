# 🧩 Sliding Puzzle Solver (LeetCode 773)

## 🚀 Overview
This project implements a solution to the Sliding Puzzle problem using **Breadth-First Search (BFS)**.

The goal is to transform an initial board configuration into the target state using the minimum number of moves.

---

## 🧠 Algorithm
We model the puzzle as a graph:
- Each board state → node
- Each move → edge

We apply:
👉 BFS to guarantee shortest path

---

## ⚙️ Features
- Efficient BFS-based solution
- State-space exploration
- Cycle detection using visited set
- Clean modular implementation

---

## ▶️ How to Run

```bash
python solution.py
```

---

## 🧪 Run Tests

```bash
python test_cases.py
```

---

## 🔮 Future Work
- Implement A* optimization
- Add visualization
- Extend to 8-puzzle (3x3)
