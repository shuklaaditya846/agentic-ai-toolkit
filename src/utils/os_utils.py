import platform

def get_os():
    return platform.system()

def is_windows():
    return get_os() == "Windows"

def is_linux():
    return get_os() == "Linux"

def is_mac():
    return get_os() == "Darwin"  # macOS is identified as Darwin

def get_os_specific_command(command):
    if is_windows():
        return f"cmd /c {command}"
    elif is_linux() or is_mac():
        return command
    else:
        raise NotImplementedError("Unsupported operating system")