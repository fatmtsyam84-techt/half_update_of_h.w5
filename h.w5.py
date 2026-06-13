def final_grade(a,b,c,d):
    return a*.2 +b*.35+c*.35+d*.10

def chek(mark_n):
    while True:
        try:
            mark=int(input(f"enter {mark_n}'s score : "))
            if 0<=mark<=100:
                return mark
            else:
                print("the mark must be >=0 and <=100")
        except:
            print("invaled input , please enter a number")
def advice(a,b,c,d):
    write=""
    m=min(a,b,c,d)
    if m<50:
        if a<50:
            write=f"you need to do your best in attendance (score= {a}) "
        
        if b<50:
          write+=f"\nyou need to do your best in homework (score= {b})"
          
        if c<50:
           write+=f"\nyou need to do your best in quiz (score= {c})"
           
        if d<50:
           write+=f"\nyou need to do your best in participation (score= {d})"
        
        return write
    else:
        return "keep uo the good worK"
# or ممكن نعمل كمان جملة شرطية بالاخر 
#if write!="":
#    return write
#else: return "keep up  the good work"
def status(attendance , result):
    if attendance<50:
        return "Failed because of low attendance"
    elif result >= 85:
        return "Excellent"
    elif result >=70:
        return "Good"
    elif result >=50:
        return "Needs Improvement"
    elif result < 50:
        return "Failed"  
def student_report(name,final_grade,status,advice):
    print (f"student report : \n name : {name}")
    print(f"final grade :{final_grade:.2f}")
    print(f"status  : {status}")
    print(f"advice : {advice}")

# while True:
#     total_sum=0
#     excellant=0
#     good=0
#     need_improvment=0
#     failed=0
#     highest_student=0
#     lowest_student=None
#     top_student="" # وين انسب مكان لتصفير المتغيرات 
#     try:
#         numbers_of_student=int(input("how many student do you want to enter or enter 0 to exit:  "))
#     except:
#         print("please enter a number")
#         continue
#     if numbers_of_student==0:break
#     elif numbers_of_student <0:
#         print("Please enter a number greater than 0.")
#         continue
#     for i in range(numbers_of_student):
#         name=input(f"Student name ({i+1}): ")
#         attendance= chek("attendance")
#         homework=chek("homework")
#         quiz=chek("quiz")
#         participation=chek("participation")
#         result=final_grade(attendance,homework,quiz,participation)
#         sta=status(attendance,result)
#         adv=advice(attendance,homework,quiz,participation)
#         student_report(name,result,sta,adv)
#         print("="*40)
#         total_sum+=result
#         if highest_student<result:
#             highest_student=result
#             top_student= name
#         elif highest_student==result:
#             top_student+=f" and {name}"
#         lowest_student=min(result,lowest_student or result)
        
#         if sta =="Excellent":
#             excellant+=1
#         elif sta=="Good":
#             good+=1
#         elif sta=="Needs Improvement":
#             need_improvment+=1
#         elif sta=="Failed because of low attendance" or sta=="Failed":
#             failed+=1
#     print(f"Final Group Summary\n Total students: {numbers_of_student}\n Excellent students: {excellant}\n good student : {good}\n Needs improvment : {need_improvment}\n Failed student : {failed}\n Class average: {(total_sum/numbers_of_student):.2f}\nHighest grade : {highest_student}\n top student: {top_student}\n Lowest grade:{lowest_student}")
#     print("^"*70)
#     print("starting a new group")

def add_student(student):
    
    student["name"]=input("enter the student name")
    student["attendance"]= chek("attendance")
    student["homework"]=chek("homework")
    student["quiz"]=chek("quiz")
    student["participation"]=chek("participation")#العلامات ممكن نضيفهم داخل دالة الفاينل علشان نقدر نعدل عليهم
    result=final_grade(student["attendance"],student["homework"],student["quiz"],student["participation"])
    student["final grade"]=round(result,2)
    student["status"]=status(student["attendance"],student["final grade"])
    student["advice"]=advice(student["attendance"],student["homework"],student["quiz"],student["participation"])
    view_student(student)
#-----------------------------------------------------------
def view_student(student):
    if len(student)==0:
        print("not adding student yet")
    else:
        for i in student:#i is not a number (index)
            print(f"{i}----------{student[i]}")
#-------------------------------- 
import ast       
def update_student(student):
    while True:
        view_student(student)
        change_key=input("enter the key you want to update (or 0 to finish) ")
        if change_key=="0": break#ممكن كمان نزود لو كان الكي مش موجود او كاتب غلط
        chane_value=input(f"replace {student[change_key]} to:  ")
        try:
            chane_value_eval=ast.literal_eval(chane_value)
        except:
            chane_value_eval=chane_value
        student[change_key]=chane_value_eval
        result=final_grade(student["attendance"],student["homework"],student["quiz"],student["participation"])
        student["final grade"]=round(result,2)
        student["status"]=status(student["attendance"],student["final grade"])
        student["advice"]=advice(student["attendance"],student["homework"],student["quiz"],student["participation"])
#-------------------------------------------------------------------------
        
def system_of_adding_student(student):
    while True:
        print(40*"*")
        print("choose the number of the key you wanted to add: ")
        print("1: for veiw")
        print("2: for add student")
        print("3: for update student")
        print("4: for exit")
        print(40*"*")
        try:
            choose=int(input("choose anumber from above"))
        except(ValueError):
            print("invailed input")
            continue
        if choose==4:break
        elif choose==1:
            view_student(student)
        elif choose==2:
            add_student(student)
        elif choose==3:
            update_student(student)
#-----------------------------------------------
def list_of_students():# هذا لسا بدو تحسين اعتقد لانو 
    list_of_students=[]
    i=0
    while True:
        list_of_students.append({})
        system_of_adding_student(list_of_students[i])
        
        more=input("do you want to add student(yes/no):  ")
        if more.lower() !="yes":break
        i+=1
    #print(list_of_students)    
    return list_of_students
#============== هذه الدالة لتحليل القائمة واعطاء النتائج عليها 
#============بس انا بدي طريقة كيف يبحث عن الاكبر والاصغر ويحسب عدد النتائج  باستخدام دوال على الليست مش فور لوب زي الي قبل
# def general_report(list):
#     total_student=len(list)
#     excellant=0
#     good=0
#     need_improvement=0
#     failed=0
#     total_sum=0

list_of_students()
