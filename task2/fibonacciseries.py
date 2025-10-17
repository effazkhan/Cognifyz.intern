def fibonacci_sequence(n):
    a, b = 0, 1
    sequence = []
    
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    
    return sequence

# User input
terms = int(input("Enter number of terms: "))
print("Fibonacci Sequence:")
print(fibonacci_sequence(terms))


