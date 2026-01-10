def solution(n, lost, reserve):
  students = [1] * n
  lost.sort()
  reserve.sort()

  for l in lost:
    students[l - 1] -= 1
  for r in reserve:
    students[r - 1] += 1

  for i in lost:
    if students[i - 1] > 0 :continue

    if i - 1 != 0 and students[i - 1 - 1] > 1:
      students[i - 1 - 1] -= 1
      students[i - 1] += 1
    elif i - 1 != n - 1 and students[i - 1 + 1] > 1:
      students[i - 1 + 1] -= 1
      students[i - 1] += 1

  return sum(1 for s in students if s > 0)

'''
1 0 2 0 2
-> 1 0 1 1 2

2 0 2 0 1

1 0 2 0 1
-> 1 1 1 0 1

2 1 0
-> 2 1 0

'''


if __name__ == "__main__":
  print(solution(5, [2,4], [1,3,5]))
  print(solution(5, [2,4], [3]))
  print(solution(3, [3], [1]))
  print(solution(4, [2,3], [3,4]))
