#project that will record each student mark and show their grade

score = int (input("enter your score: "))

if score >= 101:
    print('Error')
elif score >= 75:
    print('A-Distinction')
elif score >= 60:
    print('B-Pass') 
elif score >=50:
    print('C-Credit')
elif score >=35:
    print('D-Almost')
elif score >=20:
    print ('F-Fail')
elif score >=0:
    print('U-Ungraded') 
else:
    print ('invalid input')    
       