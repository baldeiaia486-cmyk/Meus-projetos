import socket

alvo = "127.0.0.1"
print(f"Escaneando {alvo}...")

for porta in [21, 22, 80, 443, 8080]:
    s = socket.socket()
    s.settimeout(0.5)
    resultado = s.connect_ex((alvo, porta))
    if resultado == 0:
        print(f"Porta {porta}: ABERTA ✅")
    else:
        print(f"Porta {porta}: fechada")
    s.close()

print("Scan terminado!")
