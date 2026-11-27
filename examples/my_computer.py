"""Guide section 1.1, Lab 1: list the main hardware and software of the computer running this file.
Python 3 only, no packages. Works on Windows, macOS and Linux.

    python3 examples/my_computer.py        (Windows: py -3 examples\\my_computer.py)

Compare each line with the categories in section 1.1: which lines describe hardware,
which describe system software, and which describe application software?
"""
import ctypes
import os
import platform
import shutil
import subprocess


def gib(n):
    return f"{n / 1024 ** 3:.1f} GiB" if n else "not reported"


def cpu_name():
    system = platform.system()
    try:
        if system == "Linux":
            for line in open("/proc/cpuinfo", encoding="utf-8"):
                if line.lower().startswith(("model name", "hardware", "processor\t: arm")):
                    return line.split(":", 1)[1].strip()
        if system == "Darwin":
            return subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip()
        if system == "Windows":
            return os.environ.get("PROCESSOR_IDENTIFIER") or platform.processor()
    except OSError:
        pass
    return platform.processor() or platform.machine() or "not reported"


def ram_bytes():
    system = platform.system()
    try:
        if system == "Linux":
            for line in open("/proc/meminfo", encoding="utf-8"):
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) * 1024
        if system == "Darwin":
            return int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout)
        if system == "Windows":
            class Status(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong), ("ullTotalPhys", ctypes.c_ulonglong),
                            ("ullAvailPhys", ctypes.c_ulonglong), ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong), ("ullExtended", ctypes.c_ulonglong)]
            s = Status(); s.dwLength = ctypes.sizeof(Status)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s))
            return s.ullTotalPhys
    except (OSError, ValueError, AttributeError):
        pass
    return 0


def main():
    disk = shutil.disk_usage(os.path.abspath(os.sep))
    print("HARDWARE (physical parts)")
    print(f"  Processor (CPU):     {cpu_name()}")
    print(f"  Logical processors:  {os.cpu_count()}")
    print(f"  Main memory (RAM):   {gib(ram_bytes())}")
    print(f"  Storage (this drive): {gib(disk.total)} total, {gib(disk.free)} free")
    print("SYSTEM SOFTWARE (manages the hardware)")
    print(f"  Operating system:    {platform.system()} {platform.release()}")
    print("APPLICATION SOFTWARE (does a task for you)")
    print(f"  This program, run by Python {platform.python_version()}")


if __name__ == "__main__":
    main()
