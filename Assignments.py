import threading
import time

def m():
    time.sleep(2)
    print("Metrics saved")

def c():
    time.sleep(3)
    print("Chart exported")


m()
c()


t1 = threading.Thread(target=m)
t2 = threading.Thread(target=c)

t1.start()
t2.start()

t1.join()
t2.join()

print("All results ready")