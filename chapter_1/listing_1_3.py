import threading

def hello_from_tread():
    print(f"Привет от потока {threading.current_thread().name}")

hello_thread = threading.Thread(target=hello_from_tread)
hello_thread.start()

total_threads = threading.active_count()
thread_name = threading.current_thread().name

print(f"В данный момент питон исполняет {total_threads} поток(ов)")
print(f"Имя текущего потока {thread_name}")
hello_thread.join()

total_threads = threading.active_count()
print(f"После окончания `hello_thread` питон исполняет {total_threads} поток(ов)")