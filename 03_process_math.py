from multiprocessing import Pool
import time

def solve_math(n):
    return sum(i**2 for i in range(n))

if __name__ == "__main__":
    numbers = [6000000, 7000000, 8000000]
    start = time.perf_counter()
    
    print("กำลังคำนวณเลขชุดใหญ่ด้วย Process Pool...")
    with Pool() as pool:
        results = pool.map(solve_math, numbers)
        
    print(f"ผลลัพธ์: {results}")
    print(f"รวมเวลาคำนวณ: {time.perf_counter() - start:.2f} วินาที")