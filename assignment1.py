import threading
import time

def file1():
    print('Downloading file1')
    time.sleep(1)
    print('Preping file1')
    time.sleep(2)

    print('file1 is ready ')

def file2():
    print('Downloading file2')
    time.sleep(1)
    print('Preping file2')
    time.sleep(2)

    print('file2 is ready ')

t1 = threading.Thread(target=file1)
t2 = threading.Thread(target=file2)
t1.start()
t2.start()
t1.join()
t2.join()

print('Both files ready')
