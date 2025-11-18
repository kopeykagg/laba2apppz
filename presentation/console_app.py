from data_access.unit_of_work import UnitOfWork
from business_logic.services.location_service import LocationService
from business_logic.services.membership_service import MembershipService
from business_logic.services.class_service import ClassService
from business_logic.exceptions import (
    BusinessLogicError, EntityNotFoundError, ValidationError,
    CapacityExceededError, MembershipExpiredError, InvalidLocationError
)


class FitnessClubApp:
    def __init__(self):
        self._unit_of_work = UnitOfWork()
        self._location_service = LocationService(self._unit_of_work)
        self._membership_service = MembershipService(self._unit_of_work)
        self._class_service = ClassService(self._unit_of_work)

    def run(self):
        print("=" * 60)
        print("Система управління фітнес-клубом")
        print("=" * 60)

        while True:
            self._show_menu()
            choice = input("\nВиберіть опцію: ").strip()

            if choice == "0":
                print("До побачення!")
                break

            try:
                self._handle_choice(choice)
            except BusinessLogicError as e:
                print(f"\n❌ Помилка: {e}")
            except Exception as e:
                print(f"\n❌ Невідома помилка: {e}")

            input("\nНатисніть Enter для продовження...")

    def _show_menu(self):
        print("\n" + "=" * 60)
        print("ГОЛОВНЕ МЕНЮ")
        print("=" * 60)
        print("1. Переглянути локації клубів")
        print("2. Переглянути типи абонементів")
        print("3. Купити абонемент")
        print("4. Переглянути мої абонементи")
        print("5. Переглянути розклад занять")
        print("6. Записатися на заняття (з абонементом)")
        print("7. Записатися на заняття (разова оплата)")
        print("0. Вихід")
        print("=" * 60)

    def _handle_choice(self, choice: str):
        if choice == "1":
            self._show_locations()
        elif choice == "2":
            self._show_memberships()
        elif choice == "3":
            self._purchase_membership()
        elif choice == "4":
            self._show_my_cards()
        elif choice == "5":
            self._show_schedule()
        elif choice == "6":
            self._register_with_card()
        elif choice == "7":
            self._register_one_time()
        else:
            print("❌ Невірний вибір!")

    def _show_locations(self):
        print("\n" + "=" * 60)
        print("ЛОКАЦІЇ ФІТНЕС-КЛУБІВ")
        print("=" * 60)

        locations = self._location_service.get_all_locations()
        if not locations:
            print("Локації не знайдено")
            return

        for i, location in enumerate(locations, 1):
            print(f"{i}. {location}")

    def _show_memberships(self):
        print("\n" + "=" * 60)
        print("ТИПИ АБОНЕМЕНТІВ")
        print("=" * 60)

        memberships = self._membership_service.get_all_memberships()
        if not memberships:
            print("Абонементи не знайдено")
            return

        for i, membership in enumerate(memberships, 1):
            print(f"{i}. ID: {membership.id} - {membership}")

    def _purchase_membership(self):
        print("\n" + "=" * 60)
        print("КУПІВЛЯ АБОНЕМЕНТУ")
        print("=" * 60)

        memberships = self._membership_service.get_all_memberships()
        if not memberships:
            print("Абонементи не знайдено")
            return

        print("\nДоступні абонементи:")
        for membership in memberships:
            print(f"  ID: {membership.id} - {membership}")

        try:
            membership_id = int(input("\nВведіть ID абонементу для покупки: "))
            membership = self._membership_service.get_membership_by_id(membership_id)
            if not membership:
                print("❌ Абонемент не знайдено")
                return

            location_id = None
            locations = self._location_service.get_all_locations()
            if not membership.is_network:
                print("\nДоступні локації (виберіть локацію для абонементу):")
            else:
                print("\nДоступні локації (виберіть локацію покупки для визначення міста):")

            for i, loc in enumerate(locations, 1):
                print(f"{i}. {loc}")
            loc_choice = int(input("\nВиберіть номер локації: ")) - 1
            if 0 <= loc_choice < len(locations):
                location_id = locations[loc_choice].id
            else:
                print("❌ Невірний вибір локації")
                return

            card_dto = self._membership_service.purchase_membership(membership_id, location_id)
            print(f"\n✅ Абонемент успішно куплено! ID картки: {card_dto.id}")
        except (ValueError, BusinessLogicError) as e:
            print(f"❌ Помилка: {e}")

    def _show_my_cards(self):
        print("\n" + "=" * 60)
        print("МОЇ АБОНЕМЕНТНІ КАРТКИ")
        print("=" * 60)

        cards = self._membership_service.get_active_cards()
        if not cards:
            print("У вас немає активних абонементів")
            return

        for i, card in enumerate(cards, 1):
            print(f"{i}. [ID {card.id}] {card}")

    def _show_schedule(self):
        print("\n" + "=" * 60)
        print("РОЗКЛАД ЗАНЯТЬ")
        print("=" * 60)

        locations = self._location_service.get_all_locations()
        if not locations:
            print("Локації не знайдено")
            return

        print("\nДоступні локації:")
        for i, location in enumerate(locations, 1):
            print(f"{i}. {location}")

        try:
            choice = input("\nВиберіть номер локації (або 0 для всього розкладу): ").strip()

            if choice == "0":
                schedules = self._class_service.get_all_schedules()
            else:
                location_idx = int(choice) - 1
                if 0 <= location_idx < len(locations):
                    location_id = locations[location_idx].id
                    schedules = self._class_service.get_schedule_by_location(location_id)
                else:
                    print("❌ Невірний вибір")
                    return

            if not schedules:
                print("Розклад не знайдено")
                return

            print("\nРозклад:")
            for schedule in schedules:
                print(f"  • {schedule}")

        except (ValueError, IndexError) as e:
            print(f"❌ Помилка: {e}")

    def _register_with_card(self):
        print("\n" + "=" * 60)
        print("РЕЄСТРАЦІЯ НА ЗАНЯТТЯ (З АБОНЕМЕНТОМ)")
        print("=" * 60)

        cards = self._membership_service.get_active_cards()
        if not cards:
            print("У вас немає активних абонементів")
            return

        print("\nВаші активні абонементи:")
        for i, card in enumerate(cards, 1):
            print(f"{i}. [ID {card.id}] {card}")

        schedules = self._class_service.get_all_schedules()
        if not schedules:
            print("Розклад не знайдено")
            return

        print("\nДоступний розклад:")
        for i, schedule in enumerate(schedules, 1):
            print(f"{i}. {schedule}")

        try:
            card_input = input("\nВиберіть номер абонементу або введіть ID картки: ").strip()
            card_id = None

            if card_input.isdigit():
                card_number = int(card_input)

                if 1 <= card_number <= len(cards):
                    card_id = cards[card_number - 1].id
                else:
                    matching_card = next((card for card in cards if card.id == card_number), None)
                    if matching_card:
                        card_id = matching_card.id

            if card_id is None:
                print("❌ Невірний вибір абонементу. Введіть номер зі списку або дійсний ID.")
                return

            schedule_idx = int(input("Виберіть номер заняття: ")) - 1
            if not (0 <= schedule_idx < len(schedules)):
                print("❌ Невірний вибір заняття")
                return

            schedule_id = schedules[schedule_idx].id

            registration_dto = self._class_service.register_for_class(schedule_id, card_id=card_id, is_one_time=False)
            print(f"\n✅ Успішно зареєстровано на заняття! Реєстрація #{registration_dto.id}")

        except (ValueError, IndexError, BusinessLogicError) as e:
            print(f"❌ Помилка: {e}")

    def _register_one_time(self):
        print("\n" + "=" * 60)
        print("РЕЄСТРАЦІЯ НА ЗАНЯТТЯ (РАЗОВА ОПЛАТА)")
        print("=" * 60)

        schedules = self._class_service.get_all_schedules()
        if not schedules:
            print("Розклад не знайдено")
            return

        print("\nДоступний розклад:")
        for i, schedule in enumerate(schedules, 1):
            print(f"{i}. {schedule}")

        try:
            schedule_idx = int(input("\nВиберіть номер заняття: ")) - 1
            if not (0 <= schedule_idx < len(schedules)):
                print("❌ Невірний вибір")
                return

            payment = float(input("Введіть суму оплати: "))
            schedule_id = schedules[schedule_idx].id

            registration_dto = self._class_service.register_for_class(
                schedule_id,
                card_id=None,
                is_one_time=True,
                payment_amount=payment
            )
            print(f"\n✅ Успішно зареєстровано на заняття! Реєстрація #{registration_dto.id}, оплачено: {payment} грн")

        except (ValueError, IndexError, BusinessLogicError) as e:
            print(f"❌ Помилка: {e}")

