def solution(clothes):

  clothes_dict = {}
  for name, type in clothes:
    if type in clothes_dict:
      clothes_dict[type].append(name)
    else:
      clothes_dict[type] = [name]

  if len(clothes_dict.items()) == 1:
    values_list = list(clothes_dict.values())
    return len(values_list[0])

  answer = 1
  for key, value in clothes_dict.items():
    answer *= (len(value) + 1)

  return answer - 1

if __name__ == "__main__":
  print(solution([["yellow_hat", "headgear"], ["blue_sunglasses", "eyewear"], ["green_turban", "headgear"]]))
  print(solution([["crow_mask", "face"], ["blue_sunglasses", "face"], ["smoky_makeup", "face"]]))
