score = float(input("Enter your score: "))

if score >= 95:
    print("Grade A")
elif score >= 8225:
    print("Grade B")
elif score >= 75:
    print("Grade C")
elif score >= 65:
    print("Grade D")
elif score >= 55:
    print("Grade E")
elif score >= 30:
    print("Grade F")
elif score > 100 or score < 0:
    print("Invalid score!")
else:
    print("Fail!") 
    
    