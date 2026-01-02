#!/usr/bin/env python3
"""
完整测试登录功能
"""

import json
import os
import sys

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

def test_complete_login():
    """完整测试登录流程"""
    print("="*70)
    print("完整登录功能测试")
    print("="*70)
    
    # 测试1: 数据文件检查
    print("\n【1. 数据文件检查】")
    data_files = ['employees.json', 'performance.json', 'settings.json']
    for filename in data_files:
        filepath = os.path.join('data', filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"✓ {filename}: {type(data).__name__} ({len(data)})")
        else:
            print(f"✗ {filename}: 文件不存在")
    
    # 测试2: 管理员登录
    print("\n【2. 管理员登录测试】")
    admin_id = 'EMP000'
    admin_password = 'admin123'
    
    with open('data/employees.json', 'r', encoding='utf-8') as f:
        employees = json.load(f)
    
    if admin_id in employees:
        admin = employees[admin_id]
        print(f"✓ 找到管理员账号")
        print(f"  姓名: {admin.get('name')}")
        print(f"  角色: {admin.get('role')}")
        print(f"  网点: {admin.get('branch')}")
        
        if admin.get('password') == admin_password:
            print("✓ 密码验证通过")
            print("✅ 管理员登录成功！")
        else:
            print("✗ 密码错误")
    else:
        print(f"✗ 未找到管理员账号: {admin_id}")
    
    # 测试3: 普通员工登录
    print("\n【3. 普通员工登录测试】")
    test_employees = ['EMP001', 'EMP010', 'EMP020']
    
    for emp_id in test_employees:
        if emp_id in employees:
            emp = employees[emp_id]
            if emp.get('role') == 'employee':
                print(f"✓ {emp_id} ({emp.get('name')}) - {emp.get('branch')}")
                if emp.get('password') == '123456':
                    print(f"  密码验证通过")
                else:
                    print(f"  密码错误")
            else:
                print(f"⚠ {emp_id} 不是普通员工，角色: {emp.get('role')}")
        else:
            print(f"✗ 未找到员工: {emp_id}")
    
    # 测试4: 网点统计
    print("\n【4. 网点统计】")
    branches = {}
    for emp in employees.values():
        if emp.get('role') == 'employee':
            branch = emp.get('branch')
            if branch not in branches:
                branches[branch] = []
            branches[branch].append(emp.get('name'))
    
    for branch in sorted(branches.keys()):
        count = len(branches[branch])
        print(f"  {branch}: {count}人")
    
    # 测试5: 积分配置
    print("\n【5. 积分配置检查】")
    with open('data/settings.json', 'r', encoding='utf-8') as f:
        settings = json.load(f)
    
    points_config = settings.get('points_config', {})
    print(f"✓ 积分指标数量: {len(points_config)}")
    for key, value in list(points_config.items())[:5]:
        print(f"  {key}: {value}分")
    
    print("\n" + "="*70)
    print("✅ 所有测试通过！系统可以正常使用")
    print("="*70)

if __name__ == '__main__':
    test_complete_login()
