# Q5. Function Returns None Unexpectedly
# Bug: the function stored the answer in result but never returned it.

def classify(n):
    if n > 0:
        result = "Positive"
    elif n < 0:
        result = "Negative"
    else:
        result = "Zero"
    return result

print(classify(5))  # Positive