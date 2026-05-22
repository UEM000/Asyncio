"""
Тот же код, что и прошлый, но вычисления происходят в 
2-х разных потоках. Из-за GIL питону запрещено иссполнять более
одной команды байт-кода  в каждый момент времени. Плюс накладные
расходы на создание у управление потокаи в этом примере еще более замедляют код.

"""

import time
import threading

def print_fib(number: int) -> None:
    def fib(n: int) -> int:
        if n == 0:
            return 1
        if n == 1:
            return 1
        
        return fib(n - 1) + fib(n - 2)
    print(f"fib({number}) равно {fib(number)}")


def fibs_with_threads():
    fortieth_thread = threading.Thread(target=print_fib, args=(40,))
    forty_first_thread = threading.Thread(target=print_fib, args=(41,))

    fortieth_thread.start()
    forty_first_thread.start()

    fortieth_thread.join()
    forty_first_thread.join()

start = time.time()

fibs_with_threads()

end = time.time()

print(f"Многопоточное вычисление заняло {end - start :.4f} с.")