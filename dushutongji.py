# D05 讀數小統計
readings = [1.0, 1.5, 2.1, 3.8, 2.4, 0.9, 0.3, 1.2, 1.0]

first_val = readings[0]
last_val = readings[-1]
count = len(readings)
max_val = max(readings)
min_val = min(readings)

print(f"第一筆 {first_val}，最後一筆 {last_val}")
print(f"共 {count} 筆")
print(f"最大 {max_val}，最小 {min_val}")