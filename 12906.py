def solution(arr):
  prev = -1
  new_arr = []
  for a in arr:
    if a != prev:
      new_arr.append(a)

    prev = a

  return new_arr

if __name__ == "__main__":
  print(solution([1,1,3,3,0,1,1]))
