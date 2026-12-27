import subprocess
import time
from gpiozero import Button

pare_btn = Button(17, pull_up=True, bounce_time=0.08)
siga_btn = Button(27, pull_up=True, bounce_time=0.08)

def trigger(state):
    print(f"[ScaleGate] -> {state}", flush=True)
    subprocess.run(["/home/pizero/scalegate/show.sh", state], check=False)

pare_btn.when_pressed = lambda: trigger("pare")
siga_btn.when_pressed = lambda: trigger("siga")

print("Escuchando GPIO17 (PARE) y GPIO27 (SIGA) hacia GND... Ctrl+C para salir.", flush=True)
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nDetenido.", flush=True)
