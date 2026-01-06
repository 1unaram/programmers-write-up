def solution(phone_book):
  answer = True

  phone_book.sort()
  phone_book_dict = {}

  for pb in phone_book:
    for i in range(len(pb)):
      if pb[:i] in phone_book_dict:
        return False
    phone_book_dict[pb] = True

  return answer

if __name__ == "__main__":
  print(solution(["119", "97674223", "1195524421"]))
  print(solution(["123","456","789"]))
  print(solution(["12","123","1235","567","88"]))

