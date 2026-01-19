
import pywhatkit
import pyautogui
import time


def send_items():
    phone_number_or_group_name = input("Enter phone number/group name: ")
    message = input("Enter message: ")
    wait_time = 12

    return phone_number_or_group_name, message, wait_time

def send_message():
    send_option = input("Enter send option (group/individual): ").strip().lower()
    schedule_or_instant = input("Enter time of delivery (instant/schedule): ").strip().lower()

    phone_number_or_group_name, message, wait_time = send_items()

    if send_option== "group" and schedule_or_instant== "instant":
        pywhatkit.sendwhatmsg_to_group_instantly(
            group_id=phone_number_or_group_name,
            message=message,
            wait_time=wait_time
        )
        

        time.sleep(3)
        pyautogui.press("enter")
        print("whatsapp message sent")

    elif send_option =="individual" and schedule_or_instant == "instant":
        pywhatkit.sendwhatmsg_instantly(
            phone_no=phone_number_or_group_name,
            message=message, 
            wait_time=wait_time
        )   

        time.sleep(3)
        pyautogui.press("enter")
        print("whatsapp message sent")

    elif send_option == "group" and schedule_or_instant == "schedule":
        time_hour = int(input("Enter time hour(24 hour format): "))
        time_min = int(input("Enter time minutes: "))
        pywhatkit.sendwhatmsg_to_group(
            group_id=phone_number_or_group_name, 
            message=message,
            time_hour= time_hour,
            time_min= time_min
        )
        print("whatsapp message scheduled")

    elif send_option =="individual" and schedule_or_instant=="schedule":
        time_hour = int(input("Enter time hour(24 hour format): "))
        time_min = int(input("Enter time minutes: "))
        pywhatkit.sendwhatmsg(
            phone_no=phone_number_or_group_name,
            message=message,
            time_hour=time_hour,
            time_min=time_min
        )
        print("whatsapp message scheduled")
    
    else:
        print("Enter correct options! ")

    # wait a few seconds then press enter
    time.sleep(3)

    pyautogui.press("enter")


def run_message_sender():
    while True:
        send_message()
        cont= input("Do you want to send another message? (y/n): ").strip().lower()
        if cont != "y":
            print("Exiting!")
            break

if __name__ == "__main__":
    run_message_sender()



