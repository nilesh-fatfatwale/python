import psutil

def cpu_threshold():
    cpu_get_from_user=int(input("put the cpu theshold: "))
    current_cpu=psutil.cpu_percent(interval=1)
    print(current_cpu)
    cpu_count=psutil.cpu_count()
    print(cpu_count)
    if cpu_get_from_user > current_cpu:
        print("CPU alert send to email")
    else:
        print("Everything is safe")


cpu_threshold()