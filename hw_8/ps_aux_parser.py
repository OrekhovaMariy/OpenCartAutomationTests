import os
from dataclasses import dataclass


FILES_DIR = os.path.dirname(__file__)

def get_path(filename: str):
    return os.path.join(FILES_DIR, filename)

PS_AUX_INFO = get_path(filename="aux_info_file.txt")


def file_gen():
    with open(PS_AUX_INFO, 'r') as info:
        for line in info:
            yield line.split('\\n')


@dataclass
class PsAuxReport:
    user_process: dict
    process_count: int
    cpu: float
    mem: float
    max_cpu: tuple
    max_mem: tuple

def ps_aux_parser() -> PsAuxReport:
    info_from_file = file_gen()
    next(info_from_file)

    ps_aux_report = PsAuxReport({}, 0, 0.0, 0.0, (0.0, ""), (0.0, ""))
    while True:
        try:
            ps_aux_report.process_count = ps_aux_report.process_count + 1
            info_str = str(next(info_from_file)).split()
            cpu_temp = float(info_str[2])
            ps_aux_report.cpu = ps_aux_report.cpu + cpu_temp
            mem_temp = float(info_str[3])
            ps_aux_report.mem = ps_aux_report.mem + mem_temp
            if info_str[0][2:] in ps_aux_report.user_process:
                ps_aux_report.user_process[info_str[0][2:]] = ps_aux_report.user_process[info_str[0][2:]] + 1
                if cpu_temp > ps_aux_report.max_cpu[0]:
                    ps_aux_report.max_cpu = (cpu_temp, info_str[10][:20])
                if mem_temp > ps_aux_report.max_mem[0]:
                    ps_aux_report.max_mem = (mem_temp, info_str[10][:20])
            else:
                ps_aux_report.user_process[info_str[0][2:]] = 1
        except StopIteration:
            break
    return ps_aux_report
