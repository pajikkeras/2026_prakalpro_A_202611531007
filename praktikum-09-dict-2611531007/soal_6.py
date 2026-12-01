schedule = {
    
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],

}

busiestday = ""
maxcourses = 0

for day, courses in schedule.items():
    if len(courses) > maxcourses:
        maxcourses = len(courses)
        busiestday = day

print(f"Busiest day: {busiestday} ({maxcourses} courses)")

course = input("Masukkan nama mata kuliah: ")
daycount = 0

for courses in schedule.values():
    if course in courses:
        daycount += 1

print(f"{course}: {daycount} days") 