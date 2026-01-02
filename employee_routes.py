#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
员工管理路由模块
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
import json
import os
from datetime import datetime
import uuid

# 创建蓝图
employee_bp = Blueprint('employee', __name__)

# 数据文件路径
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
EMPLOYEES_FILE = os.path.join(DATA_DIR, 'employees.json')

def load_employees():
    """加载员工数据"""
    if not os.path.exists(EMPLOYEES_FILE):
        return {}
    
    with open(EMPLOYEES_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_employees(employees):
    """保存员工数据"""
    with open(EMPLOYEES_FILE, 'w', encoding='utf-8') as f:
        json.dump(employees, f, ensure_ascii=False, indent=2)

def generate_employee_id():
    """生成新的员工ID"""
    employees = load_employees()
    max_num = 0
    for emp_id in employees.keys():
        if emp_id.startswith('EMP'):
            try:
                num = int(emp_id[3:])
                max_num = max(max_num, num)
            except:
                pass
    
    return f"EMP{max_num + 1:03d}"

@employee_bp.route('/employee_management')
def employee_management():
    """员工管理页面"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        flash('您没有权限访问此页面', 'error')
        return redirect(url_for('login'))
    
    employees = load_employees()
    
    # 统计信息
    total_employees = len([e for e in employees.values() if e['role'] in ['employee', 'admin']])
    total_branches = len(set([e['branch'] for e in employees.values()]))
    active_employees = total_employees  # 简化为所有员工都是活跃的
    admin_count = len([e for e in employees.values() if e['role'] == 'admin'])
    
    # 转换为列表并按创建时间排序
    employee_list = list(employees.values())
    employee_list.sort(key=lambda x: x.get('created_at', ''), reverse=True)
    
    return render_template('employee_management.html',
                         employees=employee_list,
                         total_employees=total_employees,
                         total_branches=total_branches,
                         active_employees=active_employees,
                         admin_count=admin_count)

@employee_bp.route('/add_employee', methods=['GET', 'POST'])
def add_employee():
    """新增员工"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        flash('您没有权限访问此页面', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        # 获取表单数据
        employee_id = request.form.get('employee_id', '').strip()
        name = request.form.get('name', '').strip()
        branch = request.form.get('branch', '').strip()
        position = request.form.get('position', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        role = request.form.get('role', 'employee').strip()
        
        # 验证必填字段
        if not all([employee_id, name, branch, position, password, role]):
            flash('请填写所有必填字段', 'error')
            return redirect(url_for('add_employee'))
        
        # 验证密码
        if password != confirm_password:
            flash('两次输入的密码不一致', 'error')
            return redirect(url_for('add_employee'))
        
        if len(password) < 6:
            flash('密码长度至少6位', 'error')
            return redirect(url_for('add_employee'))
        
        # 检查员工ID是否已存在
        employees = load_employees()
        if employee_id in employees:
            flash(f'员工ID {employee_id} 已存在，请使用其他ID', 'error')
            return redirect(url_for('add_employee'))
        
        # 创建新员工
        new_employee = {
            'id': employee_id,
            'name': name,
            'branch': branch,
            'position': position,
            'password': password,
            'role': role,
            'created_at': datetime.now().isoformat()
        }
        
        # 保存
        employees[employee_id] = new_employee
        save_employees(employees)
        
        flash(f'员工 {name} ({employee_id}) 添加成功！', 'success')
        return redirect(url_for('employee.employee_management'))
    
    return render_template('add_employee.html')

@employee_bp.route('/edit_employee/<employee_id>', methods=['GET', 'POST'])
def edit_employee(employee_id):
    """编辑员工"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        flash('您没有权限访问此页面', 'error')
        return redirect(url_for('login'))
    
    employees = load_employees()
    
    if employee_id not in employees:
        flash('员工不存在', 'error')
        return redirect(url_for('employee.employee_management'))
    
    employee = employees[employee_id]
    
    # 管理员不能修改自己的角色
    if session['employee_id'] == employee_id and request.method == 'POST':
        role = request.form.get('role', '')
        if role != 'admin':
            flash('不能修改自己的角色', 'error')
            return redirect(url_for('employee.edit_employee', employee_id=employee_id))
    
    if request.method == 'POST':
        # 获取表单数据
        name = request.form.get('name', '').strip()
        branch = request.form.get('branch', '').strip()
        position = request.form.get('position', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        role = request.form.get('role', 'employee').strip()
        
        # 验证必填字段
        if not all([name, branch, position, role]):
            flash('请填写所有必填字段', 'error')
            return redirect(url_for('employee.edit_employee', employee_id=employee_id))
        
        # 验证密码（如果填写了新密码）
        if password:
            if password != confirm_password:
                flash('两次输入的密码不一致', 'error')
                return redirect(url_for('employee.edit_employee', employee_id=employee_id))
            if len(password) < 6:
                flash('密码长度至少6位', 'error')
                return redirect(url_for('employee.edit_employee', employee_id=employee_id))
            # 更新密码
            employee['password'] = password
        
        # 更新员工信息
        employee['name'] = name
        employee['branch'] = branch
        employee['position'] = position
        employee['role'] = role
        
        # 保存
        save_employees(employees)
        
        flash(f'员工 {name} ({employee_id}) 修改成功！', 'success')
        return redirect(url_for('employee.employee_management'))
    
    return render_template('edit_employee.html', employee=employee)

@employee_bp.route('/delete_employee', methods=['POST'])
def delete_employee():
    """删除员工"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        flash('您没有权限执行此操作', 'error')
        return redirect(url_for('login'))
    
    employee_id = request.form.get('employee_id', '').strip()
    
    if not employee_id:
        flash('员工ID不能为空', 'error')
        return redirect(url_for('employee.employee_management'))
    
    employees = load_employees()
    
    if employee_id not in employees:
        flash('员工不存在', 'error')
        return redirect(url_for('employee.employee_management'))
    
    employee = employees[employee_id]
    
    # 不能删除自己
    if session['employee_id'] == employee_id:
        flash('不能删除自己的账号', 'error')
        return redirect(url_for('employee.employee_management'))
    
    # 不能删除其他管理员
    if employee['role'] == 'admin':
        flash('不能删除管理员账号', 'error')
        return redirect(url_for('employee.employee_management'))
    
    # 删除员工
    del employees[employee_id]
    save_employees(employees)
    
    flash("员工 {} ({}) 删除成功！".format(employee['name'], employee_id), 'success')
    return redirect(url_for('employee.employee_management'))
