#!/usr/bin/env python3
"""
测试登录功能并修复可能的错误
"""

import json
import os
import sys

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

def test_login():
    """测试登录功能"""
    print("="*60)
    print("测试登录功能")
    print("="*60)
    
    # 读取员工数据
    employees_file = 'data/employees.json'
    
    try:
        with open(employees_file, 'r', encoding='utf-8') as f:
            employees = json.load(f)
        
        print(f"✓ 员工数据加载成功")
        print(f"  数据类型: {type(employees)}")
        print(f"  员工数量: {len(employees)}")
        
        # 检查数据格式
        if isinstance(employees, dict):
            print("✓ 数据格式正确（字典）")
            
            # 测试管理员登录
            admin_id = 'EMP000'
            admin_password = 'admin123'
            
            if admin_id in employees:
                admin = employees[admin_id]
                print(f"✓ 找到管理员账号: {admin_id}")
                print(f"  姓名: {admin.get('name', 'N/A')}")
                print(f"  角色: {admin.get('role', 'N/A')}")
                
                if admin.get('password') == admin_password:
                    print("✓ 密码验证通过")
                    print("✅ 管理员登录成功！")
                    return True
                else:
                    print("✗ 密码错误")
                    print(f"  输入: {admin_password}")
                    print(f"  存储: {admin.get('password', 'N/A')}")
            else:
                print(f"✗ 未找到管理员账号: {admin_id}")
                print(f"  前10个员工ID: {list(employees.keys())[:10]}")
                
        elif isinstance(employees, list):
            print("⚠ 数据格式是列表，需要转换为字典")
            print(f"  列表长度: {len(employees)}")
            if len(employees) > 0:
                print(f"  第一个元素: {employees[0]}")
                
            # 转换为字典格式
            employees_dict = {}
            for emp in employees:
                if 'id' in emp:
                    employees_dict[emp['id']] = emp
                else:
                    print(f"✗ 员工数据缺少id字段: {emp}")
            
            # 保存修正后的数据
            print(f"✓ 转换为字典格式，共{len(employees_dict)}人")
            with open(employees_file, 'w', encoding='utf-8') as f:
                json.dump(employees_dict, f, ensure_ascii=False, indent=2)
            print("✓ 已保存修正后的数据")
            
        else:
            print(f"✗ 未知的数据格式: {type(employees)}")
            print(f"  内容: {employees}")
            
    except Exception as e:
        print(f"✗ 错误: {e}")
        import traceback
        traceback.print_exc()
        
    return False

if __name__ == '__main__':
    test_login()
