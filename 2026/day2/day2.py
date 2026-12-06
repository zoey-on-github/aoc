#  the thing that was tripping me up at first was i didn't understand that the problem statement has you traverse an infinite loop of roygbv, the puzzle input is just the order in which you traverse.

#so assuming an infinite sequence of roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv..., your puzzle input is a sequence of characters that you will traverse, getting the distance between each one and finding the sum
distance = 0
sequence = "roygbv"
i = 0
test = 0
previousletter = ""
with open("input.txt") as input_file:
    while True:
        c = input_file.read(1)
        test += 1
        if c == sequence[i]:
            #distance += 1
            print("test")
            print(distance)
            #i=0
        else:
            if i >= 5:
                i = 0
            #the problem is that i increases and then it continues to read the rest of the file anyways
            i += 1
            print(i)
            distance += 1
        if not c:
            print("end of file")
            #break
        print(c)
