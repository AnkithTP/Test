# # # # print("hello world")
# # # # print('path:c:\\users\\abc')

# # # # record= "John Doe-30-Engineer"
# # # # parts=record.split("-")
# # # # print(parts)
# # # # print(parts[0])
# # # # print(parts[1])
# # # # print(parts[2])
# # # # name,age,profession=record.split("-")
# # # # print(f"Name: {name}, Age: {age}, Profession: {profession}")

# # # # text="aNaNt"

# # # # print(text.capitalize())

# # # # email=input("Enter your email: ")
# # # # if email.endswith("@gmail.com"):
# # # #     print("Valid Gmail address")
# # # # else:
# # # #     print("Invalid Gmail address")


# # # # number="987-654-3210"

# # # # convertednumber=number.replace("-","")

# # # # print(convertednumber)

# # # # firstname=input("enter your first name:")
# # # # lastname=input("enter your last name:")
# # # # username=firstname[:3].lower()+lastname[:3].lower()

# # # # print(f"your username is: {username}")

# # # # csv="John,Doe,30,Engineer"
# # # # name,lastname,age,profession=csv.split(",")
# # # # print(f"Name: {name}, Last Name: {lastname}, Age: {age}, Profession: {profession}")


# # # # name=input("enter your name:")

# # # # reversedname=name[::-1]
# # # # print(f"reversed name is: {reversedname}")

# # # # log=input("enter log message:")

# # # # if log.startswith("ERROR"):
# # # #     print("this is an error message")
# # # # else:
# # # #     print("this is not an error message")


# # # # sentence=input("enter a sentence:").lower()

# # # # character=input("enter a character to count:")

# # # # count=sentence.count(character)

# # # # print(f"The character '{character}' appears {count} times in the sentence.")

# # # # age=input("enter your age:")

# # # # if age.isnumeric():
# # # #     print("valid age")
# # # # else:
# # # #     print("converting to proper age")

# # # #     valid_age=int(age)
# # # #     print(f"valid age:{valid_age}")


# # # # num1=int(input("enter the first number:"))
# # # # num2=int(input("enter the second number:"))
# # # # sum=num1+num2
# # # # difference=num1-num2
# # # # product=num1*num2
# # # # division=num1/num2

# # # # print(f"The sum of {num1} and {num2} is {sum}")
# # # # print(f"The difference of {num1} and {num2} is {difference}")
# # # # print(f"The product of {num1} and {num2} is {product}")
# # # # print(f"The division of {num1} and {num2} is {division}")

# # # # num=int(input("enter the number:"))

# # # # print(f"the square of {num} is {num**2}")
# # # # print(f"the cube of {num} is {num**3}")
# # # # print(f"the square root of {num} is {num**0.5}")


# # # # from random import randint
# # # # print("welcome to the dice game!")
# # # # dice1=randint(1,6)
# # # # print(f"you rolled a {dice1}")
# # # # print(3/2)
# # # # print(3//2)


# # # # print("program started")

# # # # marks=82

# # # # if marks>=40:
# # # #     print("you passed the exam")
# # # # else:
# # # #     print("you failed the exam")

# # # # print("program ended")


# # # # name="Anitha"
# # # # items=[]
# # # # score=0

# # # # print(bool(name))
# # # # print(bool(items))
# # # # print(bool(score))

# # # # if name:
# # # #     print("name is available")
# # # # if not items:
# # # #     print("cart is empty")
# # # # if score:
# # # #     print("score is available")

# # # # has_email=True
# # # # has_phone=False
# # # # has_username=False

# # # # print(any([has_email,has_phone,has_username]))
# # # # print(all([has_email,has_phone,has_username]))

# # # # role="student"
# # # # alloweed_roles=["admin","trainer","student"]
# # # # file_name="report.pdf"
# # # # message="ERROR: File not found"

# # # # print(role in alloweed_roles)
# # # # print(file_name.endswith(".pdf"))
# # # # print(message.startswith("ERROR"))
# # # # print("ERROR" in message)
# # # # print("guest" not in alloweed_roles)


# # # # username=input("enter your username:")
# # # # password=input("enter your password:")

