import csv
import json

class ScheduleIterator:
    def __init__(self, filename="schedule.csv"):
        self.filename = filename
        self.schedule = []
        self.load()

    def load(self):
        with open(self.filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            self.schedule = [row for row in reader]

    def by_day(self, day):
        for item in self.schedule:
            if item["day"] == day:
                yield item

    def show_day(self, day):
        print(f"\nИтератор для дня: {day}")
        count = 0
        for item in self.by_day(day):
            print(f"  {item['time']} — {item['subject']} (ауд. {item['room']})")
            count += 1
        if count == 0:
            print("  Занятий нет")

    def save_to_json(self, output_file="schedule.json"):
        result = {}
        for item in self.schedule:
            day = item["day"]
            if day not in result:
                result[day] = []
            result[day].append(item)

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"\nРасписание сохранено в {output_file}")
        print(f"Дней в расписании: {len(result)}")
        return result



import csv
import json

class ScheduleIterator:
    def __init__(self, filename="schedule.csv"):
        self.filename = filename
        self.schedule = []
        self.load()

    def load(self):
        with open(self.filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            self.schedule = [row for row in reader]

    def by_day(self, day):
        for item in self.schedule:
            if item["day"] == day:
                yield item

    def show_day(self, day):
        print(f"\nИтератор для дня: {day}")
        count = 0
        for item in self.by_day(day):
            print(f"  {item['time']} — {item['subject']} (ауд. {item['room']})")
            count += 1
        if count == 0:
            print("  Занятий нет")

    def save_to_json(self, output_file="schedule.json"):
        result = {}
       5 for item in self.schedule:
            day = item["day"]
            if day not in result:
                result[day] = []
            result[day].append(item)

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"\nРасписание сохранено в {output_file}")
        print(f"Дней в расписании: {len(result)}")
        return result



if __name__ == "__main__":
    obj = ScheduleIterator("schedule.csv")
    print("Итератор — пары в Monday:")
    for lesson in obj.by_day("Monday"):
        print(lesson)
    obj.save_to_json("schedule.json")