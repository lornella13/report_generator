
def calculate_average(m1, m2, m3):
    return (m1 + m2 + m3) / 3
def get_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    elif average >= 50:
        return 'E'
    else:
        return 'F'

def generate_report(name, mark1, mark2, mark3):
    average = calculate_average(mark1, mark2, mark3)
    grade = get_grade(average)
    report = {
        'Name': name,
        'Backend Marks': mark1,
        'Frontend Marks': mark2,
        'Design Marks': mark3,
        'Average Marks': average,
        'Grade': grade  
       
    }
    return report
def main():
     name = input("Enter student name: ")
     Backend = float(input("Enter Backend marks: "))
     Frontend = float(input("Enter Frontend marks: "))
     Design = float(input("Enter Design marks: "))
     student_report = generate_report(name, Backend, Frontend, Design)
     print("\noutput:")
     print(student_report)

if __name__ == "__main__":
 main()