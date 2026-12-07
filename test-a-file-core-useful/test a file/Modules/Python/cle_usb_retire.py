import wmi
import time
import ctypes
global a
def show_message():
    global a
    title = "Périphérique USB déconnecté"
    message = "Un périphérique USB a été déconnecté."
    a=ctypes.windll.user32.MessageBoxW(None, message, title, 0)

c = wmi.WMI()
watcher = c.watch_for(notification_type="Deletion", wmi_class="Win32_DeviceChangeEvent")
show_message()
usb = watcher()
print("disconnected")
ctypes.windll.user32.EndDialog(a)