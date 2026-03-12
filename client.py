import socket
timeout = 60
host = 'localhost'
port = 7777
addr = (host, port)
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
#AF_INET – работа с IPv4, а socket. SOCK_STREAM обозначает тип сокета (TCP)
server.bind(addr)
# Привязывает сокет к адресу address
while True:
    print('Waiting for data ({0} seconds)...'.format(timeout))
    server.settimeout(timeout)
    try:
        d = server.recvfrom(1024)
# Получает данные из сокета с максимальным размером
    except socket.timeout:
        print('Time is out. {0} seconds have passed'.format(timeout))
        break
    received = d[0]
    addr = d[1]
    print('Received data: ', received)
# получаем сообщение
    print('From: ', addr)
# от IP и флаг клиента
    msg = input('Enter message to send: ')
    server.sendto(msg.encode('utf-8'), addr)
server.close()
