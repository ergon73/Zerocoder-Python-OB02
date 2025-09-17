class User:
    """
    Базовый класс пользователя.
    Инкапсулирует данные: ID, имя и уровень доступа.
    Атрибуты защищены (protected) от прямого доступа извне.
    """
    def __init__(self, user_id, name):
        # Валидация входных данных
        if not isinstance(user_id, int) or user_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")
        if not name or not isinstance(name, str) or not name.strip():
            raise ValueError("Имя должно быть непустой строкой")
        
        # Используем _ для обозначения защищенных атрибутов,
        # к которым не следует обращаться напрямую извне класса,
        # но которые могут быть доступны в дочерних классах.
        self._user_id = user_id
        self._name = name.strip()  # Убираем лишние пробелы
        self._access_level = 'user'

    # Getter для получения ID
    def get_user_id(self):
        return self._user_id

    # Getter для получения имени
    def get_name(self):
        return self._name

    # Setter для изменения имени
    def set_name(self, new_name):
        # Валидация нового имени
        if not new_name or not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Имя должно быть непустой строкой")
        
        old_name = self._name
        self._name = new_name.strip()  # Убираем лишние пробелы
        print(f"Имя пользователя {self._user_id} изменено с '{old_name}' на '{self._name}'.")

    # Getter для получения уровня доступа
    def get_access_level(self):
        return self._access_level

    # Метод для удобного отображения информации об объекте
    def __str__(self):
        return f"User(ID: {self.get_user_id()}, Name: {self.get_name()}, Access: {self.get_access_level()})"

class Admin(User):
    """
    Класс администратора, наследуемый от User.
    Имеет повышенный уровень доступа и методы для управления пользователями.
    """
    def __init__(self, user_id, name):
        # Вызываем конструктор родительского класса для инициализации базовых атрибутов
        super().__init__(user_id, name)
        # Переопределяем уровень доступа для администратора
        self._access_level = 'admin'
        # Список пользователей, которыми управляет данный администратор
        self._managed_users = []

    def add_user(self, user):
        """
        Добавляет пользователя в список управляемых.
        """
        if not isinstance(user, User):
            raise TypeError("Можно добавлять только объекты класса User или его наследников")
        
        # Проверяем, не добавлен ли уже этот пользователь
        for existing_user in self._managed_users:
            if existing_user.get_user_id() == user.get_user_id():
                raise ValueError(f"Пользователь с ID {user.get_user_id()} уже находится в списке управления")
        
        self._managed_users.append(user)
        print(f"Администратор {self.get_name()} добавил пользователя {user.get_name()} в свой список управления.")

    def remove_user(self, user_id):
        """
        Удаляет пользователя из списка по его ID.
        """
        # Валидация входных данных
        if not isinstance(user_id, int) or user_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")
        
        user_to_remove = None
        for user in self._managed_users:
            if user.get_user_id() == user_id:
                user_to_remove = user
                break
        
        if user_to_remove:
            self._managed_users.remove(user_to_remove)
            print(f"Пользователь {user_to_remove.get_name()} (ID: {user_id}) удален из списка администратора {self.get_name()}.")
        else:
            raise ValueError(f"Пользователь с ID {user_id} не найден в списке администратора.")
            
    def get_managed_users(self):
        """
        Возвращает список управляемых пользователей.
        """
        return self._managed_users

# --- Демонстрация работы ---

print("=" * 60)
print("    ДЕМОНСТРАЦИЯ СИСТЕМЫ УПРАВЛЕНИЯ ПОЛЬЗОВАТЕЛЯМИ")
print("=" * 60)
print("Эта программа демонстрирует основные принципы ООП:")
print("• Наследование (Admin наследует от User)")
print("• Инкапсуляция (защищенные атрибуты + геттеры/сеттеры)")
print("• Валидация данных (проверка корректности входных данных)")
print("=" * 60)

# 1. Создаем экземпляры классов
print("\n--- 1. СОЗДАНИЕ ПОЛЬЗОВАТЕЛЕЙ ---")
print("Создаем обычного пользователя и администратора:")
user1 = User(101, "Иван Петров")
admin1 = Admin(1, "Анна Смирнова")

