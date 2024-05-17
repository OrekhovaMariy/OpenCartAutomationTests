import os
import subprocess


def test_cmd_with_os_system():
    exit_status = os.system('echo "Something" > myfile.txt')
    assert exit_status == 0

    exit_status = os.system('ls *.txt')
    assert exit_status == 0


def test_cmd_with_subprocess():
    result = subprocess.run('echo "Something" > myfile_1.txt',
                            shell=True,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    assert result.returncode == 0
    assert not result.stderr, f'Expected exit code {result.stderr}'

    result = subprocess.run('ls *.tx',
                            shell=True,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    assert result.returncode == 0
    assert not result.stderr, f'Expected exit code {result.stderr}'
    assert result.stdout.decode().rstrip() == 'myfile_1.txt'
