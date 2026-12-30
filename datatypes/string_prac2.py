# Strings
# types functions:type() str()
# these above are built in
name = "Manoj"
print(type(name))

x = 24
print(type(x))

print(type(str(x)))
# Math functions:len() count()
# len is builtin function and count is method of string object

password = "123456manu"
print(len(password))
print(password.count("6"))
# Transform functions:upper() lower() title() capitalize() swapcase()
# here upper,lower,title,capitalize,swapcase are methods of string object
Name = "manOj dalavoy d"
print(Name.upper())
print(Name.upper().lower())
print(Name.title())
print(Name.capitalize())
print(Name.swapcase())

# replace
date = "31/12/2004"
print(date.replace("/", "-"))
phone = "12-34-56-78-90"
print(phone.replace("-", ""))

phone = "+49 (176) 123-4567"
print(phone.replace("+", "").replace(" ",
      "").replace("(", "").replace(")", "").replace("-", ""))
# concatination of string using + operator
firstname = "Manoj"
lastname = "Dalavoy"
fullname = firstname+" "+lastname
print(fullname)
# f-strings
age = 24
print(f"My name is {firstname} and iam {age} years old")
# split() join()
str1 = "Manoj-24-karnataka"
print(str1.split("-"))
print("-".join(str1.split("-")))

print("="*20)

# extracting substring
test_string = "Hello, my name is Manoj Dalavoy. I am 24 years old."
print(test_string[0])
print(test_string[-1])
print(test_string[0:])
print(test_string[0:5])
print(test_string[:-5])
# cleaning functions:strip() lstrip() rstrip()

text = "         Engineering#########"
print(text)
print(text.strip('#').strip())
print(text.lstrip('#'))
print(text.rstrip('#'))

test2 = "968-Maria, ( d@t@ Engineer );; 27y "
test2 = test2[4:9]+" "+test2[13:26]+" "+test2[-5:-2]
test2 = test2.replace("@", "a")
test2="Name:"+test2.split()[0]+" "+"Designation:"+test2.split()[1]+" "+"Age:"+test2.split()[2]
print(test2)
# search functions:find() rfind() index() rindex() startswith() endswith()
test3="Hello, my name is Manoj Dalavoy. I am 24 years old."
print(test3.find("Manoj"))
print(test3.rfind("o"))
print(test3.index("o"))
print(test3.rindex("o"))
print(test3.startswith("Hello"))
print(test3.endswith("old."))
# validation functions:isalpha() isdigit() isspace() islower() isupper() istitle()
country="India"
print(country.isalpha())
print(country.isdigit())
print(country.isspace())
print(country.islower())
print(country.isupper())
print(country.istitle())