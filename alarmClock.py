import winsound
import time
from datetime import datetime

option = input("Enter 'view' to view time or 'set' to set alarm: ").strip().lower()

if option == "view":
    alarm = input("Enter alarm time in format YYYY-MM-DD HH:MM:SS (or leave empty to just view time): ").strip()
    while True:
        time.sleep(1)
        current_time = datetime.now()
        formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")
        print(formatted_time)
        
        if alarm and formatted_time == alarm:
            print("🔔 Alarm ringing!")
            winsound.Beep(1000, 1000) 

elif option == "set":
    alarm = input("Enter alarm time in format YYYY-MM-DD HH:MM:SS: ").strip()
    print(f"Alarm is set for {alarm}")
    while True:
        time.sleep(1)
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if current_time == alarm:
            print("🔔 Alarm ringing!")
            winsound.Beep(1000, 1000)
            break

else:
    print("Invalid option. Please type 'view' or 'set'.")
