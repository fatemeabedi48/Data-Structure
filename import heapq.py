import heapq

# چهار جهت (بالا، پایین، چپ، راست)
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def dijkstra(n, m, matrix, start, goal):
    # هزینه‌های رسیدن به هر خانه (ایجاد یک ماتریس بزرگ با مقدار بی‌نهایت)
    inf = float('inf')
    dist = [[inf] * m for _ in range(n)]
    dist[start[0]][start[1]] = 0
    
    # صف اولویت برای پیاده‌سازی دایکسترا
    pq = [(0, start[0], start[1])]  # (هزینه، x، y)
    
    while pq:
        current_dist, x, y = heapq.heappop(pq)

        # اگر به مقصد رسیدیم، هزینه نهایی را بر می‌گردانیم
        if (x, y) == goal:
            return current_dist

        # اگر هزینه فعلی بیشتر از هزینه ذخیره شده باشد، ادامه نمی‌دهیم
        if current_dist > dist[x][y]:
            continue

        # بررسی چهار جهت (بالا، پایین، چپ، راست)
        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            # اگر موقعیت جدید در مرزهای ماتریس باشد
            if 0 <= nx < n and 0 <= ny < m:
                # اگر این خانه ممنوع الورود نباشد
                if matrix[nx][ny] != 'W':
                    # محاسبه هزینه جدید
                    new_dist = current_dist + (matrix[nx][ny] if isinstance(matrix[nx][ny], int) else 0)
                    
                    # اگر هزینه جدید کمتر از هزینه قبلی است، به صف اضافه می‌کنیم
                    if new_dist < dist[nx][ny]:
                        dist[nx][ny] = new_dist
                        heapq.heappush(pq, (new_dist, nx, ny))

    # اگر مسیری به مقصد وجود نداشت
    return -1

# خواندن ورودی
n, m = map(int, input().split())
matrix = []
start = goal = None

for i in range(n):
    row = input().split()
    for j in range(m):
        if row[j] == 'S':
            start = (i, j)
            row[j] = 0  # هزینه شهر شاهرود صفر است
        elif row[j] == 'G':
            goal = (i, j)
            row[j] = 0  # هزینه شهر عباس صفر است
        elif row[j] == 'W':
            row[j] = 'W'  # درخت‌هایی که نمی‌توان وارد شد
        else:
            row[j] = int(row[j])  # عوارض شهر‌ها
    matrix.append(row)

# اجرای دایکسترا برای پیدا کردن کمترین هزینه
result = dijkstra(n, m, matrix, start, goal)
print(result)
