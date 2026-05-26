import csv

class ScheduleRecord:
    def __init__(self, filename="schedule.csv"):
        self.filename = filename
        self.records = []
        self.load_data()

    def load_data(self):
        with open(self.filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.records.append(row)

    def create_record(self, day, time, subject, teacher="", room=""):
        record = {
            "day": day,
            "time": time,
            "subject": subject,
            "teacher": teacher,
            "room": room,
        }
        self.records.append(record)
        return record

    def show_all(self):
        print("\nВсе занятия:")
        print(f"{'День':<12} {'Время':<8} {'Предмет':<20} {'Преподаватель':<20} {'Аудитория'}")
        for r in self.records:
            print(f"{r['day']:<12} {r['time']:<8} {r['subject']:<20} {r['teacher']:<20} {r['room']}")

    def check_conflicts(self):
        print("\nПроверка конфликтов времени:")
        conflicts = []

        for i in range(len(self.records)):
            for j in range(i + 1, len(self.records)):
                r1 = self.records[i]
                r2 = self.records[j]
                if r1["day"] == r2["day"] and r1["time"] == r2["time"]:
                    conflicts.append((r1, r2))

        if conflicts:
            print(f"Найдено конфликтов: {len(conflicts)}")
            for c in conflicts:
                print(f"  {c[0]['day']} {c[0]['time']}: {c[0]['subject']} и {c[1]['subject']}")
        else:
            print("Конфликтов нет!")

        return conflicts
if __name__ == "__main__":
    record = ScheduleRecord("schedule.csv")
    record.show_all()
    record.create_record("Friday", "15:40", "Databases", "Новиков Г.Г.", "Lab2")
    record.show_all()
    record.check_conflicts()