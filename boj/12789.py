import sys

N = int(sys.stdin.readline())
students = list(map(int, sys.stdin.readline().split()))

stack = []

idx = 0
next_student = 1

while idx < N or stack:
  if idx < N and students[idx] == next_student:
    idx += 1
    next_student += 1
  elif stack and stack[-1] == next_student:
    stack.pop()
    next_student += 1
  elif idx < N:
    stack.append(students[idx])
    idx += 1
  else:
    print("Sad")
    exit()

print("Nice")


