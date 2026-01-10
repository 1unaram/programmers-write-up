def solution(answers):
  p1 = [1,2,3,4,5]
  p2 = [2,1,2,3,2,4,2,5]
  p3 = [3,3,1,1,2,2,4,4,5,5]
  p_answer = [0,0,0]

  for i, answer in enumerate(answers):
    if p1[i % len(p1)] == answer:p_answer[0] = p_answer[0] + 1
    if p2[i % len(p2)] == answer:p_answer[1] = p_answer[1] + 1
    if p3[i % len(p3)] == answer:p_answer[2] = p_answer[2] + 1

  return [i + 1 for i, value in enumerate(p_answer) if value == max(p_answer)]

if __name__ == "__main__":
  print(solution([1,2,3,4,5]))
  print(solution([1,3,2,4,2]))
