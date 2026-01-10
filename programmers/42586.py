def solution(progresses, speeds):
  from math import ceil

  answer = []
  while progresses:
    p_first = progresses.pop(0)
    s_first = speeds.pop(0)

    for _ in range(len(progresses)):
      p_next = progresses.pop(0)
      s_next = speeds.pop(0)

      progresses.append(p_next + (s_next * ceil((100 - p_first) / s_first)))
      speeds.append(s_next)

    count = 1
    for _ in range(len(progresses)):
      if progresses[0] >= 100:
        count += 1
        progresses.pop(0)
        speeds.pop(0)
      else:
        break
    answer.append(count)

  return answer

print(solution([93, 30, 55], [1, 30, 5]))
print(solution([95, 90, 99, 99, 80, 99], [1, 1, 1, 1, 1, 1]	))
