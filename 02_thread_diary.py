import threading
import time

def write_diary(page):
    print(f"กำลังเขียนหน้า {page}...")
    time.sleep(2) # จำลองการเขียนลงแผ่นดิสก์
    print(f"หน้า {page} เขียนเสร็จแล้ว")

threads = []
start = time.perf_counter()

for i in range(1, 4):
    t = threading.Thread(target=write_diary, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"รวมเวลาเขียนไดอารี่: {time.perf_counter() - start:.2f} วินาที")