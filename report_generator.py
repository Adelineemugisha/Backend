def calculate_average(backend, frontend, design):
    total= backend + frontend + design
    return total/3
def get_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "E"
def create_student_report(name, backend, fronted, design):
    average = calculate_average(backend, fronted, design)
    grade = get_grade(average)
    report = {
        'name': name,
        'backend': backend,
        'frontend': fronted,
        'design': design,
        'average': average,
        'grade': grade
    }
    return report
name = input("enter students name:")
backend = int(input ("enter backend marks:"))
frontend = int(input("enter frontend marks:"))
design = int(input ("enetr design marks:"))
final_report = create_student_report(name, design, frontend, backend)
print (final_report)