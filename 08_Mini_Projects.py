
#  FIND EVEN And ODD Value Of GIVEN BY USERS
"""
take_num = []
for i in range(5):
    give = int(input("enter numbers :"))
    take_num.append(give)

even =[]
odd = []
for j in range(len(take_num)):
    if take_num[j]%2==0:
        even.append(take_num[j])
    else:
        odd.append(take_num[j])
print(f"Original Number : {take_num}")
print(f"Even Number : {even}")  
print(f"Odd Number : {odd}")  
"""
# FIND GRAETEST AND SMALLEST VALUE WITHOUT USING MAX() AND MIN()
'''
taking_value = []     #taking value from users
couting = ["First","Second","Third","Fourth","Fifth","Sixth","Seventh","Eigtht","Night","Tenth"]
print("######    Input Any Ten Numbers   ######## :")
for k in range(10):
    value = int(input(f"Enter {couting[k]} Numbers :"))
    taking_value.append(value)

new_taking_value = taking_value.copy()    
maax = []
miin = []
l = 0
for l in range(len(taking_value)):    #find smallest value 
      if taking_value[0] >= taking_value[l]:
        taking_value[0] = taking_value[l]

for m in range(len(new_taking_value)): # find biggest value
     if new_taking_value[0] <= new_taking_value[m]:
        new_taking_value[0] = new_taking_value[m]

print(f"Original Numbers :{taking_value}")
print(f"Biggest Number:{new_taking_value[0]}")
print(f"Smallest Number :{taking_value[0]}")
'''

#FIND DUPLICATE VALUE:
# exe_nums = [2,1,45,376,2,123,5,2,1]
# dup = []
# for ii in range(len(exe_nums)):
#     for jj in range(len(exe_nums)):
#         if exe_nums[ii] == exe_nums[jj] and jj != ii:
#             dup.append(exe_nums[ii])

# print(list(set(dup)))

'''
print("|||||IQ TESTING GAME  (only three chance) |||||")
print("Guess That Numbers if: \nif first number divided by second number that answer gets 0.5\nand when 0.5 multiply third number it return answer 3")
while True:
  
  first=int(input("Enter First Number:"))
  second=int(input("Enter Second Numbers:")) 
  third=int(input("Enter Third Numbers:")) 
  if first==2 and second==1 and third==6 :
    print("Congurate,YOU WON GAME!\n")
    break
  elif i==3:
    print("Sorry, YOU LOST GAME!")
    break
  else:
    print("Gussed Numbers are Incorrect.try again!\n")  
  i+=1  
'''
'''
#PYRIMAID SHAPE
print("=======  PYRIMAID SHAPE  =========)
second_row=int(input("Enter Any numbers :"))
row = int(input("enter row numbers :"))
for z in range(1,row+1):
   ff=row-z
   for y in range(1,z+1):
    if y>=2:
     print(ff*"","*",end=" " )

    else:
     print(ff*" ","*",end=" " )
   print()    

#REVERSE PYRIMAID SHAPE
print("=======  REVERSE PYRIMAID SHAPE  =========)
for rowo in range((second_row-1),0,-1):
      spc = second_row - rowo
      for rowo_in in range(rowo):
        if rowo_in == 0:
          print(spc*" ","*",end=" ")
        elif rowo_in>=1:
          print(spc*"","*",end=" ")

      print()
'''      
'''
# Multiplication Table Generator
print("\n<<<<<< Multiplication Table Generator >>>>>>")
num_table = int(input("Enter number of table (only positive) :"))
for i in range(1,11):
    print(f"{num_table} x {i} =",num_table*i)
'''
'''
# Secret Number Guessing Game
   
print("\n<<<<<<< Secret Number Guessing Game >>>>>>>>")    
actual_num = 8
attempt = 3
li = 0
while li < attempt:
    print("Health:",attempt)
    guess = int(input("Enter guessing number(between 1-20) :"))

    if li == attempt -1 and guess !=actual_num:
        print("Sorry,you lose Game")     
    elif guess >actual_num:
        print("Your guessed number too high!")   
    elif guess < actual_num:
        print("Your guessed number too low!")
    elif guess ==actual_num :
        print("Conngratulations, you win!,guesses number is correct")    
        break

    attempt-=1
    print()
'''
# Factorial And Sum Accumulator
# print("Factorial And Sum Accumlator")
# fac_sum = int(input("Enter Only Greater than 1 Numbers:"))
# fac = 1
# sums = 1
# for i in range(1,fac_sum):
#     fac = fac*(i+1)
#     sums = sums+(i+1)
# print(f"The Factoiral of {fac_sum} = {fac}")
# print(sums)

# SIMPLE STUDENT GRADE CALCULATOR:
'''
print(\nSTUDENT GRADE CALCULATOR:)
sub1 = int(input("Enter your first subject marks :"))
sub2 = int(input("Enter your second subject marks :"))
sub3 = int(input("Enter your third subject marks :"))

total=300
ob_marks = sub1+sub2+sub3
avg = ob_marks/3
per = (ob_marks/total)*100
if per>=85 and per<=100:
    print(f"You socred Grade-A, {per}%")
elif per >= 70:
    print(f"You socred Grade-B, {per}%")
elif per >= 50:
    print(f"You socred Grade-C, {per}%")    
elif per < 50 and per => 0:
    print(f"Fail, {per}%")
else:
    print(f"Please! enter your correct marks.")  
'''
# Temperature Converter (Celsius <--> Fahrenheit)
# print("\nTemperature Converter") 

# cov = int(input("Choose diection,for Celsius to fahrenhit press (1),for Fahrenhit to Celsius press(2): "))
# if cov == 1:
#     C = int(input("Enter Skardu Weather Readindgs(C_F) :"))
#     C_F = (C*(9/5))+32
#     print(f"{C}C* is equal {C_F}F*")
# elif cov == 2:    
#     F = int(input("Enter Skardu Weather Readindgs(F_C) :"))
#     F_C = ((F-32)*5)/9
#     print(f"{F}F* is equal {F_C}C*")    
# else:
#     print("please!!,Enter Only 1 and 2")