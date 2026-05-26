from Schedule_record import ScheduleRecord
from Schedule_manager import ScheduleManager
from Schedule_iterator import ScheduleIterator
from Schedule_filter import ScheduleFilter
from Schedule_api import ScheduleAPI


def main():
    print("=" * 60)
    print("       ПРОЕКТ: РАСПИСАНИЕ ЗАНЯТИЙ")
    print("=" * 60)

    #ScheduleRecord (задания 1-3)
    print("\nScheduleRecord:")
    record = ScheduleRecord("schedule.csv")
    record.show_all()
    record.create_record("Friday", "15:40", "Databases", "Новиков Г.Г.", "Lab2")
    record.check_conflicts()

    #ScheduleManager ( 4-6)
    print("\nScheduleManager:")
    manager = ScheduleManager("schedule.csv")
    manager.add("Saturday", "09:00", "Elective", "Белова Х.Х.", "405")
    manager.get_by_day("Monday")
    manager.delete("Saturday", "09:00", "Elective")
    manager.show_all()

    #ScheduleIterator (7-8)
    print("\nScheduleIterator:")
    iterator = ScheduleIterator("schedule.csv")
    iterator.show_day("Wednesday")
    iterator.save_to_json("schedule.json")

    # ScheduleFilter (9-12)
    print("\nScheduleFilter:")
    flt = ScheduleFilter("schedule.csv")
    flt.filter_by_subject("Math")
    flt.filter_by_teacher("Kozlov D.D.")
    flt.intersection("Monday", "Thursday")
    flt.count_by_day()

    #ScheduleAPI (13-14)
    print("\nScheduleAPI:")
    api = ScheduleAPI("schedule.csv")
    api.plot_by_day()


    print("\n" + "=" * 60)
    print("Всё выполнено!")
    print("=" * 60)


if __name__ == "__main__":
    main()