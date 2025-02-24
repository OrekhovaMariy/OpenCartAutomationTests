import subprocess
from datetime import datetime


def make_request(request_str: str) -> str:
    result = subprocess.run([request_str],
                            shell=True,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    assert result.returncode == 0
    assert not result.stderr, f'Expected exit code {result.stderr}'
    return result.stdout.decode().rstrip()


def grep_request(request_str: str) -> str:
    return f"ps aux | grep {request_str} | wc -l"

def main():
    current_date_time = datetime.now()
    users = make_request("ps aux --sort=-user --no-heading | awk '{print $1}' | uniq").splitlines()
    users_str = '- Пользователи системы: %s' % ', '.join(users)
    count_of_proc = '\n- Процессов запущено: %s' % ': '.join(
        make_request("ps aux --no-heading | awk '{print $1}' | wc -l").splitlines())

    user_proc = '\n- Пользовательских процессов:'
    for user in users:
        user_proc = user_proc + f"\n{user}: {make_request(grep_request(user))}"

    using_mem = '\n- Всего памяти используется: %s' % ': '.join(
        make_request("ps aux  | awk '{s+=$4; } END {print s}'").splitlines())
    using_cpu = '\n- Всего CPU используется: %s' % ': '.join(
        make_request("ps aux  | awk '{s+=$3; } END {print s}'").splitlines())
    max_proc_mem = '\n- Больше всего памяти использует: %s' % ': '.join(
        make_request("ps axh -o command --sort=-%mem | head -n 1").splitlines())[:20]
    max_proc_cpu = '\n- Больше всего CPU использует: %s' % ': '.join(
        make_request("ps axh -o command --sort=-%cpu | head -n 1").splitlines())[:20]

    result = ('Отчёт о состоянии системы:\n' + users_str + count_of_proc + user_proc + using_mem + using_cpu +
              max_proc_mem + max_proc_cpu)

    print(result)
    text_file = open(f"report {current_date_time}.txt", "w")
    text_file.write(result)
    text_file.close()

if __name__ == "__main__":
    main()