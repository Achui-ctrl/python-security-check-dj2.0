import sys
sys.stdout.reconfigure(encoding='utf-8')
# check_items.py
# 等保2.0三级 Linux 核心检查项（适配 Ubuntu 20.04/22.04）

check_list = [
    # 1. 账户安全 - 空密码账户检测
    {
        "category": "账户安全",
        "item": "是否存在空密码账户",
        "cmd": "sudo cat /etc/shadow | awk -F: '$2 ~ /^$/ {print $1}'",
        "standard": "",
        "suggestion": "给空密码账户设置密码（passwd 用户名），或删除无用账户（userdel 用户名）"
    },
    # 2. 账户安全 - 禁止root远程SSH登录
    {
        "category": "账户安全",
        "item": "是否禁止root远程SSH登录",
        "cmd": "grep -E '^#?PermitRootLogin' /etc/ssh/sshd_config | awk '{print $2}'",
        "standard": "prohibit-password",
        "suggestion": "Ubuntu默认prohibit-password即为合规，无需修改"
    },
    # 3. 权限安全 - /etc/passwd权限合规
    {
        "category": "权限安全",
        "item": "/etc/passwd文件权限是否合规",
        "cmd": "ls -l /etc/passwd | awk '{print $1}'",
        "standard": "-rw-r--r--",
        "suggestion": "修改权限为644（chmod 644 /etc/passwd）"
    },
    # 4. 权限安全 - /etc/shadow权限合规
    {
        "category": "权限安全",
        "item": "/etc/shadow文件权限是否合规",
        "cmd": "ls -l /etc/shadow | awk '{print $1}'",
        "standard": "-rw-r-----",
        "suggestion": "修改权限为600（chmod 600 /etc/shadow）"
    },
    # 5. 服务安全 - 禁用cups服务
    {
        "category": "服务安全",
        "item": "是否禁用cups服务",
        "cmd": "systemctl is-active cups",
        "standard": "inactive",
        "suggestion": "停止并禁用cups服务（systemctl stop cups && systemctl disable cups）"
    }
]

# 测试：打印检查项数量，验证代码无语法错误
if __name__ == "__main__":
    print(f"已加载 {len(check_list)} 个等保核心检查项")
    # 打印每个检查项的命令，确认已适配
    for i, item in enumerate(check_list):
        print(f"\n{i+1}. {item['item']}")
        print(f"检查命令：{item['cmd']}")
        print(f"合规标准：{item['standard']}")