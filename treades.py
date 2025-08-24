import threading

def work(i):
    print(f"Thread {i} is working.")
threads=[]
for i in range(5):
    t=threading.Thread(target=work,args=(i,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()