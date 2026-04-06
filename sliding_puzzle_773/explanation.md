# 🧩 Sliding Puzzle (LeetCode 773)

## 📌 Problem
Given a 2x3 board, return the minimum number of moves required to reach the target state:
123450

## 🧠 Intuition
Each board configuration is treated as a state in a graph.  
Each move corresponds to an edge between states.

Since we want the shortest path, we use **Breadth-First Search (BFS)**.

---

## ⚙️ Approach

1. Convert board into string representation
2. Use BFS to explore all possible states
3. Track visited states to avoid cycles
4. Stop when target state is reached

---

## 🔑 Key Concept

This problem is a **state-space search problem**, similar to:

- 8-puzzle
- AI planning problems

---

## ⏱ Complexity

Time Complexity: O(N!)  
Space Complexity: O(N!)

---

## 🎯 Learning Outcome

- BFS on state space
- Graph representation of problems
- Optimal path finding
