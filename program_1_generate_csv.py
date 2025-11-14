PATRONYMICS_MALE = [
    "Олександрович", "Іванович", "Сергійович", "Андрійович", "Миколайович",
    "Васильович", "Вікторович", "Петрович", "Володимирович", "Дмитрович",
    "Богданович", "Тарасович", "Юрійович", "Павлович", "Максимович",
    "Романович", "Олегович", "Артемович", "Євгенович", "Денисович",
    "Григорович", "Михайлович", "Валентинович", "Костянтинович", "Станіславович"
]

PATRONYMICS_FEMALE = [
    "Олександрівна", "Іванівна", "Сергіївна", "Андріївна", "Миколаївна",
    "Василівна", "Вікторівна", "Петрівна", "Володимирівна", "Дмитрівна",
    "Богданівна", "Тарасівна", "Юріївна", "Павлівна", "Максимівна",
    "Романівна", "Олегівна", "Артемівна", "Євгенівна", "Денисівна",
    "Григорівна", "Михайлівна", "Валентинівна", "Костянтинівна", "Станіславівна"
]

import csv
import random
from datetime import date, timedelta
from faker import Faker
import os

# --- Конфігурація ---
OUTPUT_FILE = 'employees.csv'
TOTAL_RECORDS = 550  # Завдання вимагає не менше 500
NUM_FEMALE = int(TOTAL_RECORDS * 0.40)
NUM_MALE = TOTAL_RECORDS - NUM_FEMALE

# Ініціалізація Faker з українською локалізацією
fake = Faker(locale='uk_UA')


# --- Допоміжні функції ---

def random_date_of_birth():
    """Генерує випадкову дату народження від 1938 до 2008 року."""
    start_date = date(1938, 1, 1)
    end_date = date(2008, 12, 31)
    
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    
    random_number_of_days = random.randrange(days_between_dates)
    
    return (start_date + timedelta(days=random_number_of_days)).strftime("%Y-%m-%d")

def generate_employee(gender):
    """Генерує дані співробітника залежно від статі."""
    if gender == 'Чоловіча':
        last_name = fake.last_name_male()
        first_name = fake.first_name_male()
        patronymic = random.choice(PATRONYMICS_MALE)
    else: # Жіноча
        last_name = fake.last_name_female()
        first_name = fake.first_name_female()
        patronymic = random.choice(PATRONYMICS_FEMALE)

    # Email генеруємо, щоб він виглядав більш реалістично
    email_name = first_name.lower() + '.' + last_name.lower() + random.choice(['@corp.ua', '@firm.com', '@work.net'])
    email_name = email_name.replace('\'', '') # Видаляємо апострофи для email

    return {
        'Прізвище': last_name,
        'Ім\'я': first_name,
        'По батькові': patronymic,
        'Стать': gender,
        'Дата народження': random_date_of_birth(),
        'Посада': fake.job(),
        'Місто проживання': fake.city(),
        'Адреса проживання': fake.street_address(),
        'Телефон': fake.phone_number(),
        'Email': email_name
    }


# --- Основна логіка ---

def run_program_1():
    all_employees = []
    
    # Створюємо список статей згідно з потрібним співвідношенням (60% Ч, 40% Ж)
    genders = ['Жіноча'] * NUM_FEMALE + ['Чоловіча'] * NUM_MALE
    random.shuffle(genders)  # Перемішуємо для довільного порядку

    print(f"Генерування {TOTAL_RECORDS} записів: {NUM_MALE} Чоловіча, {NUM_FEMALE} Жіноча...")

    for gender in genders:
        employee = generate_employee(gender)
        all_employees.append(employee)

    # Збереження у CSV файл
    try:
        # Визначаємо заголовки стовпців
        fieldnames = list(all_employees[0].keys())
        
        # Відкриваємо файл для запису. Використовуємо 'utf-8' для кирилиці.
        with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as csvfile:
            # Використовуємо ';' як роздільник (delimiter) для кращої сумісності з Excel
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter=';') 
            
            writer.writeheader()
            writer.writerows(all_employees)

        print(f"\n✅ Ok, створено файл '{OUTPUT_FILE}' з {len(all_employees)} записами.")
        print(f"   Файл збережено у папці: {os.getcwd()}")


    except Exception as e:
        print(f"\n❌ Помилка при створенні CSV файлу: {e}")

if __name__ == "__main__":
    run_program_1()