import time
import urandom
import machine

SLEEP_SEC = 10

# asegurar header una vez
try:
    f = open("log.csv", "r")
    f.close()
except OSError:
    f = open("log.csv", "w")
    f.write("ts,value\n")
    f.close()

# tomar 1 muestra
ts = int(time.time())
value = (urandom.getrandbits(10) / 1023) * 100
value = round(value, 2)

line = "{},{}\n".format(ts, value)

f = open("log.csv", "a")
f.write(line)
f.close()

print("logged:", line.strip())
print("sleeping {} sec...".format(SLEEP_SEC))

time.sleep(0.2)  # pequeño delay para que alcance a imprimir
machine.deepsleep(SLEEP_SEC * 1000)



# Para leer el archivo completo
f = open("log.csv", "r")
print(f.read())
f.close()
