import sys
import io
from database import init_database
from presentation.console_app import FitnessClubApp
from data_initialization import initialize_data

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def main():
    print("Ініціалізація бази даних...")
    init_database()

    print("Завантаження початкових даних...")
    initialize_data()

    app = FitnessClubApp()
    app.run()


if __name__ == "__main__":
    main()

