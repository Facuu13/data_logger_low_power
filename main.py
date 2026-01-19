import time
import urandom

ts = int(time.time())
value = (urandom.getrandbits(10) / 1023) * 100
value = round(value, 2)

print("Timestamp: {}, Value: {}".format(ts, value))

# ver si existe el archivo y sino crearlo con header
try:
    f = open("log.csv", "r")
    f.close()
except OSError:
    f = open("log.csv", "w")
    f.write("ts,value\n")
    f.close()

# agregar el valor al archivo
f = open("log.csv", "a")
f.write("{},{}\n".format(ts, value))
f.close()

print("Value logged to log.csv")

# Para leer el archivo completo
#f = open("log.csv", "r")
#print(f.read())
#f.close()