# # # # has_username=username !=""
# # # # has_password=password !=""

# # # # if has_username and has_password:
# # # #     print("login successful")
# # # # else:
# # # #     print("login failed")


# # # # cart=[]

# # # # if cart:
# # # #     print("cart has items")
# # # # else:
# # # #     print("cart is empty")

# # # # cart.append("laptop")

# # # # if cart:
# # # #     print("cart has items")

# # # # print("boolean value of cart:",bool(cart))


# # # # file_name=input("enter the file name:")

# # # # allowed_extensions=[".pdf",".docx",".txt"]

# # # # if file_name.endswith(".pdf") or file_name.endswith(".docx") or file_name.endswith(".txt"):
# # # #     print("file is allowed")
# # # # else:
# # # #     print("file is not allowed")

# # # #rolebased access control

# # # role=input("enter your role:")
# # # is_active=input("are you active? (yes/no):").lower()=="yes"
# # # allowed_roles=["admin","trainer","student"]

# # # if role in allowed_roles and is_active:
# # #     print("access granted")
# # # elif role not in allowed_roles:
# # #     print("invalid role")
# # # else:
# # #     print("access denied")


# # # #strong password validation

# # # password=input("enter your password:")
# # # has_uppercase=any(char.isupper() for char in password)
# # # has_lowercase=any(char.islower() for char in password)
# # # has_digit=any(char.isdigit() for char in password)
# # # has_special=any(not char.isalnum() for char in password)
# # # length_valid=len(password)>=8

# # # if all([has_uppercase,has_lowercase,has_digit,has_special,length_valid]):
# # #     print("strong password")
# # # else:
# # #     print("weak password")


# # # #log message checker

# # # log_message=input("enter log message:")
# # # if log_message.startswith("ERROR") or log_message.startswith("WARNING") or log_message.startswith("INFO") or log_message.startswith("FAILED"):
# # #     print("this is an error message")
# # # else:
# # #     print("this is not an error message")


# # # #blocked user checker

# # # blocked_users=["user1","user2","user3"]

# # # username=input("enter your username:")
# # # if username in blocked_users or username== "":
# # #     print("access denied")
# # # else:
# # #     print("access granted")


# # # choice=input("enter your choice (yes/no):").lower()

# # # match choice:
# # #     case "yes":
# # #         print("you chose yes")
# # #     case "no":
# # #         print("you chose no")
# # #     case _:
# # #         print("invalid choice")



# # # #accounting program

# # # accounts=[]

# # # def create_account():
# # #     account_number=input("enter account number:")
# # #     if account_number in accounts:
# # #         print("account already exists")
# # #     else:
# # #         accounts.append(account_number)
# # #         print("account created successfully")

# # # def delete_account():
# # #     account_number=input("enter account number to delete:")
# # #     if account_number in accounts:
# # #         accounts.remove(account_number)
# # #         print("account deleted successfully")
# # #     else:
# # #         print("account not found")

# # # def view_accounts():
# # #     if accounts:
# # #         print("accounts:")
# # #         for account in accounts:
# # #             print(account)
# # #     else:
# # #         print("no accounts found")


# # # def add_amount():
# # #     account_number=input("enter account number to add amount:")
# # #     if account_number in accounts:
# # #         amount=float(input("enter amount to add:"))
# # #         print(f"amount ${amount} added to account {account_number}")
# # #     else:
# # #         print("account not found")

# # # def check_balance():
# # #     account_number=input("enter account number to check balance:")
# # #     if account_number in accounts:
# # #         print(f"balance for account {account_number} is $1000")
# # #     else:
# # #         print("account not found")

# # # print("welcome to the accounting program!")
# # # while True:
# # #     print("\n1. Create Account")
# # #     print("2. Delete Account")
# # #     print("3. View Accounts")
# # #     print("4. Add Amount")
# # #     print("5. Check Balance")
# # #     print("6. Exit")

# # #     choice=input("enter your choice (1-6):")

# # #     match choice:
# # #         case "1":
# # #             create_account()
# # #         case "2":
# # #             delete_account()
# # #         case "3":
# # #             view_accounts()
# # #         case "4":
# # #             add_amount()
# # #         case "5":
# # #             check_balance()
# # #         case "6":
# # #             print("exiting the program...")
# # #             break
# # #         case _:
# # #             print("invalid choice, please try again")





