import os
import subprocess
from datetime import datetime
from hw_8.ps_aux_parser import ps_aux_parser


def main():
    current_date_time = datetime.now()
    result = subprocess.run('ps aux',
                            shell=True,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    assert result.returncode == 0
    assert not result.stderr, f'Expected exit code {result.stderr}'
    text_file = open("aux_info_file.txt", "w")
    text_file.write(result.stdout.decode().rstrip())
    text_file.close()

    res_info = ps_aux_parser()
    users = ""
    for key in res_info.user_process:
        users = users + key + ', '
    user_process_str = ""
    for key, value in res_info.user_process.items():
        user_process_str = user_process_str + key + ": " + str(value) + '\n'
    result = (f"- Отчёт о состоянии системы:\n"
              f"- Пользователи системы: {users}\n"
              f"- Процессов запущено: {res_info.process_count}\n"
              f"- Пользовательских процессов:\n"
              f"{user_process_str}"
              f"- Всего памяти используется: {round(res_info.mem, 1)}\n"
              f"- Всего CPU используется: {round(res_info.cpu, 1)}\n"
              f"- Больше всего памяти использует: {res_info.max_mem[1]}\n"
              f"- Больше всего CPU использует: {res_info.max_cpu[1]}\n")

    file_name = f"report {current_date_time}.txt"
    exit_status = os.system(f'echo "{result}" > "{file_name}"')
    assert exit_status == 0

    print(result)


if __name__ == "__main__":
    main()