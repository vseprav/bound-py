import threading
import time

def run_io_task(name:str):
    print(f'{name} start I/O')
    time.sleep(2)
    print(f'{name} end I/O')


def run_cpu_task(name: str):
    print(f'{name} починає CPU операцію')
    total = sum(x**2 for x in range(1, 10**8))
    print(f'{name} завершує CPU операцію, результат: {total}')


threads=[threading.Thread(target=run_cpu_task,args=(f'thread-{i}',))for i in range(4)]

for t in threads:
    t.start()

for t in threads:
    t.join()
