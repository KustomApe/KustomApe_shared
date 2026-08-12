from datetime import date

d = date(2026, 7, 30)
filename = f"report_{d.strftime('%Y%m%d')}.csv"

print(filename)
