N = int(input())
own_cards = list(map(int, input().split()))
M = int(input())
target_cards = list(map(int, input().split()))

card_dict = {}

for oc in own_cards:
  if oc in card_dict:
    card_dict[oc] += 1
  else:
    card_dict[oc] = 1

for tc in target_cards:
  if tc in card_dict:
    print(card_dict[tc], end=" ")
  else:
    print("0", end=" ")
