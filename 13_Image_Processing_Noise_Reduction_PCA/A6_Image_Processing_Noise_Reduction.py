grid = [
    [50, 52, 255, 51, 50],
    [51, 50, 52, 50, 49],
    [50, 0,  51, 52, 50],
    [49, 51, 50, 255, 51],
    [50, 50, 49, 50, 52]
]

rows, cols = len(grid), len(grid[0])

for _ in range(3):
    new_grid = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            neighbors = [
                grid[i][j]
                for i in range(max(0, r - 1), min(rows, r + 2))
                for j in range(max(0, c - 1), min(cols, c + 2))
            ]
            neighbors.sort()
            new_grid[r][c] = neighbors[len(neighbors) // 2]
    grid = new_grid

print("Denoised Image Grid:")
for row in grid:
    print(row)
