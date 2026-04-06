from solution import SlidingPuzzleSolver

solver = SlidingPuzzleSolver()

tests = [
    ([[1,2,3],[4,0,5]], 1),
    ([[1,2,3],[5,4,0]], -1),
    ([[4,1,2],[5,0,3]], 5)
]

for i, (board, expected) in enumerate(tests):
    result = solver.solve(board)
    print(f"Test {i+1}: {'PASS' if result == expected else 'FAIL'}")
