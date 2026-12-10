import subprocess
import time

target_message ="APP_FERTIG"

apps=[{"name":"App1","package":"com.example.speed_flutter"},
{"name":"App2","package":"com.example.speedkotlin"},
]

def measure_app(app):
    print(f"--- {app['name']} startet ---")
    
    subprocess.run(f"adb shell am force-stop {app['package']}",shell=True)
    subprocess.run(f"adb logcat -c",shell=True)
    time.sleep(0.5)
    
    log_process = subprocess.Popen(["adb","logcat","-s","MY_TIMER:D","flutter:I"],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding="utf-8",errors="ignore")
    
    start_time=time.perf_counter()
    
    subprocess.run(f"adb shell monkey -p {app['package']} -c android.intent.category.LAUNCHER 1",shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    
    try:
        for line in log_process.stdout:
            if target_message in line:
                end_time=time.perf_counter()
                speed_time = end_time-start_time
                print(f"gebraucht: {speed_time:3f} sec")
                break
                
    finally:
        log_process.terminate()
        subprocess.run(f"adb shell am force-stop {app['package']}",shell=True)
    


for app in apps:
    measure_app(app)