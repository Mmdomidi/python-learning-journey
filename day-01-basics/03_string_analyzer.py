input1 = input ('Enter you text:')

print(f'Clean text: {input1.strip()}')
print(f'Characters: {len(input1)}')
print(f'Words: {len(input1.split())}')
print(f'Words: {input1.split()}')
print(f'python cont {input1.count("Python")}')
print(input1.startswith(input1))

