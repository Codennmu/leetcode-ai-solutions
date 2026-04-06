from collections import deque

class SlidingPuzzleSolver:
    def __init__(self):
        self.target = "123450"
        self.neighbors = {
            0: [1, 3],
            1: [0, 2, 4],
            2: [1, 5],
            3: [0, 4],
            4: [1, 3, 5],
            5: [2, 4]
        }

    def solve(self, board):
        start = ''.join(str(num) for row in board for num in row)

        queue = deque([(start, 0)])
        visited = {start}

        while queue:
            state, steps = queue.popleft()

            if state == self.target:
                return steps

            zero_index = state.index('0')

            for nxt in self.neighbors[zero_index]:
                new_state = list(state)
                new_state[zero_index], new_state[nxt] = new_state[nxt], new_state[zero_index]
                new_state = ''.join(new_state)

                if new_state not in visited:
                    visited.add(new_state)
                    queue.append((new_state, steps + 1))

        return -1


if __name__ == "__main__":
    solver = SlidingPuzzleSolver()

    board = [[1, 2, 3], [4, 0, 5]]
    result = solver.solve(board)

    print("Minimum moves:", result)
