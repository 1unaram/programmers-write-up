import sys


class Stack:
  def __init__(self):
    self.stack = [0] * 1000000
    self.top = -1

  def push(self, X):
    self.top += 1
    self.stack[self.top] = X

  def pop(self):
    print(self.stack[self.top] if self.top > -1 else -1)
    self.top -= (1 if self.top > -1 else 0)

  def size(self):
    print(self.top + 1 if self.top > -1 else 0)

  def empty(self):
    print(0 if self.top > -1 else 1)

  def print_top(self):
    print(self.stack[self.top] if self.top > -1 else -1)

N = int(sys.stdin.readline())
s = Stack()
for _ in range(N):
  cmds = list(map(int, sys.stdin.readline().split()))

  if cmds[0] == 1:
    s.push(cmds[1])
  elif cmds[0] == 2:
    s.pop()
  elif cmds[0] == 3:
    s.size()
  elif cmds[0] == 4:
    s.empty()
  elif cmds[0] == 5:
    s.print_top()


