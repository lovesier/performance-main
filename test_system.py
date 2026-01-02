#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
银行厅堂营销业绩积分管理系统 - 系统测试脚本
"""

import os
import sys
import json
import subprocess
import time

def test_import():
    """测试导入"""
    print("1. 测试模块导入...")
    try:
        # 确保在正确目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(current_dir)
        
        # 测试Flask导入
        import flask
        print(f"   ✅ Flask {flask.__version__} 导入成功")
        
        # 测试app导入
        sys.path.insert(0, current_dir)
        from app import app, init_data
        print("   ✅ app模块导入成功")
        
        return True
    except Exception as e:
        print(f"   ❌ 导入失败: {e}")
        return False

def test_data_init():
    """测试数据初始化"""
    print("\n2. 测试数据初始化...")
    try:
        # 导入app模块
        from app import init_data
        
        # 执行初始化
        init_data()
        print("   ✅ 数据初始化成功")
        
        # 检查文件
        data_dir = os.path.join(os.path.dirname(__file__), 'data')
        files = os.listdir(data_dir)
        print(f"   ✅ 数据目录文件: {files}")
        
        # 验证员工数据
        employees_file = os.path.join(data_dir, 'employees.json')
        if os.path.exists(employees_file):
            with open(employees_file, 'r', encoding='utf-8') as f:
                employees = json.load(f)
                print(f"   ✅ 员工数据: {len(employees)}个账号")
                for emp_id, emp in employees.items():
                    print(f"      • {emp['name']} ({emp_id}) - {emp['role']}")
        
        return True
    except Exception as e:
        print(f"   ❌ 数据初始化失败: {e}")
        return False

def test_app_creation():
    """测试Flask应用创建"""
    print("\n3. 测试Flask应用创建...")
    try:
        from app import app
        
        # 检查应用配置
        print(f"   ✅ Flask应用创建成功")
        print(f"   ✅ 应用名称: {app.name}")
        print(f"   ✅ 调试模式: {app.debug}")
        
        # 检查路由
        routes = list(app.url_map._rules)
        print(f"   ✅ 路由数量: {len(routes)}")
        
        return True
    except Exception as e:
        print(f"   ❌ Flask应用创建失败: {e}")
        return False

def test_port_availability(port=5000):
    """测试端口是否可用"""
    print(f"\n4. 测试端口{port}可用性...")
    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        
        if result == 0:
            print(f"   ⚠️  端口{port}已被占用")
            return False
        else:
            print(f"   ✅ 端口{port}可用")
            return True
    except Exception as e:
        print(f"   ❌ 端口测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("="*80)
    print("🏦 银行厅堂营销业绩积分管理系统 - 系统测试")
    print("="*80)
    print()
    
    # 测试1：导入
    test1 = test_import()
    
    # 测试2：数据初始化
    test2 = test_data_init()
    
    # 测试3：应用创建
    test3 = test_app_creation()
    
    # 测试4：端口可用性
    test4 = test_port_availability()
    
    print("\n" + "="*80)
    print("测试结果总结")
    print("="*80)
    
    if all([test1, test2, test3, test4]):
        print("\n✅ 所有测试通过！系统可以正常启动和使用。")
        print("\n下一步：")
        print("   1. 启动系统: python run.py")
        print("   2. 访问: http://localhost:5000")
        print("   3. 登录测试: EMP001 / 123456")
    elif all([test1, test2, test3]):
        print("\n✅ 核心功能正常，端口被占用。")
        print("\n解决：")
        print("   1. 关闭占用5000端口的程序")
        print("   2. 或修改run.py中的端口号")
        print("   3. 然后重新启动")
    else:
        print("\n❌ 测试未完全通过，请检查错误信息。")
        print("\n常见问题：")
        print("   1. Flask未安装: pip install flask")
        print("   2. 目录错误: 确保在web_app目录下")
        print("   3. 权限问题: 检查文件和目录权限")
    
    print("\n" + "="*80)

if __name__ == '__main__':
    main()
