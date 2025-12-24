def solution(nums):
    l = len(nums)
    set_l = len(set(nums))

    return l // 2 if l < set_l else set_l

if __name__ == "__main__":
    print(solution([1, 2, 3, 4, 3]))
