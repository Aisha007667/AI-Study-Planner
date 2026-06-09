print("AI Study Planner")
print("----------------")

subject = input("Enter subject: ")
days = int(input("Days until exam: "))
hours = int(input("Study hours per day: "))

total_hours = days * hours

print("\nStudy Plan")
print("----------------")
print("Subject:", subject)
print("Total study time:", total_hours, "hours")

if days >= 10:
    print("Days 1-3: Learn basic concepts")
    print("Days 4-6: Practice exercises")
    print("Days 7-8: Review notes")
    print("Days 9-10: Mock tests")
elif days >= 5:
    print("Days 1-2: Review main topics")
    print("Days 3-4: Practice exercises")
    print("Day 5: Mock test and final revision")
else:
    print("Focus on key topics and practice questions")