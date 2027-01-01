from os import getcwdb, path
import subprocess

dir_path = path.dirname(path.realpath(__file__))

try:
    with open("keep-server-awake.service.template", 'r') as f:
        service = f.read(-1)
    service = service.replace(
        "<folder_path>", f'{getcwdb().decode("utf-8")}').replace("<file_name>", path.join(dir_path, "start.sh"))
    with open("/etc/systemd/system/keep-server-awake.service", "w") as f:
        f.write(service)
    subprocess.call(["sudo", "systemctl", "daemon-reload"])
    subprocess.call(["sudo", "systemctl", "enable",
                    "keep-server-awake.service"])
    subprocess.call(["sudo", "systemctl", "start",
                    "keep-server-awake.service"])
except Exception as ex:
    print("Service creation failed, please try starting this with sudo!")
