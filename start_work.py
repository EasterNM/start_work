import subprocess
import platform

print("--- 🚀 App Launcher ---")

# รายการโปรแกรมที่จะเปิด
# (เราต้องรู้คำสั่งที่ถูกต้องในแต่ละ OS)
apps_to_launch = {
    "Windows": [
        "code",    # คำสั่งสำหรับ VS Code
        "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"   # คำสั่งสำหรับ Chrome
    ],
    "Linux": [
        "code",    # คำสั่งสำหรับ VS Code
        "google-chrome" # คำสั่งสำหรับ Chrome บน FedoraLinux
    ],
    "Darwin": [ # (สำหรับ macOS)
        "code",
        "google-chrome"
    ]
}

# 1. ตรวจสอบ OS ปัจจุบัน
current_os = platform.system()
if current_os not in apps_to_launch:
    print(f"!! ERROR ไม่รองรับ OS {current_os}")
    exit()

commands = apps_to_launch[current_os]
print(f"ตรวจพบ OS {current_os}, กำลังรัน {len(commands)} โปรแกรม...")

# 2. วนลูปเปิดโปรแกรม
for app_command in commands:
    print(f"[+] Starting '{app_command}'...")
    try:
        # Popen จะรันโปรแกรม ทันที โดยไม่รอ
        # (นี่คือสิ่งเดียวกับ 'start' หรือ '&')
        
        # สำหรับ Windows
        if current_os == "Windows":
            subprocess.Popen(app_command, shell=True)
        # สำหรับ LinuxMac
        else:
            # (เราต้องส่งเป็น List ถ้าไม่ใช้ shell=True บน Linux)
            subprocess.Popen(app_command.split()) 
            
    except FileNotFoundError:
        print(f"  !! ERROR ไม่พบคำสั่ง '{app_command}'. (ติดตั้งหรือยัง)")
    except Exception as e:
        print(f"  !! ERROR {e}")

print("-" * 30)
print("✅ สั่งเปิดโปรแกรมทั้งหมดแล้ว")