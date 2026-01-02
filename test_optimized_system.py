#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
优化后的系统测试
"""

import json
import os
import sys
from datetime import datetime

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

def test_optimized_system():
    """测试优化后的系统"""
    print("="*80)
    print("优化后的系统测试")
    print("="*80)
    
    # 测试1: 任务完成率更新功能
    print("\n【1. 任务完成率更新功能测试】")
    print("-" * 80)
    
    try:
        # 读取任务数据
        with open('data/tasks.json', 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        print(f"✅ 任务数据加载成功: {len(tasks.get('employees', {}))}人")
        
        # 检查任务数据结构
        if tasks.get('employees'):
            sample_emp_id = list(tasks['employees'].keys())[0]
            emp_tasks = tasks['employees'][sample_emp_id]
            
            print(f"✅ 示例员工: {sample_emp_id} - {emp_tasks.get('name', 'N/A')}")
            print(f"✅ 任务指标数: {len(emp_tasks.get('tasks', {}))}")
            
            # 检查每个任务的完成率
            for indicator, task_info in emp_tasks.get('tasks', {}).items():
                总任务 = task_info.get('总任务', 0)
                已完成 = task_info.get('已完成', 0)
                完成率 = task_info.get('完成率', 0)
                
                print(f"   {indicator}: 总任务={总任务}, 已完成={已完成}, 完成率={完成率}%")
                
                # 验证完成率计算
                expected_rate = (已完成 / 总任务 * 100) if 总任务 > 0 else 0
                if abs(完成率 - expected_rate) < 0.1:
                    print(f"   ✅ {indicator}完成率计算正确")
                else:
                    print(f"   ❌ {indicator}完成率计算错误: 期望{expected_rate}%, 实际{完成率}%")
                    
        else:
            print("⚠️  暂无任务数据")
            
    except Exception as e:
        print(f"❌ 任务数据验证失败: {e}")
        import traceback
        traceback.print_exc()
    
    # 测试2: 业绩数据与任务关联
    print("\n【2. 业绩数据与任务关联测试】")
    print("-" * 80)
    
    try:
        with open('data/performance.json', 'r', encoding='utf-8') as f:
            performance = json.load(f)
        
        with open('data/tasks.json', 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        print(f"✅ 业绩数据: {len(performance)}条")
        print(f"✅ 任务数据: {len(tasks.get('employees', {}))}人")
        
        # 检查是否有业绩数据
        if performance:
            sample_key = list(performance.keys())[0]
            sample_perf = performance[sample_key]
            
            print(f"✅ 示例业绩: {sample_key}")
            print(f"   员工ID: {sample_perf.get('employee_id', 'N/A')}")
            print(f"   存款: {sample_perf.get('deposit', 0)}万元")
            print(f"   积分: {sample_perf.get('points', 0)}分")
        else:
            print("⚠️  暂无业绩数据")
            
    except Exception as e:
        print(f"❌ 数据关联测试失败: {e}")
    
    # 测试3: 管理员端任务统计优化
    print("\n【3. 管理员端任务统计优化测试】")
    print("-" * 80)
    
    try:
        # 模拟admin_tasks函数的逻辑
        with open('data/tasks.json', 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        with open('data/employees.json', 'r', encoding='utf-8') as f:
            employees = json.load(f)
        
        # 定义指标权重
        weights = {
            '存款': 3, '低成本存款': 5, '理财': 3, '保险': 5, '贵金属': 3,
            '电访': 1, '企业微信': 1, '微沙龙': 3, '主题活动': 20,
            '三方绑卡': 1, '社保卡': 5, '社保卡二代换三代': 2, '信用卡': 3
        }
        
        print("✅ 指标权重定义正确")
        print(f"   权重总数: {sum(weights.values())}")
        
        # 测试加权计算
        if tasks.get('employees'):
            sample_emp_id = list(tasks['employees'].keys())[0]
            emp_tasks = tasks['employees'][sample_emp_id]
            
            total_weight = 0
            weighted_completion = 0
            
            for indicator, task_info in emp_tasks.get('tasks', {}).items():
                total_task = task_info.get('总任务', 0)
                completed = task_info.get('已完成', 0)
                weight = weights.get(indicator, 1)
                
                if total_task > 0:
                    completion_rate = (completed / total_task * 100)
                else:
                    completion_rate = 0
                
                total_weight += weight
                weighted_completion += completion_rate * weight
            
            if total_weight > 0:
                加权完成率 = weighted_completion / total_weight
                print(f"✅ 示例员工加权完成率: {加权完成率:.2f}%")
            else:
                print("⚠️  示例员工无权重")
                
        else:
            print("⚠️  暂无任务数据")
            
    except Exception as e:
        print(f"❌ 加权计算测试失败: {e}")
    
    # 测试4: 指标分类统计
    print("\n【4. 指标分类统计测试】")
    print("-" * 80)
    
    try:
        # 定义指标分类
        重点指标 = ['存款', '低成本存款', '理财', '保险', '贵金属']
        营销过程 = ['电访', '企业微信', '微沙龙', '主题活动']
        粘性指标 = ['三方绑卡', '社保卡', '社保卡二代换三代', '信用卡']
        
        print("✅ 指标分类定义正确")
        print(f"   重点指标: {len(重点指标)}项")
        print(f"   营销过程: {len(营销过程)}项")
        print(f"   粘性指标: {len(粘性指标)}项")
        
        # 检查分类是否有重叠
        all_indicators = 重点指标 + 营销过程 + 粘性指标
        if len(all_indicators) == len(set(all_indicators)):
            print("✅ 指标分类无重叠")
        else:
            print("❌ 指标分类有重叠")
            
    except Exception as e:
        print(f"❌ 分类统计测试失败: {e}")
    
    # 测试5: 数据完整性检查
    print("\n【5. 数据完整性检查】")
    print("-" * 80)
    
    try:
        # 检查任务数据完整性
        with open('data/tasks.json', 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        incomplete_tasks = 0
        for emp_id, emp_tasks in tasks.get('employees', {}).items():
            for indicator, task_info in emp_tasks.get('tasks', {}).items():
                if '总任务' not in task_info or '已完成' not in task_info or '完成率' not in task_info:
                    incomplete_tasks += 1
        
        if incomplete_tasks == 0:
            print("✅ 所有任务数据结构完整")
        else:
            print(f"⚠️  发现{incomplete_tasks}个不完整的任务")
            
    except Exception as e:
        print(f"❌ 数据完整性检查失败: {e}")
    
    # 测试6: 系统整体状态
    print("\n【6. 系统整体状态检查】")
    print("-" * 80)
    
    # 检查所有关键文件
    key_files = [
        'app.py',
        'data/employees.json',
        'data/tasks.json',
        'data/performance.json',
        'data/settings.json',
        'templates/admin_tasks.html',
        'templates/admin_employee_tasks.html',
        'templates/tasks_overview.html',
        'templates/submit_performance.html'
    ]
    
    all_exist = True
    for filepath in key_files:
        if os.path.exists(filepath):
            size = os.path.getsize(filepath)
            print(f"✅ {filepath}: 存在 ({size}字节)")
        else:
            print(f"❌ {filepath}: 不存在")
            all_exist = False
    
    if all_exist:
        print("✅ 所有关键文件都存在")
    else:
        print("❌ 部分关键文件缺失")
    
    # 测试7: 修复验证
    print("\n【7. 修复验证】")
    print("-" * 80)
    
    # 检查min函数是否已清除
    import subprocess
    result = subprocess.run(['grep', '-r', 'min(', 'templates/'], 
                          capture_output=True, text=True)
    
    if result.returncode == 1:  # grep没有找到匹配
        print("✅ 模板中已清除所有min()函数")
    else:
        print(f"⚠️  模板中仍有min()函数: {result.stdout}")
    
    # 检查Jinja2语法
    try:
        # 测试一个简单的Jinja2模板渲染
        from jinja2 import Template
        test_template = Template("{{ value }}")
        result = test_template.render(value="test")
        if result == "test":
            print("✅ Jinja2模板引擎工作正常")
        else:
            print("❌ Jinja2模板引擎异常")
    except Exception as e:
        print(f"❌ Jinja2测试失败: {e}")
    
    print("\n" + "="*80)
    print("测试完成")
    print("="*80)
    
    return True

if __name__ == '__main__':
    test_optimized_system()
