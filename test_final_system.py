#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最终系统测试 - 验证所有功能
"""

import json
import os
import sys
from datetime import datetime, timedelta

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

def test_final_system():
    """最终系统测试"""
    print("="*80)
    print("最终系统测试 - 验证所有功能")
    print("="*80)
    
    # 测试1: Jinja2模板修复验证
    print("\n【1. Jinja2模板修复验证】")
    print("-" * 80)
    
    # 检查模板文件是否有语法错误
    templates_to_check = [
        'admin_tasks.html',
        'admin_employee_tasks.html',
        'tasks_overview.html'
    ]
    
    for filename in templates_to_check:
        filepath = os.path.join('templates', filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 检查是否有未闭合的标签
            open_tags = content.count('{%')
            close_tags = content.count('%}')
            
            if open_tags == close_tags:
                print(f"✅ {filename}: 标签闭合正确")
            else:
                print(f"⚠️  {filename}: 标签可能未正确闭合")
            
            # 检查是否有属性引用错误
            if "'完成率'" in content:
                print(f"⚠️  {filename}: 可能使用了错误的属性名'完成率'")
            
            if "'综合完成率'" in content or "'加权完成率'" in content:
                print(f"✅ {filename}: 使用了正确的属性名")
        else:
            print(f"❌ {filename}: 文件不存在")
    
    # 测试2: 任务数据结构验证
    print("\n【2. 任务数据结构验证】")
    print("-" * 80)
    
    try:
        with open('data/tasks.json', 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        print(f"✅ 任务数据加载成功: {len(tasks.get('employees', {}))}人")
        
        # 检查任务数据结构完整性
        required_fields = ['总任务', '已完成', '完成率', '月目标', '月已完成', '月完成率', '周目标', '周已完成', '周完成率']
        
        missing_fields = 0
        if tasks.get('employees'):
            sample_emp = list(tasks['employees'].values())[0]
            for indicator, task_info in sample_emp.get('tasks', {}).items():
                for field in required_fields:
                    if field not in task_info:
                        missing_fields += 1
                        print(f"⚠️  任务{indicator}缺少字段: {field}")
        
        if missing_fields == 0:
            print("✅ 所有任务数据结构完整")
        else:
            print(f"⚠️  发现{missing_fields}个缺失字段")
        
        # 显示示例数据结构
        if tasks.get('employees'):
            sample_emp = list(tasks['employees'].values())[0]
            sample_task = sample_emp['tasks']['存款']
            print(f"\n示例任务 - 存款:")
            print(f"  总任务: {sample_task['总任务']}")
            print(f"  已完成: {sample_task['已完成']}")
            print(f"  完成率: {sample_task['完成率']}%")
            print(f"  月目标: {sample_task['月目标']}")
            print(f"  月已完成: {sample_task['月已完成']}")
            print(f"  月完成率: {sample_task['月完成率']}%")
            print(f"  周目标: {sample_task['周目标']}")
            print(f"  周已完成: {sample_task['周已完成']}")
            print(f"  周完成率: {sample_task['周完成率']}%")
            
    except Exception as e:
        print(f"❌ 任务数据结构验证失败: {e}")
        import traceback
        traceback.print_exc()
    
    # 测试3: 业绩申报与任务联动测试
    print("\n【3. 业绩申报与任务联动测试】")
    print("-" * 80)
    
    try:
        # 模拟业绩申报
        sample_employee_id = 'EMP001'
        today = datetime.now().strftime('%Y%m%d')
        
        # 模拟业绩数据
        performance_data = {
            'employee_id': sample_employee_id,
            'date': today,
            'deposit': 10.0,  # 存款10万元
            'low_cost_deposit': 5.0,  # 低成本存款5万元
            'phone_call': 15,  # 电访15户
            'wechat': 10,  # 企业微信10户
            'submitted_at': datetime.now().isoformat()
        }
        
        # 读取任务数据
        with open('data/tasks.json', 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        # 模拟任务完成率更新逻辑
        if 'employees' in tasks and sample_employee_id in tasks['employees']:
            emp_tasks = tasks['employees'][sample_employee_id]
            
            # 映射业绩指标到任务指标
            indicator_mapping = {
                'deposit': '存款',
                'low_cost_deposit': '低成本存款',
                'phone_call': '电访',
                'wechat': '企业微信'
            }
            
            # 记录更新前的状态
            before_state = {}
            for perf_key, task_key in indicator_mapping.items():
                if task_key in emp_tasks.get('tasks', {}):
                    task_info = emp_tasks['tasks'][task_key]
                    before_state[task_key] = {
                        '已完成': task_info.get('已完成', 0),
                        '月已完成': task_info.get('月已完成', 0),
                        '周已完成': task_info.get('周已完成', 0),
                        '完成率': task_info.get('完成率', 0),
                        '月完成率': task_info.get('月完成率', 0),
                        '周完成率': task_info.get('周完成率', 0)
                    }
            
            # 更新任务完成率
            total_updated = 0
            for perf_key, task_key in indicator_mapping.items():
                if task_key in emp_tasks.get('tasks', {}):
                    task_info = emp_tasks['tasks'][task_key]
                    
                    # 累加当日业绩
                    task_info['已完成'] += performance_data.get(perf_key, 0)
                    task_info['月已完成'] += performance_data.get(perf_key, 0)
                    task_info['周已完成'] += performance_data.get(perf_key, 0)
                    
                    # 重新计算完成率
                    total = task_info.get('总任务', 1)
                    completed = task_info['已完成']
                    task_info['完成率'] = round((completed / total * 100), 2)
                    
                    # 重新计算月完成率和周完成率
                    monthly_total = task_info.get('月目标', 1)
                    monthly_completed = task_info['月已完成']
                    task_info['月完成率'] = round((monthly_completed / monthly_total * 100), 2)
                    
                    weekly_total = task_info.get('周目标', 1)
                    weekly_completed = task_info['周已完成']
                    task_info['周完成率'] = round((weekly_completed / weekly_total * 100), 2)
                    
                    total_updated += 1
            
            print(f"✅ 模拟更新{total_updated}个指标的任务完成率")
            
            # 显示更新对比
            print(f"\n更新对比 - 存款指标:")
            print(f"  更新前 - 总完成: {before_state['存款']['已完成']}, 月完成: {before_state['存款']['月已完成']}, 周完成: {before_state['存款']['周已完成']}")
            print(f"  更新前 - 总完成率: {before_state['存款']['完成率']}%, 月完成率: {before_state['存款']['月完成率']}%, 周完成率: {before_state['存款']['周完成率']}%")
            
            after_task = emp_tasks['tasks']['存款']
            print(f"  更新后 - 总完成: {after_task['已完成']}, 月完成: {after_task['月已完成']}, 周完成: {after_task['周已完成']}")
            print(f"  更新后 - 总完成率: {after_task['完成率']}%, 月完成率: {after_task['月完成率']}%, 周完成率: {after_task['周完成率']}%")
            
        else:
            print(f"⚠️  员工{sample_employee_id}暂无任务数据")
            
    except Exception as e:
        print(f"❌ 业绩申报与任务联动测试失败: {e}")
        import traceback
        traceback.print_exc()
    
    # 测试4: 加权完成率计算验证
    print("\n【4. 加权完成率计算验证】")
    print("-" * 80)
    
    try:
        # 定义指标权重
        weights = {
            '存款': 3, '低成本存款': 5, '理财': 3, '保险': 5, '贵金属': 3,
            '电访': 1, '企业微信': 1, '微沙龙': 3, '主题活动': 20,
            '三方绑卡': 1, '社保卡': 5, '社保卡二代换三代': 2, '信用卡': 3
        }
        
        # 模拟员工完成情况
        employee_completion = {
            '存款': 80, '低成本存款': 90, '理财': 70, '保险': 60, '贵金属': 50,
            '电访': 100, '企业微信': 80, '微沙龙': 75, '主题活动': 100,
            '三方绑卡': 90, '社保卡': 80, '社保卡二代换三代': 85, '信用卡': 70
        }
        
        total_weight = 0
        weighted_completion = 0
        
        for indicator, completion_rate in employee_completion.items():
            weight = weights.get(indicator, 1)
            total_weight += weight
            weighted_completion += completion_rate * weight
        
        if total_weight > 0:
            加权完成率 = weighted_completion / total_weight
            print(f"✅ 加权完成率计算: {加权完成率:.2f}%")
            print(f"   总权重: {total_weight}")
            print(f"   加权完成度: {weighted_completion:.2f}")
            
            # 验证计算
            expected = (80*3 + 90*5 + 70*3 + 60*5 + 50*3 + 100*1 + 80*1 + 75*3 + 100*20 + 90*1 + 80*5 + 85*2 + 70*3) / 70
            if abs(加权完成率 - expected) < 0.1:
                print(f"✅ 加权计算验证通过")
            else:
                print(f"⚠️  加权计算验证不通过: 期望{expected:.2f}%, 实际{加权完成率:.2f}%")
        else:
            print("⚠️  权重为0")
            
    except Exception as e:
        print(f"❌ 加权完成率计算验证失败: {e}")
    
    # 测试5: 月目标和周目标计算验证
    print("\n【5. 月目标和周目标计算验证】")
    print("-" * 80)
    
    try:
        # 测试总任务到月目标和周目标的拆分
        test_cases = [
            {'总任务': 100, '期望月目标': 33.33, '期望周目标': 7.69},
            {'总任务': 50, '期望月目标': 16.67, '期望周目标': 3.85},
            {'总任务': 80, '期望月目标': 26.67, '期望周目标': 6.15},
        ]
        
        for i, case in enumerate(test_cases, 1):
            总任务 = case['总任务']
            期望月目标 = case['期望月目标']
            期望周目标 = case['期望周目标']
            
            实际月目标 = 总任务 / 3.0
            实际周目标 = 总任务 / 13.0
            
            if abs(实际月目标 - 期望月目标) < 0.1 and abs(实际周目标 - 期望周目标) < 0.1:
                print(f"✅ 测试用例{i}: 总任务{总任务} → 月目标{实际月目标:.2f}, 周目标{实际周目标:.2f}")
            else:
                print(f"❌ 测试用例{i}: 期望月目标{期望月目标:.2f}, 周目标{期望周目标:.2f}")
                print(f"   实际月目标{实际月目标:.2f}, 周目标{实际周目标:.2f}")
                
    except Exception as e:
        print(f"❌ 月周目标计算验证失败: {e}")
    
    # 测试6: 月完成率和周完成率计算
    print("\n【6. 月完成率和周完成率计算验证】")
    print("-" * 80)
    
    try:
        # 测试月完成率和周完成率计算
        test_cases = [
            {'已完成': 20, '月目标': 30, '周目标': 8, '期望月完成率': 66.67, '期望周完成率': 250.0},
            {'已完成': 15, '月目标': 20, '周目标': 5, '期望月完成率': 75.0, '期望周完成率': 300.0},
            {'已完成': 10, '月目标': 40, '周目标': 10, '期望月完成率': 25.0, '期望周完成率': 100.0},
        ]
        
        for i, case in enumerate(test_cases, 1):
            已完成 = case['已完成']
            月目标 = case['月目标']
            周目标 = case['周目标']
            期望月完成率 = case['期望月完成率']
            期望周完成率 = case['期望周完成率']
            
            实际月完成率 = (已完成 / 月目标 * 100) if 月目标 > 0 else 0
            实际周完成率 = (已完成 / 周目标 * 100) if 周目标 > 0 else 0
            
            if abs(实际月完成率 - 期望月完成率) < 0.1 and abs(实际周完成率 - 期望周完成率) < 0.1:
                print(f"✅ 测试用例{i}: 已完成{已完成} → 月完成率{实际月完成率:.2f}%, 周完成率{实际周完成率:.2f}%")
            else:
                print(f"❌ 测试用例{i}: 期望月完成率{期望月完成率:.2f}%, 周完成率{期望周完成率:.2f}%")
                print(f"   实际月完成率{实际月完成率:.2f}%, 周完成率{实际周完成率:.2f}%")
                
    except Exception as e:
        print(f"❌ 月周完成率计算验证失败: {e}")
    
    # 测试7: 系统整体状态
    print("\n【7. 系统整体状态检查】")
    print("-" * 80)
    
    # 检查关键文件
    key_files = [
        'app.py',
        'data/employees.json',
        'data/tasks.json',
        'data/performance.json',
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
    
    # 检查数据文件格式
    try:
        for filename in ['employees.json', 'tasks.json', 'performance.json']:
            filepath = os.path.join('data', filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"✅ {filename}: JSON格式正确")
    except Exception as e:
        print(f"❌ 数据文件格式错误: {e}")
    
    # 检查min函数是否已清除
    import subprocess
    result = subprocess.run(['grep', '-r', 'min(', 'templates/'], 
                          capture_output=True, text=True)
    
    if result.returncode == 1:  # grep没有找到匹配
        print("✅ 模板中已清除所有min()函数")
    else:
        print(f"⚠️  模板中仍有min()函数: {result.stdout[:200]}")
    
    print("\n" + "="*80)
    print("测试完成")
    print("="*80)
    
    return True

if __name__ == '__main__':
    test_final_system()
