from datetime import datetime

dt = datetime(2026, 7, 30, 14, 30, 0)

print(dt.strftime("%Y年%m月%d日 %H:%M"))
print(dt.strftime("%Y-%m-%d"))
print(dt.strftime("%A"))
