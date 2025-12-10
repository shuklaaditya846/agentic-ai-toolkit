import os
import subprocess
import platform

def start_application(app_name: str):
    if platform.system() == "Windows":
        subprocess.Popen([app_name + ".exe"], shell=True)
    elif platform.system() == "Darwin":  # macOS
        subprocess.Popen(["open", "-a", app_name])
    elif platform.system() == "Linux":
        subprocess.Popen([app_name])
    else:
        raise OSError("Unsupported operating system")

def check_application_running(app_name: str) -> bool:
    if platform.system() == "Windows":
        command = f'tasklist /FI "IMAGENAME eq {app_name}.exe"'
    elif platform.system() == "Darwin":
        command = f'pgrep -x "{app_name}"'
    elif platform.system() == "Linux":
        command = f'pgrep -x "{app_name}"'
    else:
        raise OSError("Unsupported operating system")

    return subprocess.call(command, shell=True) == 0

def stop_application(app_name: str):
    if platform.system() == "Windows":
        subprocess.call(['taskkill', '/F', '/IM', f'{app_name}.exe'])
    elif platform.system() == "Darwin":
        subprocess.call(['pkill', '-x', app_name])
    elif platform.system() == "Linux":
        subprocess.call(['pkill', '-x', app_name])
    else:
        raise OSError("Unsupported operating system")