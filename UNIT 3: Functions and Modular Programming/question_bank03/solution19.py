# Q19. Safe Division with Default and Type Hints

def safe_divide(a: float, b: float, default: float = 0.0) -> float:
    if b == 0:
        return default
    return a / b

print(safe_divide(10, 2))  # 5.0
print(safe_divide(10, 0))  # 0.0