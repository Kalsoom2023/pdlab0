import random
import time
import multiprocessing as mp

N=100_000_000
TARGET=42
NUM_PROCESSES=4

arr=[random.randint(0,99) for _ in range(N)]

def count_chunk(start,end):
    local=0
    for i in range(start,end):
        if arr[i]==TARGET:
            local+=1
    return local

if __name__=="__main__":

    chunk=N//NUM_PROCESSES
    pool=mp.Pool(NUM_PROCESSES)

    results=[]
    start=time.time()

    for t in range(NUM_PROCESSES):
        s=t*chunk
        e=N if t==NUM_PROCESSES-1 else (t+1)*chunk
        results.append(pool.apply_async(count_chunk,(s,e)))

    pool.close()
    pool.join()

    total=sum(r.get() for r in results)

    end=time.time()

    print("Count =",total)
    print("Time =",round(end-start,2))
