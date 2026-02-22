import asyncio
import time

async def receive_msg(user, delay):
    print(f"กำลังรอข้อความจาก {user}...")
    await asyncio.sleep(delay) # จำลองการรอ Internet
    print(f"{user}: สวัสดี! (ส่งมาหลังจาก {delay} วินาที)")

async def main():
    start = time.perf_counter()
    # รันการรอข้อความพร้อมกันหลายคน
    await asyncio.gather(
        receive_msg("Somsak", 3),
        receive_msg("Lisa", 1),
        receive_msg("John", 2)
    )
    print(f"รวมเวลาแชท: {time.perf_counter() - start:.2f} วินาที")

if __name__ == "__main__":
    asyncio.run(main())