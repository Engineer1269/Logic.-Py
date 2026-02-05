total_score = 0
num_students = 5

for i in range(num_students):
    print(f"\n--- Student {i+1} ---")
    name = input("Enter name: ")
    
    while True:
        score = int(input("Enter score (0-100): "))
        if 0 <= score <= 100:
            break  
        else:
            print("Invalid input! Please enter a score between 0 and 100.")
    total_score += score
    if score >= 90:
        print(f"Status: {name} - Accepted (Engineering)")
    elif score >= 75:
        print(f"Status: {name} - Accepted (General Science)")
    else:
        print(f"Status: {name} - Pending")

average = total_score / num_students
print("\n" + "="*20)
print(f"Class Average: {average}")
print("="*20)