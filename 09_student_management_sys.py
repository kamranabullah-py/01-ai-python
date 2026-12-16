students = ["Student_1","Student_2","Student_3","Student_4","Student_5"]
student_name = ["Ali","Sara","Ahmed","Ayesha","Hamza"]
student_ages = [17,16,17,16,18]
student_class = [11,10,11,10,12]
student_ids = [101,102,103,104,105]
student_marks = [[78,85,69,92,74],[88,76,91,84,79],[65,58,72,69,61],[95,89,94,97,91],[45,52,48,30,55]]
subject_format = ["english","math","science","computer","urdu"]

print()
from_user = input("For check result only your,Enter Your Id  ,else to Check all result of Class ,Enter 'A' :")
if from_user == "a" or from_user == "A":
   chg_index =0    
   for get_index in range(len(students)):
       print(f"           Student :{chg_index+1} Information:")
       print(f"Name :{student_name[get_index]} ,Age :{student_ages[get_index]} ,Class :{student_class[get_index]} ,IDS :{student_ids[get_index]} ,Status:{"Pass" if ((sum(student_marks[get_index]))/500)*100 >=50 else "Fail" } ")
       print("Subject_Marks Status:")
       for mark in range(len(student_marks)):
             print(f"{subject_format[mark]} :{student_marks[chg_index][mark]}")
       chg_index += 1      
       print()

elif from_user.isdigit() :
   from_user = int(from_user) 
   print()
   while True:
       print("Student Information:")
       print(f"Name :{student_name[from_user-101]} ,Age :{student_ages[from_user-101]} ,Class :{student_class[from_user-101]}\nIDs :{student_ids[from_user-101]} ,Status:{"Pass" if ((sum(student_marks[from_user-101]))/500)*100 >=50 else "Fail" } ")
       print()       
       print("Subject_Marks Status:")
       sum_all = 0
       for one_std in range(len(student_marks)):
             print(f"{subject_format[one_std]} :{student_marks[from_user-101][one_std]}")
             sum_all += student_marks[from_user-101][one_std]             
       print()
       print(f"Status:{"Pass" if ((sum(student_marks[from_user-101]))/500)*100 >=50 else "Fail" }")
       print(f"Average : {(sum_all/len(student_marks))}")
       print(f"Percentages :{((sum(student_marks[from_user-101]))/500)*100}%")
       break      
else:
    print("Invaild IDs numbers,Retry please!")    