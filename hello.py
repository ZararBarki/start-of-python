# # # x = 10
# # # y = 3.14
# # # name = "zarar"
# # # is_student = True
# # # print(type(x))
# # # print(type(y))
# # # print(type(name))
# # # print(type(is_student))
# # # age = 18
# # # if age >= 18:
# # #     print("you are adult")
# # # else:
# # #     print("you are minor")
# # marks = 85
# # if marks >= 90:
# #     print("**A+ Grade**")
# # elif marks >= 80:
# #     print("**A Grade**")
# # elif marks >= 70:
# #     print("**B Grade**")
# # else:
# #     print("Grade C || Below")
# count = 1
# while count <= 5:
#     print("count is:",count)
#     count += 1
# # for i in range(1 , 11):
# #    print("for loop:",i)
# #    count = 1
# # while count <= 10:
# #     print("while loop:",count)
# #     count +=1
#     # EVEN AND ODD
# number = int(input("enter a number:"))
# if number%2==0:
#     print("number is even")
# else:
#      print("number is odd")
# if number >0:
#     print("number is positive:")
# elif number <0:
#     print("number is negative:")
# else:
#     print("number is zero:")
def Number(number):
    if number > 0 and number%2 ==0:
        print("number is positive and even:")
    elif number > 0 and number%2 != 0:
        print("number is positive and odd:")
    elif number <0 and number%2 ==0:
        print("number is neative and even:")
    elif number <0 and number%2 !=0:
        print("number is neative and odd:")
    else:
        print("number is zero:")
number = int(input("enter a number to check:"))
Number(number)