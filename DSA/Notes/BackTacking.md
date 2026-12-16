Backtracking vs Recursion

Backtracking uses recursion to explore different possibilities.
Recursion explores all possible paths, without worrying about whether they are valid until the end. Backtracking: Explores only feasible paths, pruning invalid ones as soon as they are detected.

Example - N Queens Problem
In the N-Queens problem, the goal is to place N queens on an N×N chessboard so that no two queens attack each other.

When to Use Backtracking
Constraint satisfaction problems: When you need to build a solution step by step and must satisfy certain conditions (e.g., N-Queens, Sudoku, Rat in a Maze).
Search problems: When the solution space is large, but invalid or infeasible branches can be pruned early.
Multiple solutions: When you need to explore all possible valid solutions, not just one.
Combinatorial problems: When you must generate all valid combinations, permutations, or subsets under constraints.

When Not to Use Backtracking
Greedy or DP fits better: If the problem can be solved directly using a greedy strategy or dynamic programming, backtracking is overkill.
No pruning possible: If all branches must be explored anyway (no constraints to cut early), brute force or iterative methods may be simpler.
Large input size: Backtracking can be exponential in time. For very large inputs without strong pruning opportunities, it becomes impractical.
Single optimal solution: If the task only needs one best solution with clear optimization criteria, algorithms like DP, greedy, or graph search may be faster.
Standard Backtracking Problems
N-Queen Problem
Solve Sudoku
M-coloring problem
Rat in a Maze
The Knight's tour problem
Permutation of given String