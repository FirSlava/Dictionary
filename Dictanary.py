
logs = """
127.0.0.1 -- [10/Oct/2024:13:55:36] "GET /api/users HTTP/1.1" 200 512 -
192.168.1.10 -- [10/Oct/2024:13:56:01] "GET /missing HTTP/1.1" 404 128 -
127.0.0.1 -- [10/Oct/2024:13:55:36] "GET /api/users HTTP/1.1" 200 512 -
192.168.1.10 -- [10/Oct/2024:13:56:01] "GET /missing HTTP/1.1" 404 128 -
192.168.1.15 -- [10/Oct/2024:13:57:12] "POST /api/login HTTP/1.1" 200 256 -
10.0.0.5 -- [10/Oct/2024:13:58:43] "GET /index.html HTTP/1.1" 200 2048 -
192.168.1.10 -- [10/Oct/2024:13:59:05] "DELETE /api/users/5 HTTP/1.1" 403 96 -
172.16.0.3 -- [10/Oct/2024:14:00:11] "GET /images/logo.png HTTP/1.1" 200 4096 -
192.168.1.15 -- [10/Oct/2024:14:01:22] "POST /api/register HTTP/1.1" 201 384 -
10.0.0.5 -- [10/Oct/2024:14:02:34] "PUT /api/users/2 HTTP/1.1" 200 512 -
127.0.0.1 -- [10/Oct/2024:14:03:45] "GET /admin HTTP/1.1" 401 64 -
192.168.1.20 -- [10/Oct/2024:14:04:56] "GET /products HTTP/1.1" 200 1024 -
172.16.0.3 -- [10/Oct/2024:14:05:07] "POST /api/orders HTTP/1.1" 500 128 -
192.168.1.10 -- [10/Oct/2024:14:06:18] "GET /api/users HTTP/1.1" 200 768 -
10.0.0.5 -- [10/Oct/2024:14:07:29] "PATCH /api/users/2 HTTP/1.1" 200 192 -
192.168.1.15 -- [10/Oct/2024:14:08:30] "GET /dashboard HTTP/1.1" 200 1536 -
127.0.0.1 -- [10/Oct/2024:14:09:41] "POST /api/login HTTP/1.1" 401 80 -
192.168.1.20 -- [10/Oct/2024:14:10:52] "GET /products/15 HTTP/1.1" 200 2048 -
172.16.0.3 -- [10/Oct/2024:14:11:03] "DELETE /api/orders/7 HTTP/1.1" 404 96 -
192.168.1.10 -- [10/Oct/2024:14:12:14] "GET /about HTTP/1.1" 200 512 -
10.0.0.5 -- [10/Oct/2024:14:13:25] "POST /api/comments HTTP/1.1" 201 256 -
192.168.1.15 -- [10/Oct/2024:14:14:36] "GET /api/users HTTP/1.1" 200 1024 -
127.0.0.1 -- [10/Oct/2024:14:15:47] "PUT /api/settings HTTP/1.1" 403 128 -
192.168.1.20 -- [10/Oct/2024:14:16:58] "GET /contact HTTP/1.1" 200 768 -
172.16.0.3 -- [10/Oct/2024:14:17:09] "POST /api/login HTTP/1.1" 200 320 -
192.168.1.10 -- [10/Oct/2024:14:18:20] "GET /missing HTTP/1.1" 404 128 -
10.0.0.5 -- [10/Oct/2024:14:19:31] "DELETE /api/comments/3 HTTP/1.1" 200 64 -
192.168.1.15 -- [10/Oct/2024:14:20:42] "GET /api/orders HTTP/1.1" 200 1536 -
127.0.0.1 -- [10/Oct/2024:14:21:53] "POST /api/orders HTTP/1.1" 500 128 -
192.168.1.20 -- [10/Oct/2024:14:22:04] "PATCH /api/users/8 HTTP/1.1" 200 256 -
172.16.0.3 -- [10/Oct/2024:14:23:15] "GET /robots.txt HTTP/1.1" 200 32 -
192.168.1.10 -- [10/Oct/2024:14:24:26] "POST /api/login HTTP/1.1" 200 256 -

""" # Тут мы создаём логи

ip_stats = {}
method_stats = {}
status_stats = {}

total_requests = 0 #А тут мы создаём словари для хранения ip, запросов и ответов

for line in logs.strip().split("\n"):

    parts = line.split()

    ip = parts[0]
    method = parts[3]
    status = parts[6]

    total_requests += 1

    ip_stats[ip] = ip_stats.get(ip, 0) + 1
    method_stats[method] = method_stats.get(method, 0) + 1
    status_stats[status] = status_stats.get(status, 0) + 1 #Мы читаем строки логов. Подсчитываем количество запросов.

print("Всего запросов:", total_requests)

print("\nЗапросы по IP:")
for ip, count in ip_stats.items():
    print(ip, "-", count)

print("\nЗапросы по методам:")
for method, count in method_stats.items():
    print(method, "-", count)

print("\nОтветы по статусам:")
for status, count in status_stats.items():
    print(status, "-", count) #Здесь мы сообщаем сколько было ip адресов, запросов с них и ответов на запросы.


with open("logs.txt", "r") as file:
    logs = file.readlines() #А здесь, мы моделируем ситуацию с чтением файла в который сохраняются логи

ip_stats = {}
status_stats = {}
path_stats = {}

total_requests = 0
total_bytes = 0 #Мы вновь создаём словари, счётчик запросов и также счётчик байтов

# Сбор статистики

for line in logs:

    parts = line.split()

    ip = parts[0]
    path = parts[4]
    status = parts[6]
    size = int(parts[7])

    total_requests += 1
    total_bytes += size

    ip_stats[ip] = ip_stats.get(ip, 0) + 1
    status_stats[status] = status_stats.get(status, 0) + 1
    path_stats[path] = path_stats.get(path, 0) + 1 #Здесь мы определяем где находятся ip, запрос отправленный серверу и ответ сервера, а также их размер в байтах. Мы считаем все запросы, общий размер логов и собираем статистику адресов и запросов.

top_ips = sorted(
    ip_stats.items(),
    key=lambda item: item[1],
    reverse=True
) #Мы сортируем ip адреса. С тех, что встречаются чаще до более редких

print("ТОП-5 IP:")

for ip, count in top_ips[:5]:

    percent = count / total_requests * 100

    print(f"{ip}: {count} ({percent:.2f}%)") #Тут уже мы собираем статистику ip в процентах

print("\nСТАТУС-КОДЫ:")

for status, count in status_stats.items():

    percent = count / total_requests * 100

    print(f"{status}: {count} ({percent:.2f}%)") #Здесь мы считаем ответы, что получают адреса.

top_paths = sorted(
    path_stats.items(),
    key=lambda item: item[1],
    reverse=True
) #Здесь мы сортируем все адреса к которым обращаются пользователи

print("\nТОП-3 ПУТЕЙ:")

for path, count in top_paths[:3]:

    print(f"{path}: {count} обращений") #Тут мы выводим Топ 3 самых частых адресов к которым обращаются пользователи

print("\nОБЩИЙ РАЗМЕР ОТВЕТОВ:")
print(total_bytes, "байт") #Ну а тут мы выводим размер ответов
input()

