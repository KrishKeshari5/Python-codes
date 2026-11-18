import threading,time
count=0
lock = threading.Lock()
def increment():
    global count
    for i in range (10):
        with lock:
            temp = count
            time.sleep(0.05)
            count = temp + 1
        print(count)

    print('-----------------------------')
def decrement():
    global count
    for i in range(10):
        with lock:
            temp = count
            time.sleep(0.05)
            count = temp - 1
        print(count)

t1=threading.Thread(target=increment)
t2=threading.Thread(target=decrement)
t1.start()
t2.start()