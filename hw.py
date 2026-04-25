data={'a', 1, 'b', 2, 'c', 1, 'd', 3, 'e', 1}

value=1
frequency=sum(1 for v in data.intersection ()if v ==value)
print(frequency)