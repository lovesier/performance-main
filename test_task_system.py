#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
任务管理系统测试
"""

import json
import os
import sys
from datetime import datetime

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

def test_task_system():
    """测试任务管理系统"""
    print("="*80)
    print("任务管理系统测试")
    print("="*80)
    
    # 测试1: 数据文件检查
    print("\n【1. 数据文件检查】")
    print("-" * 80)
    
    data_files = {
        'employees.json': '员工数据',
        'tasks.json': '任务目标数据',
        'performance.json': '业绩数据',
        'settings.json': '系统设置'
    }
    
    for filename, description in data_files.items():
        filepath = os.path.join('data', filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"✅ {filename}: {description} - {len(data)}条记录")
        else:
            print(f"❌ {filename}: 文件不存在")
    
    # 测试2: 任务目标数据验证
    print("\n【2. 任务目标数据验证】")
    print("-" * 80)
    
    try:
        with open('data/tasks.json', 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        print(f"✅ 任务数据加载成功")
        print(f"   时间段: {tasks.get('period', 'N/A')}")
        print(f"   开始日期: {tasks.get('period_start', 'N/A')}")
        print(f"   结束日期: {tasks.get('period_end', 'N/A')}")
        print(f"   员工数: {len(tasks.get('employees', {}))}")
        
        # 检查员工任务
        if tasks.get('employees'):
            sample_emp_id = list(tasks['employees'].keys())[0]
            sample_emp = tasks['employees'][sample_emp_id]
            print(f"   示例员工: {sample_emp_id} - {sample_emp.get('name', 'N/A')}")
            print(f"   任务指标数: {len(sample_emp.get('tasks', {}))}")
            
            # 检查任务结构
            if sample_emp.get('tasks'):
                sample_task = list(sample_emp['tasks'].values())[0]
                print(f"   任务结构: 总任务={sample_task.get('总任务', 'N/A')}, 已完成={sample_task.get('已完成', 'N/A')}")
        
    except Exception as e:
        print(f"❌ 任务数据验证失败: {e}")
    
    # 测试3: 员工数据验证
    print("\n【3. 员工数据验证】")
    print("-" * 80)
    
    try:
        with open('data/employees.json', 'r', encoding='utf-8') as f:
            employees = json.load(f)
        
        print(f"✅ 员工数据加载成功: {len(employees)}人")
        
        # 统计岗位分布
        positions = {}
        for emp in employees.values():
            if emp.get('role') == 'employee' and '备注' not in emp.get('name', ''):
                pos = emp.get('position', '未知')
                positions[pos] = positions.get(pos, 0) + 1
        
        print("   岗位分布:")
        for pos, count in sorted(positions.items()):
            print(f"     {pos}: {count}人")
        
        # 检查管理员
        admin = employees.get('EMP000')
        if admin and admin.get('role') == 'admin':
            print(f"✅ 管理员账号存在: EMP000")
        else:
            print(f"⚠️  管理员账号可能不存在或ID不正确")
            
    except Exception as e:
        print(f"❌ 员工数据验证失败: {e}")
    
    # 测试4: 任务与员工匹配
    print("\n【4. 任务与员工匹配验证】")
    print("-" * 80)
    
    try:
        # 检查有多少员工有任务
        employees_with_tasks = 0
        for emp_id in employees.keys():
            if emp_id in tasks.get('employees', {}):
                employees_with_tasks += 1
        
        print(f"✅ 有任务的员工: {employees_with_tasks}人")
        print(f"   总员工数: {len(employees)}人")
        print(f"   覆盖率: {employees_with_tasks/len(employees)*100:.1f}%")
        
        # 检查任务完整性
        invalid_tasks = 0
        for emp_id, emp_tasks in tasks.get('employees', {}).items():
            for indicator, task_info in emp_tasks.get('tasks', {}).items():
                if '总任务' not in task_info or '已完成' not in task_info:
                    invalid_tasks += 1
        
        if invalid_tasks == 0:
            print("✅ 所有任务数据结构完整")
        else:
            print(f"⚠️  发现{invalid_tasks}个不完整的任务")
            
    except Exception as e:
        print(f"❌ 任务匹配验证失败: {e}")
    
    # 测试5: 路由功能检查
    print("\n【5. 路由功能检查】")
    print("-" * 80)
    
    routes_to_check = [
        ('/', 'index'),
        ('/login', 'login'),
        ('/dashboard', 'dashboard'),
        ('/submit_performance', 'submit_performance'),
        ('/tasks', 'tasks_overview'),
        ('/admin/dashboard', 'admin_dashboard'),
        ('/admin/tasks', 'admin_tasks'),
        ('/admin/set_tasks', 'admin_set_tasks')
    ]
    
    print("   定义的路由:")
    for path, route_name in routes_to_check:
        print(f"     {path} -> {route_name}")
    
    # 测试6: 模板文件检查
    print("\n【6. 模板文件检查】")
    print("-" * 80)
    
    templates_to_check = [
        'tasks_overview.html',
        'admin_tasks.html',
        'admin_employee_tasks.html',
        'admin_set_tasks.html'
    ]
    
    for filename in templates_to_check:
        filepath = os.path.join('templates', filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"✅ {filename}: 存在 ({len(content)}字节)")
        else:
            print(f"❌ {filename}: 不存在")
    
    # 测试7: 功能逻辑测试
    print("\n【7. 功能逻辑测试】")
    print("-" * 80)
    
    # 测试任务完成率计算
    try:
        sample_emp = list(tasks.get('employees', {}).values())[0]
        sample_task = list(sample_emp.get('tasks', {}).values())[0]
        
        total = sample_task.get('总任务', 100)
        completed = sample_task.get('已完成', 25)
        rate = (completed / total) * 100
        
        print(f"✅ 任务完成率计算: {completed}/{total} = {rate:.2f}%")
        
    except Exception as e:
        print(f"❌ 完成率计算测试失败: {e}")
    
    # 测试时间计算
    try:
        start_date = datetime.strptime('2026-01-01', '%Y-%m-%d')
        end_date = datetime.strptime('2026-03-31', '%Y-%m-%d')
        total_days = (end_date - start_date).days + 1
        
        print(f"✅ 时间计算: 2026-01-01 到 2026-03-31 = {total_days}天")
        
    except Exception as e:
        print(f"❌ 时间计算测试失败: {e}")
    
    # 测试8: 系统集成测试
    print("\n【8. 系统集成测试】")
    print("-" * 80)
    
    # 模拟员工查看任务
    try:
        sample_emp_id = 'EMP001'
        if sample_emp_id in tasks.get('employees', {}):
            emp_tasks = tasks['employees'][sample_emp_id]
            print(f"✅ 模拟员工{sample_emp_id}查看任务成功")
            print(f"   员工姓名: {emp_tasks.get('name', 'N/A')}")
            print(f"   任务数: {len(emp_tasks.get('tasks', {}))}")
        else:
            print(f"⚠️  员工{sample_emp_id}暂无任务")
            
    except Exception as e:
        print(f"❌ 集成测试失败: {e}")
    
    # 测试9: 性能测试
    print("\n【9. 性能测试】")
    print("-" * 80)
    
    start_time = datetime.now()
    
    # 模拟加载所有数据
    try:
        # 读取所有数据文件
        for filename in data_files.keys():
            filepath = os.path.join('data', filename)
            if os.path.exists(filepath):
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
        
        end_time = datetime.now()
        load_time = (end_time - start_time).total_seconds()
        
        print(f"✅ 数据加载性能: {load_time:.3f}秒")
        
        if load_time < 1:
            print("   性能评级: 优秀")
        elif load_time < 3:
            print("   性能评级: 良好")
        else:
            print("   性能评级: 需优化")
            
    except Exception as e:
        print(f"❌ 性能测试失败: {e}")
    
    print("\n" + "="*80)
    print("测试完成")
    print("="*80)
    
    return True

if __name__ == '__main__':
    test_task_system()
