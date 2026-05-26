import csv

class ScheduleManager:
    def __init__(self, filename="schedule.csv"):
        self.filename = filename
        self.schedule = []
        self.load()

    def load(self):
        with open(self.filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            self.schedule = [row for row in reader]

    def save(self):
        fieldnames = ["day", "time", "subject", "teacher", "room"]
        with open(self.filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.schedule)

    def add(self, day, time, subject, teacher="", room=""):
        new_item = {
            "day": day,
            "time": time,
            "subject": subject,
            "teacher": teacher,
            "room": room,
        }
        self.schedule.append(new_item)
        self.save()
        print(f"Добавлено: {subject} в {day} {time}")

    def get_by_day(self, day):
        result = [item for item in self.schedule if item["day"] == day]
        print(f"\nЗанятия в {day}:")
        if result:
            for item in result:
                print(f"  {item['time']} — {item['subject']} ({item['teacher']}, ауд. {item['room']})")
        else:
            print("  Занятий нет")
        return result

    def update(self, day, time, subject, new_subject):
        for item in self.schedule:
            if item["day"] == day and item["time"] == time and item["subject"] == subject:
                item["subject"] = new_subject
                self.save()
                print(f"Обновлено: {subject} -> {new_subject}")
                return
        print("Запись не найдена")

    def delete(self, day, time, subject):
        before = len(self.schedule)
        self.schedule = [
            item for item in self.schedule
            if not (item["day"] == day and item["time"] == time and item["subject"] == subject)
        ]
        if len(self.schedule) < before:
            self.save()
            print(f"Удалено: {subject} ({day} {time})")
        else:
            print("Запись не найдена")

    def show_all(self):
        print(f"\nВсего занятий в расписании: {len(self.schedule)}")
        for item in self.schedule:
            print(f"  {item['day']} {item['time']} — {item['subject']}")


if __name__ == "__main__":
    manager = ScheduleManager("schedule.csv")
    manager.show_all()
    manager.add("Saturday", "09:00", "Elective", "Белова Х.Х.", "405")
    manager.get_by_day("Monday")
    manager.delete("Saturday", "09:00", "Elective")
    manager.show_all()