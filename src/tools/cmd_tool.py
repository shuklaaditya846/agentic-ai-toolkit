import os
import subprocess
import platform

class CommandLineTool:
    @staticmethod
    def run_command(command):
        os_type = platform.system()
        
        if os_type == "Windows":
            # Windows specific command execution
            process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        elif os_type in ["Linux", "Darwin"]:  # Darwin is for macOS
            # Unix-like command execution
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        else:
            raise EnvironmentError("Unsupported operating system")

        stdout, stderr = process.communicate()
        return stdout.decode('utf-8'), stderr.decode('utf-8')