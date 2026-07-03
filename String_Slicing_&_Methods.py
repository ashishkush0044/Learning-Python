# STRING SLICING AND METHODS
# String Slicing: indexing ko slice karane ke liye Square bracket ([]) ka use krte hai
'''
name="ASHISH KUSWAH"
print("Separate first name: ",name[0:6])
print("Separate again first name: ",name[:6])
print("Separate last name: ",name[-6:-1])
print("Separate again last name: ",name[-6:])
'''
# String Methods:

#1. Upper case() :- capital all words 
'''
text="learn python"
newtext=text.upper()
print("output of upper case: ",newtext)

text1="learn python"
print("output of upper case again: ",text.upper())
'''
#2. Lower Case() :- small all words
'''
text3="HEY, ASHISH"
print("output of lower case: ",text3.lower())
'''
#3. Title Case() :- capitalised the first letter of word
'''
text4="my name is ashish kushwah"
print("output of titile case: ",text4.title())
'''
#4. Strip Case() :- remobve extra spaces from start and end 
'''
text5="     Hello Riya     "
print("output of strip case: ",text5.strip())
'''
#5. Replace Case() :- replace word or text
'''
text6="Python is hard"
print("output of replace case: ",text6.replace("hard","easy"))
'''
#6. find Case() :- find index number
'''
text7="I am ashish"
print("output of find case: ",text7.find("am"))
'''
#7. Count Case() :- count text/word means how many times a word or text appear in variable 
'''
text8="I am ashish"
print("output of count case for text: ",text8.count("s"))

text9="I am ashish kushwah and I kushwah & my father cast is also kushwah"
print("Again output of count case for word: ",text9.count("kushwah"))
'''
#8. Split Case() :- split text into a string text list
'''
detail="name, age, dob, location"
print("output of split case: ",detail.split(","))
'''
#9. Join Case() :- Join the list elements
'''
add=["Data","Science"]
print("output of join case: ","-".join(add))

add1=["Math","matics"]
print("output of joing case: ","".join(add1))

add2=["Ashish","Kushwah"]
print("output of join case: ","_".join(add2))

add3=["Type","Casting"]
print("output of join case: "," ".join(add3))
'''
#10. Startwith & Endswith case() :- Give output on true false
#10.1 Startwith case()
'''
line="i am ashish kushwah"
print("output of startwith case: ",line.startswith("i"))

line2="i am ashish kushwah"
print("output of startwith case: ",line2.startswith("am"))
'''
#10.2 Endswith case()
line3="i am ashish kushwah"
print("output of endswith case: ",line3.endswith("kushwah"))

line4="i am ashish kushwah"
print("output of endswith case: ",line4.endswith("am"))
