import pandas as pd
import matplotlib.pyplot as plt
from fastapi import FastAPI
import uvicorn

class ScheduleAPI:
    def __init__(self, filename="schedule.csv"):
        self.filename = filename
        self.df = pd.read_csv(filename)
        self.app = FastAPI(title="Schedule API")
        self.setup_routes()

    def plot_by_day(self):
        count = self.df.groupby("day")["subject"].count()
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        count = count.reindex([d for d in days if d in count.index])
        plt.figure(figsize=(8, 5))
        дни = count.index
        количество_пар = count.values
        plt.bar(дни, количество_пар, color="steelblue")
        plt.bar(count.index, count.values, color="steelblue")
        plt.title("Загрузка по дням недели")
        plt.xlabel("День")
        plt.ylabel("Количество пар")
        plt.savefig("schedule_chart.png")
        plt.show()
        print("\nГрафик сохранён: schedule_chart.png")

    def setup_routes(self):
        df = self.df

        @self.app.get("/")
        def root():
            return {"message": "Schedule API работает!"}

        @self.app.get("/schedule")
        def get_all():
            return df.to_dict(orient="records")

        @self.app.get("/schedule/{day}")
        def get_by_day(day: str):
            result = df[df["day"] == day].to_dict(orient="records")
            if not result:
                return {"error": f"Нет занятий в {day}"}
            return result

        @self.app.get("/subjects")
        def get_subjects():
            return {"subjects": sorted(df["subject"].unique().tolist())}

        @self.app.get("/teachers")
        def get_teachers():
            return {"teachers": sorted(df["teacher"].unique().tolist())}

    def run(self, host="127.0.0.1", port=8000):
        uvicorn.run(self.app, host=host, port=port)


if __name__ == "__main__":
    api = ScheduleAPI("schedule.csv")
    api.plot_by_day()
    api.run()