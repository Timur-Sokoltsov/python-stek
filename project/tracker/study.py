# 1
for i in range(1, 11):
    print(i)

# 2
total = 0
num = 0
while num != 101:
    num += 1
    total += num
print(total)

# 3
#не понятно что сделать

# 4
text = input().lower()
dic = 'aeiou'
count = 0
for i in text:
    if i in dic:
        count += 1
    else:
        continue

print(count)

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
    


