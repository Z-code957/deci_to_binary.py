num = int(input("Enter a number: "))
def binary(num):
    answer = ""
    while num>0:
        reminder = num%2
        answer = str(reminder)+answer
        num = num//2
    return answer
print("Binary number = ",binary(num))