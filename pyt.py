print("This is my first file being pushed to Github by Git bash.")

r = {"Mariam": 50, "Zahra": 43, "Sara": 38, "Zakia": 85, "Adela": 99}
for i,l in r.items():
    if l < 50:
        print("\nyou failed the exam. Your score is below 50", i)
    elif 70<l<80:
        print("\nGood job,",i)
    elif 50<l<70:
        print("\nNot bad", i)
    else:
        print("\nExcellent. Your score is higher than 80", i)