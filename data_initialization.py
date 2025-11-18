from datetime import datetime, timedelta
from data_access.unit_of_work import UnitOfWork
from data_access.unit_of_work import UnitOfWork
from data_access.entities import Location, Membership, Class, ClassSchedule


def initialize_data():
    with UnitOfWork() as uow:
        if uow.locations.get_all():
            print("Дані вже ініціалізовані")
            return

        locations = [
            Location(name="Фітнес-клуб 'Центр'", address="вул. Хрещатик, 1", city="Київ"),
            Location(name="Фітнес-клуб 'Північ'", address="вул. Лібідська, 15", city="Київ"),
            Location(name="Фітнес-клуб 'Південь'", address="вул. Грушевського, 20", city="Київ"),
            Location(name="Фітнес-клуб 'Захід'", address="просп. Перемоги, 5", city="Львів"),
        ]

        for location in locations:
            uow.locations.add(location)

        uow.commit()

        memberships = [
            Membership(type="Стандартний", price=500.0, duration_days=30, is_network=False),
            Membership(type="Преміум", price=800.0, duration_days=30, is_network=False),
            Membership(type="Мережевий", price=1200.0, duration_days=30, is_network=True),
            Membership(type="Стандартний (3 місяці)", price=1300.0, duration_days=90, is_network=False),
            Membership(type="Мережевий (3 місяці)", price=3000.0, duration_days=90, is_network=True),
        ]

        for membership in memberships:
            uow.memberships.add(membership)

        uow.commit()

        all_locations = uow.locations.get_all()

        classes_data = [
            {"name": "Йога", "instructor": "Олена Петренко", "capacity": 15},
            {"name": "Фітнес", "instructor": "Іван Коваленко", "capacity": 20},
            {"name": "Плавання", "instructor": "Марія Сидоренко", "capacity": 10},
            {"name": "Аеробіка", "instructor": "Оксана Мельник", "capacity": 25},
            {"name": "Силові тренування", "instructor": "Андрій Шевченко", "capacity": 12},
        ]

        for location in all_locations:
            for class_data in classes_data:
                class_entity = Class(
                    name=class_data["name"],
                    instructor=class_data["instructor"],
                    capacity=class_data["capacity"],
                    location_id=location.id
                )
                uow.classes.add(class_entity)

        uow.commit()

        schedule_times = [
            {"day": 0, "start": "09:00", "end": "10:00"},
            {"day": 0, "start": "18:00", "end": "19:00"},
            {"day": 2, "start": "09:00", "end": "10:00"},
            {"day": 2, "start": "18:00", "end": "19:00"},
            {"day": 4, "start": "09:00", "end": "10:00"},
            {"day": 4, "start": "18:00", "end": "19:00"},
            {"day": 6, "start": "10:00", "end": "11:00"},
        ]

        all_classes = uow.classes.get_all()

        for class_entity in all_classes:
            for schedule_time in schedule_times:
                schedule = ClassSchedule(
                    class_id=class_entity.id,
                    location_id=class_entity.location_id,
                    start_time=schedule_time["start"],
                    end_time=schedule_time["end"],
                    day_of_week=schedule_time["day"]
                )
                uow.class_schedules.add(schedule)

        uow.commit()

        print("✅ Початкові дані успішно завантажено!")