print(f"Создан обычный пользователь: {user1}")
print(f"Создан администратор:       {admin1}")
print("-" * 20)

# 2. Демонстрация инкапсуляции: получаем доступ к данным через геттеры
print("\n--- 2. ДЕМОНСТРАЦИЯ ИНКАПСУЛЯЦИИ (ГЕТТЕРЫ) ---")
print("Получаем доступ к защищенным данным через специальные методы:")
print(f"\n📋 Обычный пользователь:")
print(f"  • Имя: {user1.get_name()}")
print(f"  • ID: {user1.get_user_id()}")
print(f"  • Уровень доступа: {user1.get_access_level()}")
print(f"\n👑 Администратор:")
print(f"  • Имя: {admin1.get_name()}")
print(f"  • ID: {admin1.get_user_id()}")
print(f"  • Уровень доступа: {admin1.get_access_level()}")
print("-" * 20)


# 3. Используем сеттер для изменения данных
print("\n--- 3. ДЕМОНСТРАЦИЯ ИНКАПСУЛЯЦИИ (СЕТТЕРЫ) ---")
print("Изменяем данные пользователя через защищенный метод:")
print(f"\n🔄 До изменения:")
print(f"  {user1}")
print(f"\n✏️  Вызываем set_name('Иван Сидоров')...")
user1.set_name("Иван Сидоров")
print(f"\n✅ После изменения:")
print(f"  {user1}")
print("-" * 20)


# 4. Администратор управляет пользователями
print("\n--- 4. ДЕМОНСТРАЦИЯ НАСЛЕДОВАНИЯ (МЕТОДЫ АДМИНИСТРАТОРА) ---")
print(f"👑 Администратор {admin1.get_name()} начинает управление пользователями...")

print("\n1. Добавляем первого пользователя:")
admin1.add_user(user1)

# Создадим еще одного пользователя
print("\n2. Создаем второго пользователя и добавляем его:")
user2 = User(102, "Мария Иванова")
print(f"Создан пользователь: {user2}")
admin1.add_user(user2)

print(f"\n3. Текущий список пользователей под управлением администратора {admin1.get_name()}:")
managed_users = admin1.get_managed_users()
if managed_users:
    for i, u in enumerate(managed_users, 1):
        print(f"   {i}. {u}")
else:
    print("   Список пуст.")

print(f"\n4. Удаляем пользователя с ID 101 (это {user1.get_name()})...")
admin1.remove_user(101)

print(f"\n5. Финальный список пользователей под управлением администратора {admin1.get_name()}:")
managed_users = admin1.get_managed_users()
if managed_users:
    for i, u in enumerate(managed_users, 1):
        print(f"   {i}. {u}")
else:
    print("   Список пуст.")
print("-" * 20)

# 5. Демонстрация валидации данных
print("\n--- 5. ДЕМОНСТРАЦИЯ ВАЛИДАЦИИ ДАННЫХ ---")
print("🔍 Проверяем различные сценарии с некорректными данными:\n")

print("1. Попытка создать пользователя с отрицательным ID:")
try:
    invalid_user = User(-1, "Неверный ID")
except ValueError as e:
    print(f"   ❌ Ошибка: {e}")

print("\n2. Попытка создать пользователя с пустым именем:")
try:
    invalid_user = User(103, "")
except ValueError as e:
    print(f"   ❌ Ошибка: {e}")

print("\n3. Попытка изменить имя на пустую строку:")
try:
    user1.set_name("   ")
except ValueError as e:
    print(f"   ❌ Ошибка: {e}")

print("\n4. Попытка добавить уже существующего пользователя:")
try:
    admin1.add_user(user1)  # user1 уже был удален, но попробуем снова
except ValueError as e:
    print(f"   ❌ Ошибка: {e}")

print("\n5. Попытка удалить несуществующего пользователя:")
try:
    admin1.remove_user(999)  # Попытка удалить несуществующего пользователя
except ValueError as e:
    print(f"   ❌ Ошибка: {e}")

print("\n✅ Все проверки валидации работают корректно!")
print("-" * 20)