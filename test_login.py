#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试登录和仪表盘访问
"""

import sys
import os

# 确保在正确目录
os.chdir('/mnt/okcomputer/output/web_app')
sys.path.insert(0, '.')

from app import app, init_data
from flask import session

# 初始化数据
init_data()

# 测试登录
def test_login():
    with app.test_client() as client:
        # 模拟登录
        response = client.post('/login', data={
            'employee_id': 'EMP001',
            'password': '123456'
        }, follow_redirects=False)
        
        print(f"登录响应状态码: {response.status_code}")
        
        if response.status_code == 302:  # 重定向
            print("✅ 登录成功，正在重定向...")
            
            # 访问仪表盘
            with client.session_transaction() as sess:
                sess['employee_id'] = 'EMP001'
                sess['employee_name'] = '郑思琦'
                sess['branch'] = '营业部'
                sess['role'] = 'employee'
            
            dashboard_response = client.get('/dashboard')
            print(f"仪表盘响应状态码: {dashboard_response.status_code}")
            
            if dashboard_response.status_code == 200:
                print("✅ 仪表盘访问成功")
                # 检查是否包含错误
                if 'UndefinedError' in dashboard_response.get_data(as_text=True):
                    print("❌ 仪表盘包含错误")
                else:
                    print("✅ 仪表盘正常渲染")
            else:
                print(f"❌ 仪表盘访问失败: {dashboard_response.status_code}")
        else:
            print(f"❌ 登录失败: {response.status_code}")

if __name__ == '__main__':
    test_login()
