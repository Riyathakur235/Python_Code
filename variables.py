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
def MergeList(self, list1, list2):
    dummy = listNode(-1)
    current =dummy
    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2 
            list2 = list2.next
        current = current.next
    if list1:
        current.next = list1
    else:
        current.next = list2
        
    return dummy.next        