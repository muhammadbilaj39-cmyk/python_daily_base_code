# nums = [1, 2, 3,4,5]
# nums.pop()
# print(nums)
#
# nums = [1,2,3,4]
# nums.pop()
# print(nums)
#
# nums= [1,2,4,6,8,9,]
# nums.pop()
# print(nums)
#
nums= []
nums.append(6)
nums.append(7)
nums.append(8)
print(nums)

nums= []
nums.append(1000)
nums.append(2000)
print(nums)


nums = [1, 2, 3]
nums.insert(0, 10)
print(nums)

nums=[1,2,3,4,5]
nums.extend([6,7,8,9])
print(nums)

nums=[1,2,3,4,5]
nums.remove(4)
print(nums)

nums=[1,2,3,4,5]
nums.pop(2)
print(nums)

nums=[1,2,3,4,5]
nums.clear()
print(nums)

nums=[10,20,30]
print(nums.index(30))

#Question Sahi line m le ana
nums=[1,3,2,6,5]
nums.sort()
print(nums)

nums=[1,2,3,4,4,4,4,4,4,5]
print(nums.count(4))

nums=[1,2,3,4,5]
nums.reverse()
print(nums)

nums=[1,2,3,4,5,6]
new_nums=nums.copy()
print(new_nums)

nums=[1,2,3,4,5,6]
print(len(nums))

nums=[1,2,3,4,5]
print(max(nums))

nums=[1,2,3,4,5]
print(min(nums))

nums=[1,2,3,4,5]
print(sum(nums))

nums=[1,2,3,7,5]
print(sorted(nums))

nums=[]
print(any(nums))

nums=[()]
print(all(nums))

text="hello Bilaj"
chars=list(text)
print(chars)

nums=[10,20,30]
nums.pop(2)
print(nums)

# person = {"name": "Alice", "age": 25}
#
# age = person.pop("age")
# print(age)     # 25
# print(person)
#
# person = {"name": "Alice", "age": 25}
#
# age = person.pop("age")
# print(age)     # 25
# print(person)
#
# colors = {"red", "blue", "green"}
#
# c = colors.pop()
# print(c)
# print(colors)

# student_marks=[
#     ['Bilaj',20,30,24,10,12],
#     ['Saqib',18,24,19,16,10],
#     ['Imran',25,22,10,12,8]
#
# ]
#
# total_marks=[]
#
# for std in student_marks:
#    name = std[0]
#
#    sum_marks = std[1:]
#
#    total = sum(sum_marks)
#
#    temp=[name,total]
#
#    total_marks.append(temp)
#
# for std in total_marks:
#     print(std[0],std[1])
#
#
# print("Lashari")