# # #loops


# # # for number in range(1,6):
# # #     print(number)

# # # name=input("enter your name:")
# # # for letter in name:
# # #     print(letter)


# # # students=["Alice","Bob","charlie"]

# # # for student in students:
# # #     for char in student:
# # #         print(char,"char number:",student.index(char))

# # #     print("**********")


# # # prices=[10,20,30,40,50]

# # # total=0

# # # for price in prices:
# # #     total+=price
# # #     print(f"current price: {price}, total so far: {total}")

# # # print(f"final total: {total}")



# # # values=[25,"",0,None,True,False]

# # # for value in values:
# # #     if value=="" or value is None:
# # #         print("skiping the empty value")
# # #         continue
# # #     if value==-1:
# # #         print("negative value found, stopping the loop")
# # #         break
# # #     print(f"current value: {value}")


# # # num=input("enter a number")

# # # for i in range(1,11):
# # #     result=int(num)*i
# # #     print(f"{num} x {i} = {result}")


# # #functions

# # # print("program stated")

# # # def greet(name):

# # #     print(f"hello,{name}!")

# # # print("function is not called yet")

# # # greet("Ankith")
# # # print("program ended")


# # # def add(a,b):

# # #     return a+b

# # # def subtract(a,b):

# # #     return a-b

# # # def multiply(a,b):
# # #     return a*b

# # # def divide(a,b):
# # #     if b==0:
# # #         return "error: division by zero"
# # #     return a/b

# # # def calculator():
# # #     num1=(input("enter the first number or press 'exit' to quit:"))
# # #     if num1.lower() == "exit":
# # #         print("exiting the calculator...")
# # #         return False
# # #     num2=input("enter the second number:")
# # #     operation=input("enter the operation (+,-,*,/):")

# # #     match operation:
# # #         case "+":
# # #             result=add(float(num1),float(num2))
# # #         case "-":
# # #             result=subtract(float(num1),float(num2))
# # #         case "*":
# # #             result=multiply(float(num1),float(num2))    
# # #         case "/":
# # #             result=divide(float(num1),float(num2))
# # #         case _:
# # #             print("invalid operation")
# # #             return 

# # #     print(f"the result of {num1} {operation} {num2} is: {result}")


# # # print("welcome to the calculator!")

# # # while True:
# # #     if not calculator():
# # #         break




# # # def show_line():
# # #     print("-"*30)

# # # def greet(name):

# # #     print(f"hello,{name}!")

# # # def calcuate_square(num):
# # #     return num**2

# # # def split_full_name(full_name):
# # #     parts=full_name.split()
# # #     first_name=parts[0]
# # #     last_name=parts[-1]
# # #     return first_name,last_name
# # # show_line()

# # # greet("Ankith")

# # # result=calcuate_square(5)

# # # print(f"The square of 5 is: {result}")

# # # first_name,last_name=split_full_name("Ankith Reddy")
# # # print(first_name,last_name)

# # # print("program ended")

# # # print("Adam-24-USA".split("-"))


# # try:
# #     a=int(input("enter the first name"))
# #     b=int(input("enter second number"))
# #     result=a/b
# #     print(result,"result")
# # except ValueError:
# #     print("only numbers are allowed")

# # except ZeroDivisionError:
# #     print("cannot divide by zero")


# # try:
# #     file=open("coding/student.txt","r")
# #     print(file.read())
    
# # except (ValueError,TypeError):
# #     print("flie problem")

# # try:
# #     file=open("coding/student.txt","r")
# #     print(file.read())

# # except FileNotFoundError as error:
# #     print("file problem",error)


# # age=int(input("enter your age"))

# # if age<0:
# #     raise ValueError("Age cannot be negtive")
# # print("Age Accepted",age)

# # def withdraw(balance,amount):
# #     if amount <=0:
# #         raise ValueError("Withdrawal amount must be postive")
    
# #     if amount>=0:
# #         raise ValueError("Insufficient balance")
# #     return balance-amount

