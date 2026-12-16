print('"%10s"' % "hi")
print('"%-10s"' % "hi")

print("=" * 10)

print('"{0:<10}"'.format("hi"))
print('"{0:^10}"'.format("hi"))
print('"{0:>10}"'.format("hi"))

print('"{0::^10}"'.format("hi"))


print("=" * 10)

hi = "hi"
print(f'"{hi:<10}"')
print(f'"{hi:^10}"')
print(f'"{hi:>10}"')

print(f'"{"hi"::^10}"')