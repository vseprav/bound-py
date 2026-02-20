import threading
import queue
import time

class ProducerConsumer:
    def __init__(self, num_consumers: int = 5, num_elements: int = 10):
        self.q = queue.Queue()
        self.producer_thread = threading.Thread(target=self._producer)
        self.consumer_threads = (threading.Thread(target=self._consumer) for _ in range(num_consumers))
        self.num_elements = num_elements

    def _producer(self):
        for i in range(self.num_elements):
            self.q.put(i)  # Додає елемент у чергу
            print(f'Додано {i}')
            time.sleep(0.1)  # Імітація роботи

    def _consumer(self):
        while not self.q.empty():
            item = self.q.get()  # Отримує елемент
            print(f'Отримано {item}')
            self.q.task_done()  # Позначає елемент як оброблений
            time.sleep(0.2)  # Імітація обробки

    def run(self):
        self.producer_thread.start()
        time.sleep(0.5)  # Даємо продюсеру час додати дані

        for t in self.consumer_threads:
            t.start()

        self.producer_thread.join()  # Чекаємо завершення продюсера
        self.q.join()  # Чекаємо, поки всі елементи будуть оброблені

if __name__ == '__main__':
    pc = ProducerConsumer()
    pc.run()