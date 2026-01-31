print("Hello world")
print("Let's learn Python.")
print("Programming")
s = {"Sara": "A+", "Zahra": "B", "Nilo": "A+", "Fatima": "B+", "Ahmed": "B"}
print("The lenght of this dictionary is", len(s))
print(s["Sara"])
print(s.items())
print(s.keys())
print(s.values())
print("Sara's grade is", s["Sara"])

if "Ashley" in s:
    print("The key is in the dictonary")
else:
    print("The key is not in the dictionary.")

if "Sara" in s:
    print("Sara is a key in dictionary")
elif "Madia" in s:
    print("Mahdia is in dictionary")
else:
    print("None of them is a key in dictionary")

s["Sara"] = "A+"
s["Zahra"] = "B+"
print(s)
s.update({"Fatima": "A"})
s.update({"Ahmed": "B+"})
print(s)

s.pop("Ahmed")
print(s)
s.popitem()
print(s)
s.clear()
print(s)

l = {"Lisa": 5, "John": 10, "Medhi": 4, "Kitty": 8, "Sheldon": 7, "Bob": 8, "Jenny": 10}
for i in l:
    print (i)
    print("Thes score of",i, "is:", l[i])


st = input("Enter your text!")
frequency = {}
for i in st:
    if i in frequency:
       frequency[i] += 1
    else:
        frequency[i] = 1

print("Character frequency")
for key, value in frequency.items():
    print(key,":", value)

b = {"Facebook", "Twitter", "Instagram", "x", "Googele", "Amazon"}
b.update({"Twitter", "Instagram", "X", "Google", "Amazon"})
print(b)

b.add("eBay")
print(b)

newset = {"WhatsApp", "Viber"}
b.update(newset)
print(b)