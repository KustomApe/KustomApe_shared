def factorial_trace(n, depth=0):
    indent = "  " * depth
    print(f"{indent}factorial({n}) 呼び出し")

    if n <= 1:
        print(f"{indent}→ 1 を返す")
        return 1

    result = n * factorial_trace(n - 1, depth + 1)
    print(f"{indent}→ {result} を返す")
    return result


factorial_trace(3)
