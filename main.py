dictionary = {
    [1,2]: "List" # TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
}

print(dictionary)
print(dictionary[[1,2]])