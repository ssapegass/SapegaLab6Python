import pandas as pd
from datetime import date
import os

CSV_FILE = 'employees.csv'
XLSX_FILE = 'employees_report.xlsx'
# Стовпці, які вимагаються для аркушів за категоріями
OUTPUT_COLUMNS = ['Прізвище', 'Ім\'я', 'По батькові', 'Стать', 'Дата народження', 'Вік'] 
AGE_CATEGORIES = ['younger_18', '18-45', '45-70', 'older_70']


def calculate_age(dob):
    """Обчислює вік (кількість повних років) на поточну дату."""
    try:
        today = date.today()
        # Конвертуємо рядок дати у datetime.date
        birth_date = pd.to_datetime(dob).date()
        
        # Обчислення віку (різниця у роках мінус 1, якщо день народження ще не настав)
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        return age
    except:
        return None # Повертаємо None, якщо дата некоректна

def get_age_category(age):
    """Визначає вікову категорію."""
    if age is None:
        return 'Unknown'
    elif age < 18:
        return 'younger_18'
    elif 18 <= age <= 45:
        return '18-45'
    elif 45 < age <= 70:
        return '45-70'
    else: # age > 70
        return 'older_70'

def run_program_2():
    print(f"Запуск програми 2: Створення файлу '{XLSX_FILE}'...")
    
    # 1. Перевірка та зчитування CSV
    if not os.path.exists(CSV_FILE):
        # Повідомлення про відсутність CSV
        print(f"\n❌ Повідомлення про відсутність, або проблеми при відкритті файлу CSV: Файл '{CSV_FILE}' не знайдено.")
        return

    try:
        # Зчитуємо дані з CSV. Важливо: вказуємо роздільник ';'
        df = pd.read_csv(CSV_FILE, sep=';')
    except Exception as e:
        # Повідомлення про проблеми при читанні CSV
        print(f"\n❌ Повідомлення про відсутність, або проблеми при відкритті файлу CSV: Помилка при читанні файлу: {e}")
        return

    # 2. Обробка даних
    
    # Додаємо стовпець "Вік"
    df['Вік'] = df['Дата народження'].apply(calculate_age)
    
    # Визначаємо вікову "Категорію" для кожного співробітника
    df['Категорія'] = df['Вік'].apply(get_age_category)
    
    # 3. Запис у XLSX файл
    try:
        # Створюємо об'єкт ExcelWriter для запису у файл
        with pd.ExcelWriter(XLSX_FILE, engine='openpyxl') as writer:
            
            # Аркуш 1: 'all' (записуємо всі дані)
            df.to_excel(writer, sheet_name='all', index=False)
            
            # Аркуші 2-5: За віковими категоріями
            for cat in AGE_CATEGORIES:
                # Фільтруємо дані за поточною категорією
                df_cat = df[df['Категорія'] == cat]
                
                # Записуємо у відповідний аркуш лише потрібні стовпці
                df_cat[OUTPUT_COLUMNS].to_excel(writer, sheet_name=cat, index=False)
        
        # Повідомлення про успішне завершення
        print("\n✅ Ok, програма завершила свою роботу успішно.")
        
    except Exception as e:
        # Повідомлення про неможливість створення XLSX
        print(f"\n❌ Повідомлення про неможливість створення XLSX файлу: {e}")

if __name__ == "__main__":
    run_program_2()