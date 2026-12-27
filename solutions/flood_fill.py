"""733. Flood Fill (Easy)

Approach: DFS from the starting pixel, recolouring connected
pixels that share the original colour. Copy the image first so
the input is not mutated.
Time: O(n * m)  Space: O(n * m) worst-case recursion
"""


def flood_fill(image, sr, sc, color):
    rows, cols = len(image), len(image[0])
    original = image[sr][sc]
    result = [row[:] for row in image]
    if original == color:
        return result

    def dfs(r, c):
        if not (0 <= r < rows and 0 <= c < cols):
            return
        if result[r][c] != original:
            return
        result[r][c] = color
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    dfs(sr, sc)
    return result
