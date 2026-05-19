num_terms = input("How many terms of the power series do you want?")
num_terms_int = int(num_terms)

for i in range(1, num_terms_int + 1):
    result = i ** i
print(result)