import pandas as pd
import matplotlib.pyplot as plt
from datetime import date
import os

CSV_FILE = 'employees.csv'
# Вікові категорії для правильного відображення порядку на діаграмах
AGE_CATEGORY_ORDER = ['younger_18', '18-45', '45-70', 'older_70']

# --- Налаштування Matplotlib для кирилиці ---
# Встановлюємо набір шрифтів, що підтримує кирилицю, для коректного відображення тексту на діаграмах.
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Tahoma']
plt.rcParams['axes.unicode_minus'] = False 


def calculate_age(dob):
    """Обчислює вік (кількість повних років) на поточну дату."""
    try:
        today = date.today()
        birth_date = pd.to_datetime(dob).date()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        return age
    except:
        return None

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
    else:
        return 'older_70'

def run_program_3():
    print("Запуск програми 3: Аналіз даних та побудова діаграм...")

    # 1. Перевірка та зчитування CSV
    if not os.path.exists(CSV_FILE):
        print(f"\n❌ Повідомлення про відсутність, або проблеми при відкритті файлу CSV: Файл '{CSV_FILE}' не знайдено.")
        return

    try:
        # Зчитуємо дані з CSV. Важливо: вказуємо роздільник ';'
        df = pd.read_csv(CSV_FILE, sep=';')
        print("✅ Ok. Файл CSV успішно завантажено.")
    except Exception as e:
        print(f"\n❌ Повідомлення про відсутність, або проблеми при відкритті файлу CSV: Помилка при читанні файлу: {e}")
        return

    # Додаємо Вік та Категорію
    df['Вік'] = df['Дата народження'].apply(calculate_age)
    df['Категорія'] = df['Вік'].apply(get_age_category)

    # --- 2. Рахує кількість співробітників чоловічої і жіночої статі ---
    gender_counts = df['Стать'].value_counts()
    print("\n--- 1. Кількість співробітників за статтю ---")
    print(gender_counts)
    
    # Діаграма 1: Розподіл за статтю
    plt.figure(figsize=(6, 6))
    plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', startangle=90, 
            colors=['skyblue', 'lightcoral'], wedgeprops={'edgecolor': 'black'})
    plt.title('Розподіл співробітників за статтю')
    plt.axis('equal')
    plt.show() 

    # --- 3. Рахує кількість співробітників кожної вікової категорії ---
    age_counts = df['Категорія'].value_counts().reindex(AGE_CATEGORY_ORDER, fill_value=0)
    print("\n--- 2. Кількість співробітників за віковою категорією ---")
    print(age_counts)
    
    # Діаграма 2: Розподіл за віковими категоріями
    plt.figure(figsize=(9, 5))
    age_counts.plot(kind='bar', color='darkseagreen')
    plt.title('Кількість співробітників за віковою категорією')
    plt.ylabel('Кількість')
    plt.xlabel('Вікова категорія')
    plt.xticks(rotation=0)
    plt.grid(axis='y', linestyle='--')
    plt.show() 

    # --- 4. Рахує кількість співробітників жіночої та чоловічої статі кожної вікової категорії ---
    gender_age_counts = df.groupby(['Категорія', 'Стать']).size().unstack(fill_value=0).reindex(AGE_CATEGORY_ORDER, fill_value=0)
    print("\n--- 3. Кількість співробітників за статтю та віковою категорією ---")
    print(gender_age_counts)
    
    # Діаграма 3: Групована стовпчаста діаграма
    plt.figure(figsize=(10, 6))
    gender_age_counts.plot(kind='bar', ax=plt.gca())
    plt.title('Розподіл співробітників за статтю та віковою категорією')
    plt.ylabel('Кількість')
    plt.xlabel('Вікова категорія')
    plt.xticks(rotation=0)
    plt.grid(axis='y', linestyle='--')
    plt.legend(title='Стать')
    plt.tight_layout()
    plt.show() 

    print("\n✅ Аналіз та побудова діаграм завершено.")

if __name__ == "__main__":
    run_program_3()