# user difined exception

class invalidage(Exception):
    pass
number_level = 18

try:
    input_num = int(input("enter your age: "))
    if input_num < number_level:
        raise invalidage
    else:
        print("you can vote")
        
except invalidage:
    print("exception: you can.t vote")