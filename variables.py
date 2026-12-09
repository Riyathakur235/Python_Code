# a=1
# b=2
# print(a+b)


# type function
# a=56.8
# b=float(a)
# t=type(a) 
# print(t)

# a=34
# b=5
# print("Reminder when a is divided by b is",a%b)

# a=input("enter the value of a: ")
# print(type(a))

# a=int(input("Enter the number1:"))
# b=int(input("Enter the number2:"))
# print(a>b)


# Merge two lists        
def mergeTwoLists(list1, list2):
    result = []
    i = 0
    j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    result.extend(list1[i:])
    result.extend(list2[j:])

    return result

list1 = [1, 2, 4]
list2 = [1, 3, 4]
print(mergeTwoLists(list1, list2))
