import time
import urandom

SAMPLE_PERIOD_SEC = 5
count = 0

# asegurar header una vez
try:
    f = open("log.csv", "r")
    f.close()
except OSError:
    f = open("log.csv", "w")
    f.write("ts,value\n")
    f.close()

print("Logger started")

while True:
    ts = int(time.time())
    value = (urandom.getrandbits(10) / 1023) * 100
    value = round(value, 2)
    line = "{},{}\n".format(ts, value)
    f = open("log.csv", "a")
    f.write(line)
    f.close()
    count += 1
    print("sample #{} -> {}".format(count, line.strip()))
    time.sleep(SAMPLE_PERIOD_SEC)


# Para leer el archivo completo
f = open("log.csv", "r")
print(f.read())
f.close()
