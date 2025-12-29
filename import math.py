import math

# محاسبه فاصله اقلیدسی بین دو نقطه
def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

# جستجوی عمق برای پیدا کردن تعداد گاوهای قابل دسترسی از گاو i
def dfs(graph, visited, node):
    visited[node] = True
    count = 1  # گاو خودی نیز حساب می‌شود
    for neighbor in graph[node]:
        if not visited[neighbor]:
            count += dfs(graph, visited, neighbor)
    return count

def main():
    n = int(input())  # تعداد گاوها
    cows = []
    
    # خواندن موقعیت‌ها و شعاع‌های گاوها
    for i in range(n):
        x, y, r = map(int, input().split())
        cows.append((x, y, r))
    
    # ساخت گراف
    graph = [[] for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            if i != j:
                xi, yi, ri = cows[i]
                xj, yj, rj = cows[j]
                if distance(xi, yi, xj, yj) <= ri:
                    graph[i].append(j)
    
    # پیدا کردن بیشترین تعداد گاوهای قابل دسترسی از هر گاو
    max_accessible = 0
    visited = [False] * n
    for i in range(n):
        visited = [False] * n
        accessible_count = dfs(graph, visited, i)
        max_accessible = max(max_accessible, accessible_count)
    
    print(max_accessible)

# اجرا
if __name__ == "__main__":
    main()
