#subject marks total average and student details with grade calculation

def grade(a):
    if(a>=40):
        if(a<=50):
            return "C"
        elif(a>50 and a<=70):
            return "B"
        elif(a>70 and a<=80):
            return "A"
        else:
            return "S"
    else:
        return "F"

s_num=input("Enter Number: ")
s_name=input("Enter Name: ")
math,phy,chem=map(int,input("Enter marks: ").split())
print("Student Number: ",s_num)
print("Student Name: ",s_name)
print("Math marks: ",math)
print("Physics marks: ",phy)
print("Chemistry marks: ",chem)
tot=math+phy+chem
avg=tot/3
print("Total marks is ",tot)
print("Average is ",round(avg,2))
print("Grade is ",grade(avg))