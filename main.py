ip_counts = {} #словари для нужных кусков
status_counts = {}
path_counts = {}
total_bytes = 0
total_requests = 0
with open('log.txt','r') as f:
    for line in f:
        line=line.strip()
        parts=line.split() #делим на части
        ip = parts[0] #для айпи (127.0.0.1 например)
        size = int(parts[7]) #для размера (512 напрмер)
        path = parts[4] #для пути (/api/user например)
        status = parts[6] #для статус (200 например)
        total_requests += 1 #всего обращений




        count = ip_counts.get(ip, 0) #закидываем в нужные словари нужные части
        scount = status_counts.get(status,0)
        pcount  = path_counts.get(path,0)
        ip_counts[ip] = count + 1 #считает кол-во сколько раз встр ip (2 след такая же логика)
        status_counts[status] = scount + 1
        path_counts[path] = pcount + 1
        top_ips =sorted(ip_counts.items(),key=lambda item: item[1],reverse=True) #items достает все пары key lambda сортировать по 2му элементу reverse True разворот сортировки от большего к меньшему
        total_status = sorted(status_counts.items(),key=lambda item: item[1],reverse=True)
        total_path = sorted(path_counts.items(),key=lambda item: item[1],reverse=True)
        total_bytes += size
print('Топ 5 IP')
for ip, count in top_ips[:5]:
    precent = (count/total_requests)*100
    print(f'{ip} - {count} {precent}%')

print('Статус коды')
for status, count in total_status:
        status_precent = (count/total_requests)*100
        print(f'{status} - {count}-запроса {status_precent}%')
print('Самый популярный путь')
for path, count in total_path[:3]:
        print(f'{path}, {count} запросов')


print(f'Общий размер ответа {total_bytes} bytes')