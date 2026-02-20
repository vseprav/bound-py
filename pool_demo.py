import threading
import time
import random
from queue import Queue, Empty
from contextlib import contextmanager


# 1. Імітація об'єкта з'єднання з БД
class MockConnection:
    def __init__(self, conn_id):
        self.conn_id = conn_id

    def execute_query(self, query, thread_name):
        print(f"  [{thread_name}] Виконує: '{query}' через з'єднання #{self.conn_id}")
        # Імітуємо час виконання запиту (від 0.5 до 2 секунд)
        time.sleep(random.uniform(0.5, 2))
        print(f"  [{thread_name}] Завершив роботу зі з'єднанням #{self.conn_id}")


# 2. Менеджер пулу з'єднань
class DatabasePool:
    def __init__(self, size):
        self._pool = Queue(maxsize=size)
        print(f"--- Ініціалізація пулу на {size} з'єднань ---")
        for i in range(1, size + 1):
            self._pool.put(MockConnection(i))

    @contextmanager
    def get_conn(self, thread_name):
        conn = None
        try:
            # Якщо з'єднань немає, потік чекає тут
            conn = self._pool.get(timeout=10)
            yield conn
        finally:
            if conn:
                # Повертаємо з'єднання в чергу
                self._pool.put(conn)


# 3. Функція, яку виконуватиме кожен потік (імітація запиту у Flask)
def worker_task(pool, task_id):
    thread_name = f"Потік-{task_id}"
    print(f"[*] {thread_name}: Намагається отримати з'єднання...")

    try:
        with pool.get_conn(thread_name) as conn:
            print(f"[V] {thread_name}: Отримав з'єднання #{conn.conn_id}")
            conn.execute_query("SELECT * FROM users", thread_name)
    except Exception as e:
        print(f"[X] {thread_name}: Помилка! {e}")


# --- ГОЛОВНИЙ БЛОК ЗАПУСКУ ---
if __name__ == "__main__":
    # Створюємо пул лише на 2 з'єднання
    my_pool = DatabasePool(size=20)

    # Створюємо 5 потоків, які хочуть працювати одночасно
    threads = []
    for i in range(1, 30_000):
        t = threading.Thread(target=worker_task, args=(my_pool, i))
        threads.append(t)
        t.start()

    # Чекаємо завершення всіх потоків
    for t in threads:
        t.join()

    print("\n--- Усі завдання виконано ---")
