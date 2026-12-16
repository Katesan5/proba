def min_deletions_wagner_fischer(s):
    r = s[::-1]
    n = len(s)
    d = [[0] * (n + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        d[i][0] = i
        d[0][i] = i

    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if s[i - 1] == r[j - 1]:
                d[i][j] = d[i - 1][j - 1]
            else:
                d[i][j] = min(d[i - 1][j], d[i][j - 1]) + 1

    return d[n][n] // 2


def restore_palindrome(s):
    n = len(s)
    if n == 0:
        return ""

    p = [[0] * n for _ in range(n)]
    for i in range(n):
        p[i][i] = 1

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                p[i][j] = p[i + 1][j - 1] + 2
            else:
                p[i][j] = max(p[i + 1][j], p[i][j - 1])

    left, right = 0, n - 1
    first_half, second_half = [], []

    while left <= right:
        if s[left] == s[right]:
            first_half.append(s[left])
            if left != right:
                second_half.append(s[right])
            left += 1
            right -= 1
        elif p[left + 1][right] >= p[left][right - 1]:
            left += 1
        else:
            right -= 1

    return "".join(first_half + second_half[::-1])


s = "POHTTLOPS"
count = min_deletions_wagner_fischer(s)
result = restore_palindrome(s)
print("Исходная строка:", s)
print("Полученный палиндром:", result)
print("Количество удалений:", count)


def solve_maze(field):
    n = len(field)
    dp = [[None] * n for _ in range(n)]
    parent = [[None] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if field[i][j] == "#":
                continue

            if i == 0 and j == 0:
                dp[i][j] = field[i][j]
                continue

            candidates = []
            if i > 0 and dp[i - 1][j] is not None:
                candidates.append((dp[i - 1][j], (i - 1, j)))
            if j > 0 and dp[i][j - 1] is not None:
                candidates.append((dp[i][j - 1], (i, j - 1)))

            if not candidates:
                continue

            best_value, best_cell = max(
                candidates, key=lambda item: item[0]
            )
            dp[i][j] = best_value + field[i][j]
            parent[i][j] = best_cell

    if dp[n - 1][n - 1] is None:
        return None, [], dp

    path = []
    i, j = n - 1, n - 1
    while True:
        path.append((i + 1, j + 1))
        if i == 0 and j == 0:
            break
        i, j = parent[i][j]

    path.reverse()
    return dp[n - 1][n - 1], path, dp


field = [
    [0, 4, 0, "#", 2],
    [2, 1, 3, 2, 0],
    [1, "#", 5, "#", 6],
    [3, 2, 1, 4, 1],
    [0, 1, "#", 3, 2]
]

maximum, path, dp = solve_maze(field)
print("\nТаблица динамического программирования:")
for row in dp:
    print(row)

if maximum is None:
    print("Маршрут до выхода отсутствует.")
else:
    print("Максимум драгоценностей:", maximum)
    print("Оптимальный маршрут:")
    for cell in path:
        print(cell)