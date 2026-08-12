total = sum(row["amount"] for row in sales)

print(f"総売上：{total:,}円")
print(f"件数：{len(sales)}件")
print(f"1件あたり：{total / len(sales):,.0f}円")
