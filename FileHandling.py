#file handling. it is important because data is save in file
'''''
#write
file = open("name","w")
file.write("this is aryan timalsena\n")
file.close()


#read
file=open("name","r")
data=file.read()
print(data)
file.close()

#file handling asking user fo information

file = open("info","a")
name=input("Enter your name:")
age=int(input("Enter your age:"))
file.write(name+"-" + str(age)+ "\n")
file.close()

file=open("info","r")
data=file.read()
print(data)
file.close()'''

#file handling aksing user until user say no
while True:
    file = open("info","a")
    name=input("Enter your name:")
    age=int(input("Enter your age:"))
    file.write(name+"-" + str(age)+ "\n")
    file.close()

    choice = input ("do you want to add more(yes/no):")

    if choice =="no":
        break


file=open("info","r")
data=file.read()
print(data)
file.close() 

