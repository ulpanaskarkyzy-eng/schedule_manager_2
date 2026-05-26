import pandas as pd

class ScheduleFilter:
    def __init__(self, filename="schedule.csv"):
        self.filename = filename
        self.df = pd.read_csv(filename)

    def filter_by_subject(self, subject):
        result = self.df[self.df["subject"] == subject]
        print(f"\nФильтр по предмету '{subject}':")
        print(result.to_string(index=False))
        return result

    def filter_by_teacher(self, teacher):
        result = self.df[self.df["teacher"] == teacher]
        print(f"\nФильтр по преподавателю '{teacher}':")
        print(result.to_string(index=False))
        return result

    def intersection(self, day1, day2):
        subjects_day1 = set(self.df[self.df["day"] == day1]["subject"])
        subjects_day2 = set(self.df[self.df["day"] == day2]["subject"])
        common = subjects_day1.intersection(subjects_day2)
        print(f"\nОбщие предметы в {day1} и {day2}:")
        if common:
            for s in common:
                print(f"  - {s}")
        else:
            print("  Общих предметов нет")
        return common

    def count_by_day(self):
        grouped = self.df.groupby("day")["subject"].count().reset_index()
        grouped.columns = ["day", "count"]
        grouped = grouped.sort_values("count", ascending=False)
        print("\nКоличество занятий по дням (groupby):")
        print(grouped.to_string(index=False))
        return grouped

obj = ScheduleFilter("schedule.csv")
obj.filter_by_subject("Physics")
obj.filter_by_teacher("Ardak A.A.")
obj.intersection("Monday", "Friday")
obj.count_by_day()