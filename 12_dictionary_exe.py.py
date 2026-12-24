
# #1. Find GREATEST MARKS :
# stds_marks = {"Ali": 78 ,"Yawar": 88 ,"Kamran":51 , "Sajid" : 89 , "Muslim" : 85}
# gretest_mark = 0
# for mark in stds_marks.keys():
#     if stds_marks[mark] >= gretest_mark:
#         gretest_mark = stds_marks[mark]
#         person_name = mark
# print(f"Greatest Marks: {person_name} = {gretest_mark}")
        
# print("     --------------")

# #2. STUDENTS GRADE:
# for names,marks in stds_marks.items():
#     if marks >= 80 and marks < 100 :
#         print(f'\n(A+) Grade Student:{names}')
#     elif marks >=70 and marks <80 :
#         print(f"\n(A) Grade Student:{names}")    
#     elif marks >=50 and marks <70 :
#         print(f"\n(C) Grade Student:{names}")
#     elif mark <50:
#         print(f"Fail Student :{names}")    

#  
## 3. SQURAEING ON VALUES:        
# squ_dict = {"Rahim":2 ,"Hassan":6, "ismail":4,"Arshat":8 }
# print(f"Before Square :{squ_dict}")
# for kie in squ_dict.keys():
#     squ_dict[kie] = squ_dict[kie]*2
# print(f"After Using Square :{squ_dict}")  
        

## 3. ADD Two Dictionary
# dit1 ={"a":1,"b":2,"c":3,"d":4,"e":5,"f":6}
# dit2 ={"e":5,"f":6}
# for ki,vl in dit2.items():
#     dit1.update({ki:vl})
# print(f"Add dit1 and dit2 :{dit1}")   

# # 4 .Find Even values Of Dictionary
# even=[]
# for vl,kk in dit1.items():
#     if kk%2==0:
#         even.append(kk)      
# print(f"Even Number of Dictionary :{even}")        

# 4.Frequency Counter
num = [1,1,1,5,2,2,3,3,5,5]
new_num=num.copy()
fre = {}
for actual_num in num:
    if actual_num in fre:
        fre[actual_num]+=1
    else:
        fre[actual_num]=1    
   
print(fre)