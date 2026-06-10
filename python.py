class Notification:
    def __init__(self, user, message):
        self.user = user
        self.message = message

    def send(self):
        pass


class EmailNotification(Notification):
    def send(self):
        print(self.message)


class SMSNotification(Notification):
    def send(self):
        print(self.message)


class TelegramNotification(Notification):
    def send(self):
        print(self.message)


def notify_all(notifications):
    for notification in notifications:
        notification.send()


class Transport:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def move(self):
        pass


class Car(Transport):
    def move(self):
        print(f"Машина {self.name} едет со скоростью {self.speed} км/ч")


class Plane(Transport):
    def move(self):
        print(f"Самолет {self.name} летит со скоростью {self.speed} км/ч")


class Boat(Transport):
    def move(self):
        print(f"Лодка {self.name} плывет со скоростью {self.speed} км/ч")


def start_trip(transports):
    for transport in transports:
        transport.move()

# Создаем список уведомлений
notifications_list = [
    EmailNotification("Ali", "Hello Email"),
    SMSNotification("Ali", "Hello SMS"),
    TelegramNotification("Ali", "Hello Telegram")
]

print("--- РЕЗУЛЬТАТ СИСТЕМЫ УВЕДОМЛЕНИЙ ---")
notify_all(notifications_list)

print("\n-------------------------------------\n")

# Создаем список транспорта
transports_list = [
    Car("BMW", 120),
    Plane("Boeing", 900),
    Boat("Yacht", 60)
]

print("--- РЕЗУЛЬТАТ СИСТЕМЫ ТРАНСПОРТА ---")
start_trip(transports_list)