import sys
import os  # 原有
from datetime import datetime  # 原有
sys.stdout.reconfigure(encoding='utf-8')  # 原有
from ssh_utils import execute_ssh_command  # 原有
from check_items import check_list  # 修正拼写错误

HOST = "192.168.80.136"
PORT = 22  # 修正为整数
USER = "wangwei"
PASS = "123"

if __name__ == "__main__":
    # ====================== 新增：报告功能开始 ======================
    # 1. 创建报告保存目录
    report_dir = "reports"
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)
    
    # 2. 生成带时间戳的报告文件名（避免重复）
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = os.path.join(report_dir, f"等保检查报告_{timestamp}.md")
    
    # 3. 打开报告文件（UTF-8编码保证中文不乱码）
    with open(report_file, 'w', encoding='utf-8') as report_f:
        # 写入报告头部信息
        report_f.write("# 等保2.0三级检查报告（乌班图适配版）\n")
        report_f.write(f"- 检查主机：{HOST}\n")
        report_f.write(f"- 检查时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        report_f.write("="*40 + "\n")
        report_f.write("开始等保2.0三级检查（乌班图适配版）\n")
        report_f.write("="*40 + "\n")
    # ====================== 新增：报告功能结束（头部） ======================

    # 原有代码：终端打印标题
    print("="*40)
    print("开始等保2.0三级检查（乌班图适配版）")
    print("="*40)

    # 原有代码：遍历检查项
    for i ,item in enumerate(check_list):
        # 原有代码：终端打印检查项信息
        print(f"\n{i+1}.{item['item']}")
        print(f"检查命令: {item['cmd']}")
        result= execute_ssh_command(HOST,PORT,USER,PASS,item["cmd"])
        print(f"实际输出{result}")
        standard = item['standard']
        if result == standard:
            print("结果合规")
        else:
            print("结果不合规")
            print(f"建议：{item['suggestion']}")
        
        # ====================== 新增：写入当前检查项到报告 ======================
        with open(report_file, 'a', encoding='utf-8') as report_f:  # 'a' 是追加模式
            report_f.write(f"\n{i+1}. {item['item']}\n")
            report_f.write(f"- 检查命令：{item['cmd']}\n")
            report_f.write(f"- 实际输出：{result}\n")
            if result == standard:
                report_f.write("- 结果：合规\n")
            else:
                report_f.write("- 结果：不合规\n")
                report_f.write(f"- 建议：{item['suggestion']}\n")
    # ====================== 新增：报告结尾 ======================
    with open(report_file, 'a', encoding='utf-8') as report_f:
        report_f.write("\n" + "="*40 + "\n")
        report_f.write("检查完成！\n")
        report_f.write("="*40 + "\n")
    
    # 新增：提示报告生成完成
    print("\n" + "="*40)
    print(f"📄 检查完成！报告已保存至：\n{report_file}")
    print("="*40)