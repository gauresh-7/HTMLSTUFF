word=input("whats the word")
a=[char for char in word]
print(a)
if "a" in a:
    print("i found an a, it has a vowel")
elif "i" in a:
    print("i found an i , it has a vowel")
elif "e" in a:
    print("i found an e , it has a vowel")
elif "o" in a:
    print("i found an o , it has a vowel")
elif "u" in a:
    print("i found an u , it has a vowel")  
else:
    print("good job , you outsmarted me , not a big achievement haha")