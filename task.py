class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        islands_count = 0

        #Функція DFS
        def dfs(r, c):
            #Умови виходу (вихід за межі матриці або якщо це вода '0')
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == '0':
                return

            #Це In-place захист від нескінченних циклів
            grid[r][c] = '0'

            #Викликаємо dfs рекурсивно для 4-х сусідніх напрямків
            dfs(r + 1, c)  #вниз
            dfs(r - 1, c)  #вгору
            dfs(r, c + 1)  #вправо
            dfs(r, c - 1)  #вліво

        #Головний лінійний прохід по матриці
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    #Новий острів
                    islands_count += 1
                    #Запускаємо Flood Fill
                    dfs(r, c)

        return islands_count


#Тестування алгоритму
sol = Solution()

print("Перевірка алгоритму Number of Islands")

#Приклад 1
grid1 = [
    ["1", "1", "1", "1", "0"],
    ["1", "1", "0", "1", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "0", "0", "0"]
]
print(f"Приклад 1 -> Output: {sol.numIslands(grid1)}")

#Приклад 2
grid2 = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"]
]
print(f"Приклад 2 -> Output: {sol.numIslands(grid2)}")