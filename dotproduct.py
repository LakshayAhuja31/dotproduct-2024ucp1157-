def dot_product(a, b):
    dot = 0
    for i in range(len(a)):
        dot += a[i] * b[i]
    return dot

n = int(input("Enter size of vectors: "))

print("Enter elements of vector A:")
a = [int(input()) for _ in range(n)]

print("Enter elements of vector B:")
b = [int(input()) for _ in range(n)]

result = dot_product(a, b)
print("Dot Product =", result)

# Your Buddy THis Side
