eng_num = int(input())
eng_set = set(input().split())
frn_num = int(input())
frn_set = set(input().split())

result_set = eng_set.symmetric_difference(frn_set)

print(len(result_set))
