import platform
import psutil


def get_hardware_sensors():
    """
    Coleta segura sem dependência de softwares externos (como Libre/OpenHardwareMonitor).
    No Windows, o SO não expõe temperaturas nativamente sem agente/driver externo,
    então retorna None para temperaturas e uso de GPU quando não há leitura nativa disponível.
    """
    data = {
        "cpu_temp": None,
        "gpu_name": None,
        "gpu_usage": None,
        "gpu_temp": None,
    }

    if platform.system() != "Windows":
        try:
            temps = psutil.sensors_temperatures()
            for key in ("coretemp", "k10temp", "zenpower"):
                if key in temps and temps[key]:
                    data["cpu_temp"] = round(float(temps[key][0].current), 1)
                    break
        except Exception:
            pass
        return data

    # Windows: tenta apenas identificar o nome da GPU via WMI nativo (sem depender de apps externos)
    try:
        import wmi

        w = wmi.WMI()
        controllers = w.Win32_VideoController()
        if controllers:
            names = [c.Name.strip() for c in controllers if c.Name]
            if names:
                data["gpu_name"] = " / ".join(names)
    except Exception:
        pass

    return data