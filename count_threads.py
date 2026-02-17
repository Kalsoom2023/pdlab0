import random
import time
import threading

N=100_000_000
TARGET=42
NUM_THREADS=4

arr=[random.randint(0,99) for _ in range(N)]
global_count=0
lock=threading.Lock()

def count_chunk(start,end):
    local=0
    for i in range(start,end):
        if arr[i]==TARGET:
            local+=1
    global global_count
    with lock:
        global_count+=local

threads=[]
chunk=N//NUM_THREADS

start=time.time()

for t in range(NUM_THREADS):
    s=t*chunk
    e=N if t==NUM_THREADS-1 else (t+1)*chunk
    th=threading.Thread(target=count_chunk,args=(s,e))
    threads.append(th)
    th.start()

for th in threads:
    th.join()

end=time.time()

print("Count =",global_count)
print("Time =",round(end-start,2))
