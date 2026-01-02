#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
员工管理功能测试脚本
"""

import os
import sys
import json
from datetime import datetime

# 确保在正确目录
os.chdir('/mnt/okcomputer/output/web_app')
sys.path.insert(0, '.')

def test_import():
    """测试导入"""
    print("1. 测试模块导入...")
    try:
        from app import app, init_data
        from employee_routes import employee_bp, load_employees, save_employees, generate_employee_id
        
        print("   ✅ 所有模块导入成功")
        return True
    except Exception as e:
        print(f"   ❌ 导入失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_data_init():
    """测试数据初始化"""
    print("\n2. 测试数据初始化...")
    try:
        from app import init_data
        init_data()
        
        employees = load_employees()
        print(f"   ✅ 当前员工数量: {len(employees)}")
        
        # 显示所有员工
        for emp_id, emp in employees.items():
            print(f"      • {emp['name']} ({emp_id}) - {emp['branch']} - {emp['role']}")
        
        return True
    except Exception as e:
        print(f"   ❌ 数据初始化失败: {e}")
        return False

def test_generate_employee_id():
    """测试生成员工ID"""
    print("\n3. 测试生成员工ID...")
    try:
        from employee_routes import generate_employee_id
        
        # 测试多次生成ID
        for i in range(3):
            new_id = generate_employee_id()
            print(f"   生成ID {i+1}: {new_id}")
        
        return True
    except Exception as e:
        print(f"   ❌ 生成ID失败: {e}")
        return False

def test_add_employee():
    """测试新增员工"""
    print("\n4. 测试新增员工...")
    try:
        from app import app
        
        with app.test_client() as client:
            # 登录管理员
            with client.session_transaction() as sess:
                sess['employee_id'] = 'EMP000'
                sess['employee_name'] = '管理员'
                sess['branch'] = '支行'
                sess['role'] = 'admin'
            
            # 访问新增员工页面
            add_page = client.get('/add_employee')
            print(f"   ✅ 新增员工页面状态码: {add_page.status_code}")
            
            if add_page.status_code == 200:
                print("   ✅ 新增员工页面正常")
            else:
                print("   ❌ 新增员工页面有问题")
                return False
            
            # 提交新增员工表单
            new_employee_data = {
                'employee_id': 'EMP005',
                'name': '测试员工',
                'branch': '营业部',
                'position': '客户经理',
                'password': '123456',
                'confirm_password': '123456',
                'role': 'employee'
            }
            
            response = client.post('/add_employee', data=new_employee_data)
            print(f"   提交表单状态码: {response.status_code}")
            
            # 检查是否重定向到员工管理页面
            if response.status_code == 302:
                location = response.headers.get('Location', '')
                if 'employee_management' in location:
                    print("   ✅ 新增员工成功，重定向到员工管理页面")
                else:
                    print(f"   ⚠️  重定向到: {location}")
            
            # 验证员工是否已添加
            from employee_routes import load_employees
            employees = load_employees()
            
            if 'EMP005' in employees:
                emp = employees['EMP005']
                print(f"   ✅ 员工已添加: {emp['name']} - {emp['branch']} - {emp['role']}")
                return True
            else:
                print("   ❌ 员工未找到")
                return False
    except Exception as e:
        print(f"   ❌ 新增员工测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_view_employee_list():
    """测试查看员工列表"""
    print("\n5. 测试查看员工列表...")
    try:
        from app import app
        from employee_routes import load_employees
        
        with app.test_client() as client:
            # 登录管理员
            with client.session_transaction() as sess:
                sess['employee_id'] = 'EMP000'
                sess['employee_name'] = '管理员'
                sess['branch'] = '支行'
                sess['role'] = 'admin'
            
            # 访问员工管理页面
            response = client.get('/employee_management')
            print(f"   员工管理页面状态码: {response.status_code}")
            
            if response.status_code == 200:
                print("   ✅ 员工管理页面正常")
                
                # 检查页面内容
                data = response.get_data(as_text=True)
                if '测试员工' in data and 'EMP005' in data:
                    print("   ✅ 新添加的员工显示在列表中")
                else:
                    print("   ⚠️  页面中未找到新添加的员工")
                
                return True
            else:
                print("   ❌ 员工管理页面访问失败")
                return False
    except Exception as e:
        print(f"   ❌ 查看员工列表测试失败: {e}")
        return False

def test_edit_employee():
    """测试编辑员工"""
    print("\n6. 测试编辑员工...")
    try:
        from app import app
        
        with app.test_client() as client:
            # 登录管理员
            with client.session_transaction() as sess:
                sess['employee_id'] = 'EMP000'
                sess['employee_name'] = '管理员'
                sess['branch'] = '支行'
                sess['role'] = 'admin'
            
            # 访问编辑页面
            edit_page = client.get('/edit_employee/EMP005')
            print(f"   编辑页面状态码: {edit_page.status_code}")
            
            if edit_page.status_code == 200:
                print("   ✅ 编辑页面正常")
            else:
                print("   ❌ 编辑页面访问失败")
                return False
            
            # 提交编辑表单
            edit_data = {
                'name': '测试员工（已修改）',
                'branch': '中山',
                'position': '服务经理',
                'password': '',  # 不修改密码
                'confirm_password': '',
                'role': 'employee'
            }
            
            response = client.post('/edit_employee/EMP005', data=edit_data)
            print(f"   提交编辑状态码: {response.status_code}")
            
            if response.status_code == 302:
                print("   ✅ 编辑成功，重定向到员工管理页面")
            
            # 验证修改是否生效
            from employee_routes import load_employees
            employees = load_employees()
            
            if 'EMP005' in employees:
                emp = employees['EMP005']
                if emp['name'] == '测试员工（已修改）' and emp['branch'] == '中山':
                    print(f"   ✅ 修改已生效: {emp['name']} - {emp['branch']} - {emp['position']}")
                    return True
                else:
                    print(f"   ❌ 修改未生效: {emp}")
                    return False
            else:
                print("   ❌ 员工不存在")
                return False
    except Exception as e:
        print(f"   ❌ 编辑员工测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_delete_employee():
    """测试删除员工"""
    print("\n7. 测试删除员工...")
    try:
        from app import app
        from employee_routes import load_employees
        
        # 先检查员工是否存在
        employees_before = load_employees()
        print(f"   删除前员工数量: {len(employees_before)}")
        
        with app.test_client() as client:
            # 登录管理员
            with client.session_transaction() as sess:
                sess['employee_id'] = 'EMP000'
                sess['employee_name'] = '管理员'
                sess['branch'] = '支行'
                sess['role'] = 'admin'
            
            # 提交删除请求
            response = client.post('/delete_employee', data={
                'employee_id': 'EMP005'
            })
            print(f"   删除请求状态码: {response.status_code}")
            
            if response.status_code == 302:
                print("   ✅ 删除成功，重定向到员工管理页面")
            
            # 验证员工是否已删除
            employees_after = load_employees()
            print(f"   删除后员工数量: {len(employees_after)}")
            
            if 'EMP005' not in employees_after:
                print("   ✅ 员工已成功删除")
                return True
            else:
                print("   ❌ 员工仍然存在")
                return False
    except Exception as e:
        print(f"   ❌ 删除员工测试失败: {e}")
        return False

def test_new_employee_login():
    """测试新员工登录"""
    print("\n8. 测试新员工登录...")
    try:
        from app import app
        from employee_routes import load_employees, save_employees
        
        # 先添加一个测试员工
        employees = load_employees()
        new_employee = {
            'id': 'EMP006',
            'name': '登录测试员工',
            'branch': '营业部',
            'position': '客户经理',
            'password': 'test123',
            'role': 'employee',
            'created_at': datetime.now().isoformat()
        }
        employees['EMP006'] = new_employee
        save_employees(employees)
        print("   ✅ 添加了测试员工EMP006")
        
        with app.test_client() as client:
            # 测试新员工登录
            response = client.post('/login', data={
                'employee_id': 'EMP006',
                'password': 'test123'
            }, follow_redirects=False)
            
            print(f"   登录状态码: {response.status_code}")
            
            if response.status_code == 302:
                location = response.headers.get('Location', '')
                print(f"   重定向到: {location}")
                
                if 'dashboard' in location:
                    print("   ✅ 新员工登录成功，重定向到仪表盘")
                    
                    # 验证session
                    with client.session_transaction() as sess:
                        print(f"   Session: {sess}")
                        if sess.get('employee_id') == 'EMP006':
                            print("   ✅ Session设置正确")
                            return True
                        else:
                            print("   ❌ Session设置错误")
                            return False
                else:
                    print("   ❌ 重定向错误")
                    return False
            else:
                print("   ❌ 登录失败")
                return False
    except Exception as e:
        print(f"   ❌ 新员工登录测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("="*80)
    print("👥 员工管理功能测试")
    print("="*80)
    
    tests = [
        ("模块导入", test_import),
        ("数据初始化", test_data_init),
        ("生成员工ID", test_generate_employee_id),
        ("新增员工", test_add_employee),
        ("查看员工列表", test_view_employee_list),
        ("编辑员工", test_edit_employee),
        ("删除员工", test_delete_employee),
        ("新员工登录", test_new_employee_login),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*80}")
        print(f"测试: {test_name}")
        print('='*80)
        
        if test_func():
            passed += 1
            print(f"\n✅ {test_name} - 通过")
        else:
            print(f"\n❌ {test_name} - 失败")
    
    print(f"\n{'='*80}")
    print(f"测试结果: {passed}/{total} 通过")
    print('='*80)
    
    if passed == total:
        print("\n🎉 所有测试通过！员工管理功能开发完成！")
        return True
    else:
        print(f"\n⚠️  {total - passed} 个测试失败，请检查问题")
        return False

if __name__ == '__main__':
    main()
