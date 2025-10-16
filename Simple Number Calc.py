def add():
    yana = str.casefold("y")
    while yana == str.casefold("y"):
        num = ""
        while num != int or num != float:
            num = input("Please enter a number to add: ")
            try: 
                numlist.append(int(num))
                print("Your number,", num,", has been added into the list")
                break
            except:
                try:
                    numlist.append(float(num))
                    print("Your number,", num,",has been added into the list")
                    break
                except:
                    print("That is not a number, please try again!")
        
        yana = str.casefold(input("Would you like to delete another number? (Y/N): "))
        if yana == str.casefold("n"):
            break
        while yana != str.casefold("y"):
            print("That is not an option, please try again!")
            yana = str.casefold(input("Would you like to delete another number? (Y/N): "))
            if yana == str.casefold("n"):
                break
            

def delete():
    if len(numlist) >= 1:
        yana = str.casefold("y")
        while yana == str.casefold("y"):
            delch = ""
            while delch != int or delch != float:
                while delch not in numlist:
                    delch = input("Please enter a number to remove: ")
                    try: 
                        if int(delch) in numlist:
                            break
                        else:
                            print(delch, "is not in the list, please try again!")
                    except:
                        try:
                            if float(delch) in numlist:
                                break
                            else:
                                print(delch, "is not in the list, please try again!")
                        except:
                            print("That is not a number, please try again!")
                try:
                    numlist.remove(int(delch))
                except:
                    numlist.remove(float(delch))
                print("The number,", delch,",has been deleted")
                break
            
            yana = str.casefold(input("Would you like to delete another number? (Y/N): "))
            if yana == str.casefold("n"):
                break
            while yana != str.casefold("y"):
                print("That is not an option, please try again!")
                yana = str.casefold(input("Would you like to delete another number? (Y/N): "))
                if yana == str.casefold("n"):
                    break
    else: 
        print("The list is empty so there is nothing to remove!")

def sum():
    if len(numlist) >= 1:
        first = 0
        for thing in numlist:
            first = first + thing
        print("The sum of the number list is", first)
    else:
        print("The list is empty so there is nothing to add together!")

def subtract():
    if len(numlist) >= 2:
        yana = str.casefold("y")
        print(numlist)
        num1 = input("Please enter the first number: \n")
        while int(num1) not in numlist or float(num1) not in numlist:   
            try:
                int(num1)
            except:
                try:
                    float(num1)
                except:
                    while num1 != int(num1) or num1 != float(num1):
                        num1 = input("The value that you have entered is not a number, please try again: \n")
            print(num1, "is not present in the list, please try again!")
            print(numlist, "\n")
            num1 = input("Please enter the first number again: \n")
        
        num2 = input("Please enter the second number: \n")
        while int(num2) not in numlist or float(num2) not in numlist:   
            while int(num2) not in numlist or float(num2) not in numlist:   
                try:
                    int(num2)
                except:
                    try:
                        float(num2)
                    except:
                        while num2 != int(num2) or num2 != float(num2):
                            num2 = input("The value that you have entered is not a number, please try again: \n")
            print(num2, "is not a number/is not present in the list, please try again!")
            print(numlist, "\n")
            num1 = input("Please enter the second number again: \n")
            
            print("The final answer for the subtraction of", num1, "-", num2, "=", num1-num2)

            yana = str.casefold(input("Would you like to delete another number? (Y/N): "))
            if yana == str.casefold("n"):
                break
            while yana != str.casefold("y"):
                print("That is not an option, please try again!")
                yana = str.casefold(input("Would you like to delete another number? (Y/N): "))
                if yana == str.casefold("n"):
                    break

    else:
        print("The list is empty/contains only one value so there is nothing to subtract!")

def avg():
    if len(numlist) >= 2:
        for i in numlist:
            i += i
        avg = i/len(numlist)
        print("The average is", avg)
    else:
        print("The list is empty/contains only one value so there is nothing to find the average of!")

def mode(numlist):
    if len(numlist) >= 2:
        mode = max(numlist, key = numlist.count)
        print(mode, "is the mode")
    else: 
        print("2 or more values are needed to calculate the mode!")    

def med(numlist):
    if len(numlist) >= 2:
        e = 0
        for i in numlist:
            e = e + i
        if len(numlist) == 2:
            print("The median is", float(e/2))
            return
        else:
            ss = sorted(numlist)
            idx = ((len(numlist)-1) // 2)
            if len(numlist) % 2:
                print("The median is", ss[idx])
            else:
                print("The median is", (ss[idx] + ss[idx+1]) / 2)
    else: 
        print("2 or more values are needed to calculate the median!")    

def find():
    if len(numlist) >= 1:
        yana = str.casefold("y")
        while yana == str.casefold("y"):
            num1 = ""
            while num1 != int or num1 != float:
                num1 = input("Please enter a number: ")
                try: 
                    int(num1)
                    break
                except:
                    try:
                        float(num1)
                        break
                    except:
                        print("That is not a number, please try again!")
            if num1 in numlist:
                print("The number,", num1,",is in the list")
            
            else:
                print("The number,", num1,",is not in the list")
            
            yana = str.casefold(input("Would you like to find another number? (Y/N): "))
            if yana == str.casefold("n"):
                break
            while yana != str.casefold("y"):
                print("That is not an option, please try again!")
                yana = str.casefold(input("Would you like to find another number? (Y/N): "))
                if yana == str.casefold("n"):
                    break
    else: 
        print("The list is empty so there is nothing to find!")

def findls():
    if len(numlist) >= 1:    
        ch1 = str.casefold(input("Would you like to find the largest or smallest number (L/S): "))
        while ch1 != str.casefold("l") is True or ch1 != str.casefold("s") is True:
            print("That is not one of the options, please try again!")
            ch1 = str.casefold(input("Would you like to find the largest or smallest number (L/S): "))
            
        if ch1 == str.casefold("l"):
            print(max(numlist), "is the largest number in the list")
        elif ch1 == str.casefold("s"):
            print(min(numlist), "is the smallest number in the list")
    
    else: 
        print("The list is empty so there is nothing to find!")

ch = str.casefold("")
numlist = []
print("\n")
print("=========================================")
print("S I M P L E  L I S T  C A L C U L A T O R")
print("=========================================")
print("This program is used to do calculations for numbers in a list")
while ch != str.casefold("x"):
    print("\nList:", numlist,"\n")
    print("CHOICES :")
    print("A - Add an number")
    print("B - Delete a number")
    print("C - SUM")
    print("D - SUBTRACTION")
    print("E - AVERAGE")
    print("F - MODE")
    print("G - MEDIAN")
    print("H - Find a number")
    print("I - Find the largest/smallest number")
    print("X - Close the program")
    ch = str(input("Enter your choice (A,B,C,D,E,F,G,H,X):\n"))
    
    if ch == str.casefold("a"):
        add()

    elif ch == str.casefold("b"):
        delete()

    elif ch == str.casefold("c"):
        sum()

    elif ch == str.casefold("d"):
        avg()

    elif ch == str.casefold("e"):
        subtract
    
    elif ch == str.casefold("f"):
        mode(numlist)

    elif ch == str.casefold("g"):
        med(numlist)

    elif ch == str.casefold("h"):
        find()

    elif ch == str.casefold("i"):
        findls()

    elif ch != str.casefold("x"):
        print("That is not an option")