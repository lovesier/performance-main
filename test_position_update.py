#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
岗位更新功能测试
"""

import json
import os
import sys

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

def test_position_update():
    """测试岗位更新功能"""
    print("="*80)
    print("岗位更新功能测试")
    print("="*80)
    
    # 测试1: 读取员工数据
    print("\n【1. 读取员工数据测试】")
    print("-" * 80)
    
    try:
        with open('data/employees.json', 'r', encoding='utf-8') as f:
            employees = json.load(f)
        print("✅ 员工数据读取成功")
        print(f"   总记录数: {len(employees)}")
    except Exception as e:
        print(f"❌ 员工数据读取失败: {e}")
        return False
    
    # 测试2: 岗位分布检查
    print("\n【2. 岗位分布检查】")
    print("-" * 80)
    
    positions = {}
    valid_employees = 0
    
    for emp in employees.values():
        if emp.get('role') == 'employee' and '备注' not in emp.get('name', ''):
            pos = emp.get('position', '未知')
            positions[pos] = positions.get(pos, 0) + 1
            valid_employees += 1
    
    print(f"有效员工数: {valid_employees}")
    print("岗位分布：")
    
    allowed_positions = ['厅堂主管', '财富经理', '综合柜员', '大堂经理']
    
    for pos, count in sorted(positions.items()):
        if pos in allowed_positions:
            print(f"   ✅ {pos}: {count}人")
        else:
            print(f"   ⚠️  {pos}: {count}人 (不在允许岗位列表中)")
    
    # 检查是否所有岗位都在允许列表中
    all_valid = all(pos in allowed_positions for pos in positions.keys() if pos != '员工')
    if all_valid:
        print("\n✅ 所有岗位都在允许列表中")
    else:
        print("\n❌ 存在不在允许列表中的岗位")
    
    # 测试3: 检查每个员工的岗位
    print("\n【3. 员工岗位详情检查（前10个）】")
    print("-" * 80)
    
    employee_list = [(emp_id, emp) for emp_id, emp in employees.items() 
                     if emp.get('role') == 'employee' and '备注' not in emp.get('name', '')]
    
    for emp_id, emp in employee_list[:10]:
        name = emp.get('name', '未知')
        branch = emp.get('branch', '未知')
        position = emp.get('position', '未知')
        
        status = "✅" if position in allowed_positions else "⚠️"
        print(f"   {status} {emp_id}: {name} - {branch} - {position}")
    
    # 测试4: 管理员账号检查
    print("\n【4. 管理员账号检查】")
    print("-" * 80)
    
    admin = employees.get('EMP000')
    if admin:
        print(f"✅ 找到管理员账号 EMP000")
        print(f"   姓名: {admin.get('name', 'N/A')}")
        print(f"   角色: {admin.get('role', 'N/A')}")
        print(f"   岗位: {admin.get('position', 'N/A')}")
        print(f"   密码: {admin.get('password', 'N/A')}")
    else:
        print("❌ 未找到管理员账号 EMP000")
    
    # 测试5: 数据完整性检查
    print("\n【5. 数据完整性检查】")
    print("-" * 80)
    
    required_fields = ['id', 'name', 'branch', 'position', 'password', 'role']
    incomplete_count = 0
    
    for emp_id, emp in employees.items():
        missing_fields = [field for field in required_fields if field not in emp]
        if missing_fields:
            print(f"   ⚠️  {emp_id}: 缺少字段 {missing_fields}")
            incomplete_count += 1
    
    if incomplete_count == 0:
        print("✅ 所有员工数据完整")
    else:
        print(f"❌ 有{incomplete_count}个员工数据不完整")
    
    # 测试6: 特殊员工检查
    print("\n【6. 特殊员工检查】")
    print("-" * 80)
    
    special_employees = [emp for emp in employees.values() if '备注' in emp.get('name', '')]
    if special_employees:
        print(f"⚠️  发现{len(special_employees)}个特殊员工：")
        for emp in special_employees:
            print(f"   {emp.get('id', 'N/A')}: {emp.get('name', 'N/A')}")
    else:
        print("✅ 没有发现特殊员工")
    
    print("\n" + "="*80)
    print("测试完成")
    print("="*80)
    
    return True

if __name__ == '__main__':
    test_position_update()
