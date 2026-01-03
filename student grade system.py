# student grade system 

name = input('enter students name')
roll_no = input('enter roll no: ') 
entreprenurship_development = float(input("enter marks for entreprenurship_development")) 
economics = float(input("enter marks for economics"))
principle_of_management=float(input('enter marks for principle_of_managemen'))
accounts = float(input('enter marks for accounts'))
english = float(input(' enter marks for english'))
environmental_science =float(input('enter marks for environmental_science'))
con_values = float(input('enter marks for con_values'))

total=(entreprenurship_development+economics+principle_of_management+accounts+english+environmental_science+con_values) 
average=total/7 

percentage = average 

if percentage>=90: grade = "A+"
elif percentage>=80: grade = "A"
elif percentage>=70: grade = "B+"
elif percentage>=60: grade = "B"
elif percentage>=50: grade = "c+"
elif percentage>= 40: grade = "c"
else: grade = "fail" 

print("\n----student result----")
print("Name:" , name)
print("roll_no:" , roll_no)
print("total marks:" , total)
print("percentage:" , average)
print("Grade:" , grade)


