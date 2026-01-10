n = int(input())

nums = []
stack = []
result = []

for _ in range(n):
  nums.append(int(input()))

idx = 0
current = 1

while idx < n:
  target = nums[idx]

  while current <= target:
    stack.append(current)
    result.append('+')
    current += 1

  if stack and stack[-1] == target:
    stack.pop()
    result.append('-')
    idx += 1
  else:
    print("NO")
    exit()

for r in result:
  print(r)


'''
n i
4 1 -> push [1]
4 2 -> push [1, 2]
4 3 -> push [1, 2, 3]
4 4 -> push pop 4 [1, 2, 3]
3 5 -> pop 3 [1, 2]
6 5 -> push [1, 2, 5]
6 6 -> push pop 6 [1, 2, 5]
8 7 -> push [1, 2, 5, 7]
8 8 -> push pop 8 [1, 2, 5, 7]
7 9 -> pop 7 [1, 2, 5]
5 9 -> pop 5 [1, 2]
2 9 -> pop 2 [1]
1 9 -> pop 1 []

'''

'''
n i
1 1 -> push pop 1 []
2 2 -> push pop 2 []
5 3 -> push [3]
5 4 -> push [3, 4]
5 5 -> push pop 5 [3, 4]
3 6 -> pop
'''
