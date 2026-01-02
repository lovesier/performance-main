#!/usr/bin/env python3
"""
测试页面跳转逻辑
"""

import os
import sys

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

def test_navigation_links():
    """测试所有页面的跳转链接"""
    print("="*80)
    print("页面跳转逻辑测试")
    print("="*80)
    
    templates_dir = 'templates'
    
    # 测试1: add_employee.html
    print("\n【1. 添加员工页面 (add_employee.html)】")
    print("-" * 80)
    with open(os.path.join(templates_dir, 'add_employee.html'), 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查返回首页按钮
    if 'url_for(\'admin_dashboard\')' in content and '返回首页' in content:
        print("✅ 返回首页按钮: 存在")
    else:
        print("❌ 返回首页按钮: 不存在")
    
    # 检查取消按钮
    if 'url_for(\'employee.employee_management\')' in content and '取消' in content:
        print("✅ 取消按钮: 存在（跳转到员工列表）")
    else:
        print("❌ 取消按钮: 不存在")
    
    # 检查保存按钮
    if 'type="submit"' in content and '保存' in content:
        print("✅ 保存按钮: 存在")
    else:
        print("❌ 保存按钮: 不存在")
    
    # 测试2: employee_management.html
    print("\n【2. 员工列表页面 (employee_management.html)】")
    print("-" * 80)
    with open(os.path.join(templates_dir, 'employee_management.html'), 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查返回首页按钮
    if 'url_for(\'admin_dashboard\')' in content and '返回首页' in content:
        print("✅ 返回首页按钮: 存在")
    else:
        print("❌ 返回首页按钮: 不存在")
    
    # 检查新增员工按钮
    if 'url_for(\'employee.add_employee\')' in content and '新增员工' in content:
        print("✅ 新增员工按钮: 存在")
    else:
        print("❌ 新增员工按钮: 不存在")
    
    # 测试3: ranking.html
    print("\n【3. 排名页面 (ranking.html)】")
    print("-" * 80)
    with open(os.path.join(templates_dir, 'ranking.html'), 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查管理员返回首页按钮
    if 'session.get' in content and "'admin'" in content and '返回管理首页' in content:
        print("✅ 管理员返回首页按钮: 存在（条件显示）")
    else:
        print("❌ 管理员返回首页按钮: 不存在")
    
    # 检查普通功能菜单
    if 'url_for(\'dashboard\')' in content and '仪表盘' in content:
        print("✅ 仪表盘链接: 存在")
    else:
        print("❌ 仪表盘链接: 不存在")
    
    # 测试4: edit_employee.html
    print("\n【4. 编辑员工页面 (edit_employee.html)】")
    print("-" * 80)
    with open(os.path.join(templates_dir, 'edit_employee.html'), 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查返回首页按钮
    if 'url_for(\'admin_dashboard\')' in content and '返回首页' in content:
        print("✅ 返回首页按钮: 存在")
    else:
        print("❌ 返回首页按钮: 不存在")
    
    # 检查取消按钮
    if 'url_for(\'employee.employee_management\')' in content and '取消' in content:
        print("✅ 取消按钮: 存在（跳转到员工列表）")
    else:
        print("❌ 取消按钮: 不存在")
    
    # 测试5: login.html
    print("\n【5. 登录页面 (login.html)】")
    print("-" * 80)
    with open(os.path.join(templates_dir, 'login.html'), 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查管理员账号描述
    if 'EMP000' in content and 'admin123' in content:
        print("✅ 管理员账号描述: 正确（EMP000 / admin123）")
    elif 'EMP004' in content:
        print("❌ 管理员账号描述: 错误（还是EMP004）")
    else:
        print("❌ 管理员账号描述: 不存在")
    
    # 检查员工账号描述
    if 'EMP001' in content and '123456' in content:
        print("✅ 员工账号描述: 正确")
    else:
        print("❌ 员工账号描述: 不存在")
    
    print("\n" + "="*80)
    print("测试完成")
    print("="*80)

if __name__ == '__main__':
    test_navigation_links()
