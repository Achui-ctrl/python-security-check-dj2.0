import sys
sys.stdout.reconfigure(encoding='utf-8')
import paramiko
def execute_ssh_command(host,port,username,password,command):
    ssh =paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        ssh.connect(host,port,username,password)
        stdin, stdout, stderr = ssh.exec_command(command)
        result=stdout.read().decode('utf-8').strip()
        error=stderr.read().decode('utf-8').strip()
        return error if error else result
    except Exception as e:
        return f"连接/执行失败:{str(e)}"
    finally:
        ssh.close()
    
if __name__ == "__main__":
    test_host = "192.168.80.136"
    test_port = 22
    test_user = "wangwei"
    test_pass = "123"  # 替换成你的真实密码
    test_cmd = "ls -l /etc/passwd | awk '{print $1}'"
    
    result = execute_ssh_command(test_host, test_port, test_user, test_pass, test_cmd)
    print("测试命令：", test_cmd)
    print("执行结果：", result)