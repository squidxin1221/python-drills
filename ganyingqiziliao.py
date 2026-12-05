# D02 感測器要存多少資料？
reads_per_sec = 50
axes_per_read = 3
seconds = 3
g_value = 2.5
gravity = 9.8

total_reads = reads_per_sec * seconds
total_numbers = total_reads * axes_per_read
acceleration_ms2 = g_value * gravity

print(f"{seconds} 秒讀 {total_reads} 次")
print(f"共 {total_numbers} 個數字")
print(f"{g_value} g = {acceleration_ms2} m/s²")