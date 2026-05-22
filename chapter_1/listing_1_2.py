import os
import threading

print(f"Используется питон процесс с идентификатором:{os.getpid()}")

total_treads = threading.active_count()
tread_name = threading.current_thread().name

print(f"В данный момент питон исполняет {total_treads} поток(ов)")
print(f"Имя текущего потока {tread_name}")