# # try:
# #     new_balance=withdraw(5000,7000)
# #     print("new balance:",new_balance)
# # except ValueError as error:
# #     print("Transaction failed",error)

# # file=open("coding/student.txt","r")
# # content=file.read()
# # print("file content:",content)
# # file.close()


# # file=open("coding/student.txt","r")

# # first_line=file.readline()
# # second_line=file.readline()

# # print("first:",first_line)
# # print("second:",second_line)

# # file.close()


# # file=open("coding/student.txt","r")

# # lines=file.readlines()

# # print(lines)

# # print("total lines",len(lines))

# # file.close()


# # file=open("coding/welcome.txt","w")
# # file.write("welcome to python file handling. \n")
# # file.write("this file is created using python \n")


# # print("file created sucessfully.")


# # name=input("enter your name")
# # course=input("enter your course")
# # file.write("student name:" + name + "\n")
# # file.write("course:"+ course +"\n")
# # tasks=["Revise python basics\n",
# #     "Practise file handling\n",
# #     "complete mini project\n"
# #     ]
# # file=open("todo","w")
# # file.writelines(tasks)
# # file.close()
# # print("Todo file saved.")
# # print("student information saved.")

# # file =open("activity_log.txt","a")
# # file.write("user opened the application.\n")
# # file.write("user logged in")
# # file.close()
# # print("log updated")

# from datetime import datetime



# # entry=input("write today's journal entry:")
# # now=datetime.now()
# # file=open("journal.txt","a")
# # file.write("Date:"+str(now) + "\n")
# # file.write("Entry:"+ entry+ "\n")
# # file.write("-"*40+"\n")

# # file.close()


# # with open("activity_log.txt","a") as file:
# #     file.write("user completed context manger lab.\n")

# # print("log updated safely")




# # from pathlib import Path

# # input_file=Path("coding") / "marks.txt"
# # output_folder=Path("output")
# # output_folder.mkdir(exist_ok=True)
# # output_file=output_folder/"marks_report.txt"
# # with open(input_file,"r") as file:
# #     lines=file.readlines()

# # with open(output_file,"w") as report:
# #     report.write("student marks report\n")
# #     report.write("="*30+"\n")

# #     for line in lines:
# #         name,marks_text=line.strip().split(",")
# #         marks=int(marks_text)
# #         status="PASS" if marks>=40 else "FAIL"
# #         report.write(f"{name}:{marks}-{status}\n")
# # print("report generated:",output_file)


# from pathlib import Path
# input_file=Path("coding")/"marks.txt"
# output_folder=Path("output")
# output_folder.mkdir(exist_ok=True)
# output_file=output_folder/"marks_report_with_average.txt"
# total=0
# count=0

# with open(input_file,"r") as file, open(output_file,"w") as report:
#     report.write("student Marks Report\n")
#     report.write("="*30+"\n")

#     for line in file:
#         name,marks_text=line.strip().split(",")
#         marks=int(marks_text)
#         total+=marks
#         count+=1
#         status="PASS" if marks>=40 else "FAIL"
#         report.write(f"{name}:{marks}-{status}\n")
#     average=total/count
#     report.write("-"*30+"\n")
#     report.write(f"Class Average:{average:.2f}\n")
# print("Advanced report is generated")




# def validate_order_amount(amount):
#     return amount > 0

# def apply_discount(amount):
#     if amount>=1000:
#         return amount * 0.90
#     return amount

# def print_order_summary(customer,final_amount):
#     print(f"Customer:{customer}")
#     print(f"Final Amount:${final_amount}")

# def print_order(customer,amount):
#     if not validate_order_amount(amount):
#         print("Invalid order amount")
#         return
    
#     final_amount=apply_discount(amount)
#     print_order_summary(customer,final_amount)

# print_order("Asha",1500)
# print_order("Ravi",200)
# print_order("jack",-222)




def generate_report(title,*scores,**details):
    print(f"Report:{title}")
    print(f"scores:{scores}")
    print(f"Details:{details}")

    if scores:
        average=sum(scores)/len(scores)
        print(f"Average:{average}")
generate_report(
    "python test",
    80,85,95,
    student="Asha",
    batch="morning",
    trainer="Ananat"
)

