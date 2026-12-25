"""Read the OS process birth time before acting on a saved PID."""
import ctypes
from pathlib import Path
import struct
import sys


def birth(pid):
    """Kernel process identity; a recycled PID must never receive a signal."""
    if not pid:
        return None
    if sys.platform == "darwin":
        fmt = struct.Struct("=12I16s32s6I2Q")
        data = ctypes.create_string_buffer(fmt.size)
        count = ctypes.CDLL("/usr/lib/libproc.dylib").proc_pidinfo(pid, 3, 0, data, fmt.size)
        if count != fmt.size:
            return None
        fields = fmt.unpack(data.raw)
        if fields[1] == 5:  # SZOMB
            return None
        return "%s.%06d" % fields[-2:]
    try:
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
        return fields[19] if fields[0] != "Z" else None
    except (FileNotFoundError, IndexError):
        return None
