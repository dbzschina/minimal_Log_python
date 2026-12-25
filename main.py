#  Log main

#  time 初始化
import time
t = time.localtime()
time_str = time.strftime("%Y-%m-%d %H:%M:%S", t)

COLOR_DEBUG   = "\033[38;2;120;120;255m"
COLOR_INFO    = "\033[38;2;0;255;128m"
COLOR_WARNING = "\033[38;2;255;200;0m"
COLOR_ERROR   = "\033[38;2;255;50;50m"
COLOR_CRIT    = "\033[38;2;255;0;120m"
RESET = "\033[0m"

def mainLog():
    print("-------------------")
    print(COLOR_WARNING, t, RESET)
    print(COLOR_WARNING, time_str, RESET)
    print("-------------------")

#  Log.debug
def debug(text):
    print(f"{COLOR_DEBUG}[{time_str}] {text}{RESET}")
#  Log.info
def info(text):
    print(f"{COLOR_INFO}[{time_str}] {text}{RESET}")
#  Log.warning
def warning(text):
    print(f"{COLOR_WARNING}[{time_str}] {text}{RESET}")

if __name__ == "__main__":
    mainLog()
    debug("A")
    info("B")
    warning("C")
