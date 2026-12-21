class Student:
    def __init__(self, sid, fullname, gpa, unit):
        self.sid = sid
        self.fullname = fullname
        self.gpa = gpa
        self.unit = unit

    def enrollFee(self):
        return 0

    def isGraduate(self):
        return False


class WorkdayStudent(Student):
    def __init__(self, sid, fullname, gpa, unit, activityHour, engScore, itScore):
        super().__init__(sid, fullname, gpa, unit)
        self.activityHour = activityHour
        self.engScore = engScore
        self.itScore = itScore

    def enrollFee(self):
        return 13000 * 8

    def isGraduate(self):
        return (
            self.gpa >= 2.00
            and self.activityHour >= 160
            and self.engScore == True
            and self.itScore == True
        )


class WeekendStudent(Student):
    def enrollFee(self):
        return self.unit * 600

    def isGraduate(self):
        return self.gpa >= 2.00


if __name__ == "__main__":
    std1 = WorkdayStudent("65001", "สมชาย ใจดี", 3.25, 130, 180, True, True)
    print(f"ชื่อ: {std1.fullname} (ภาคปกติ)")
    print(f"ค่าเทอมตลอดหลักสูตร: {std1.enrollFee():,} บาท")
    print(f"สถานะจบการศึกษา: {std1.isGraduate()}")
    print("-" * 35)

    std2 = WeekendStudent("65002", "สมหญิง รักเรียน", 2.50, 120)
    print(f"ชื่อ: {std2.fullname} (ภาคเสาร์-อาทิตย์)")
    print(f"ค่าเทอม: {std2.enrollFee():,} บาท")
    print(f"สถานะจบการศึกษา: {std2.isGraduate()}")