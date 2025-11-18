# UML Діаграми для системи управління фітнес-клубом

## 1. Загальна архітектура застосування

```
┌─────────────────────────────────────────────────────────┐
│           Presentation Layer (UI)                       │
│         (Console Interface)                              │
└────────────────────┬────────────────────────────────────┘
                     │ використовує
                     ▼
┌─────────────────────────────────────────────────────────┐
│         Business Logic Layer (BLL)                       │
│    (Services, DTOs, Business Rules)                     │
└────────────────────┬────────────────────────────────────┘
                     │ використовує
                     ▼
┌─────────────────────────────────────────────────────────┐
│         Data Access Layer (DAL)                          │
│    (Entities, Repositories, Unit of Work)               │
└────────────────────┬────────────────────────────────────┘
                     │ використовує
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Database (SQLite/SQLAlchemy)                │
└─────────────────────────────────────────────────────────┘
```

## 2. Діаграма класів - Data Access Layer

```
┌─────────────────────────────────────────────────────────┐
│                      BaseEntity                          │
│  + id: int                                              │
└─────────────────────────────────────────────────────────┘
                            ▲
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────┴──────┐  ┌─────────┴────────┐  ┌──────┴──────────┐
│   Location   │  │   Membership     │  │     Class      │
├──────────────┤  ├──────────────────┤  ├────────────────┤
│ + name: str  │  │ + type: str      │  │ + name: str    │
│ + address:   │  │ + price: float   │  │ + instructor:  │
│   str        │  │ + duration_days: │  │   str          │
│ + city: str  │  │   int            │  │ + capacity:    │
│              │  │ + is_network:    │  │   int          │
│              │  │   bool           │  │ + location_id: │
│              │  │                  │  │   int          │
└──────────────┘  └──────────────────┘  └────────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                    MembershipCard                        │
├─────────────────────────────────────────────────────────┤
│ + membership_id: int                                    │
│ + purchase_date: datetime                               │
│ + expiry_date: datetime                                 │
│ + is_active: bool                                       │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                    ClassSchedule                         │
├─────────────────────────────────────────────────────────┤
│ + class_id: int                                         │
│ + location_id: int                                      │
│ + start_time: datetime                                  │
│ + end_time: datetime                                    │
│ + day_of_week: int                                      │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                    Registration                          │
├─────────────────────────────────────────────────────────┤
│ + class_schedule_id: int                                │
│ + membership_card_id: int (nullable)                   │
│ + registration_date: datetime                          │
│ + is_one_time: bool                                     │
│ + payment_amount: float                                 │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│              IRepository<T>                             │
├─────────────────────────────────────────────────────────┤
│ + get_by_id(id: int) -> T                              │
│ + get_all() -> List[T]                                 │
│ + add(entity: T) -> None                                │
│ + update(entity: T) -> None                             │
│ + delete(id: int) -> None                               │
└─────────────────────────────────────────────────────────┘
                            ▲
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────┴──────┐  ┌─────────┴────────┐  ┌──────┴──────────┐
│ LocationRepo│  │ MembershipRepo   │  │  ClassRepo      │
└─────────────┘  └──────────────────┘  └─────────────────┘

┌─────────────────────────────────────────────────────────┐
│                  IUnitOfWork                            │
├─────────────────────────────────────────────────────────┤
│ + locations: IRepository<Location>                     │
│ + memberships: IRepository<Membership>                  │
│ + classes: IRepository<Class>                           │
│ + membership_cards: IRepository<MembershipCard>         │
│ + class_schedules: IRepository<ClassSchedule>          │
│ + registrations: IRepository<Registration>              │
│ + commit() -> None                                      │
│ + rollback() -> None                                    │
└─────────────────────────────────────────────────────────┘
                            ▲
                            │
┌─────────────────────────────────────────────────────────┐
│                  UnitOfWork                             │
└─────────────────────────────────────────────────────────┘
```

## 3. Діаграма класів - Business Logic Layer

```
┌─────────────────────────────────────────────────────────┐
│                    LocationDTO                          │
├─────────────────────────────────────────────────────────┤
│ + id: int                                               │
│ + name: str                                             │
│ + address: str                                          │
│ + city: str                                             │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                   MembershipDTO                         │
├─────────────────────────────────────────────────────────┤
│ + id: int                                               │
│ + type: str                                             │
│ + price: float                                          │
│ + duration_days: int                                    │
│ + is_network: bool                                      │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                    ClassDTO                             │
├─────────────────────────────────────────────────────────┤
│ + id: int                                               │
│ + name: str                                             │
│ + instructor: str                                       │
│ + capacity: int                                         │
│ + location_id: int                                      │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                  LocationService                        │
├─────────────────────────────────────────────────────────┤
│ - unit_of_work: IUnitOfWork                             │
│ - mapper: Mapper                                        │
│ + get_all_locations() -> List[LocationDTO]             │
│ + get_location_by_id(id: int) -> LocationDTO           │
│ + create_location(dto: LocationDTO) -> LocationDTO     │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                 MembershipService                        │
├─────────────────────────────────────────────────────────┤
│ - unit_of_work: IUnitOfWork                             │
│ - mapper: Mapper                                        │
│ + get_all_memberships() -> List[MembershipDTO]         │
│ + purchase_membership(membership_id: int) -> int        │
│ + get_active_cards() -> List[MembershipCardDTO]         │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                   ClassService                           │
├─────────────────────────────────────────────────────────┤
│ - unit_of_work: IUnitOfWork                             │
│ - mapper: Mapper                                        │
│ + get_classes_by_location(location_id: int)            │
│ + get_schedule_by_location(location_id: int)           │
│ + register_for_class(schedule_id: int,                  │
│   card_id: int = None, is_one_time: bool = False)       │
└─────────────────────────────────────────────────────────┘
```

## 4. Діаграма класів - Presentation Layer

```
┌─────────────────────────────────────────────────────────┐
│                  FitnessClubApp                          │
├─────────────────────────────────────────────────────────┤
│ - location_service: LocationService                     │
│ - membership_service: MembershipService                 │
│ - class_service: ClassService                           │
│ + run() -> None                                         │
│ - show_menu() -> None                                   │
│ - handle_choice(choice: str) -> None                    │
└─────────────────────────────────────────────────────────┘
```

## 5. Послідовність операцій (Sequence Diagram)

### Купівля абонементу
```
User -> UI: Вибрати "Купити абонемент"
UI -> MembershipService: purchase_membership(id)
MembershipService -> UnitOfWork: memberships.get_by_id(id)
UnitOfWork -> Repository: get_by_id(id)
Repository -> Database: SELECT
Database -> Repository: Membership
Repository -> UnitOfWork: Membership
UnitOfWork -> MembershipService: Membership
MembershipService -> UnitOfWork: membership_cards.add(card)
UnitOfWork -> Repository: add(card)
Repository -> Database: INSERT
UnitOfWork -> commit()
MembershipService -> UI: card_id
UI -> User: Підтвердження покупки
```

### Реєстрація на заняття
```
User -> UI: Записатися на заняття
UI -> ClassService: register_for_class(schedule_id, card_id)
ClassService -> UnitOfWork: class_schedules.get_by_id(id)
ClassService -> UnitOfWork: registrations.get_all()
ClassService: Перевірка вільних місць
ClassService -> UnitOfWork: registrations.add(registration)
UnitOfWork -> commit()
ClassService -> UI: Успішна реєстрація
UI -> User: Підтвердження
```

