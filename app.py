#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
银行厅堂营销业绩积分管理系统 - Web应用
作者：AI助手
日期：2026-01-01
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
import json
import os
from datetime import datetime, timedelta
from collections import defaultdict
import uuid

# 导入员工管理蓝图
from employee_routes import employee_bp

app = Flask(__name__)
app.secret_key = 'bank_performance_system_2026'  # 请更改为安全的密钥

# ==================== 数据文件路径 ====================
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
EMPLOYEES_FILE = os.path.join(DATA_DIR, 'employees.json')
PERFORMANCE_FILE = os.path.join(DATA_DIR, 'performance.json')
SETTINGS_FILE = os.path.join(DATA_DIR, 'settings.json')
TASKS_FILE = os.path.join(DATA_DIR, 'tasks.json')

# ==================== 积分权重配置 ====================
POINTS_CONFIG = {
    'deposit': 3,              # 存款（分/万元）
    'low_cost_deposit': 5,     # 低成本存款（分/万元）
    'wealth_management': 3,    # 理财（分/万元）
    'insurance': 5,            # 保险（分/万元）
    'precious_metal': 3,       # 贵金属（分/万元）
    'phone_call': 1,           # 电访（分/户）
    'wechat': 1,               # 企业微信（分/户）
    'micro_salon': 3,          # 微沙龙（分/场）
    'theme_activity': 20,      # 主题活动（分/场）
    'third_party_card': 1,     # 三方绑卡（分/户）
    'social_security_card': 5, # 社保卡（分/户）
    'ss_card_upgrade': 2,      # 社保卡二代换三代（分/户）
    'credit_card': 3           # 信用卡（分/户）
}

# ==================== 初始化数据 ====================
def init_data():
    """初始化系统数据"""
    # 如果员工数据不存在，创建初始数据
    if not os.path.exists(EMPLOYEES_FILE):
        employees = {
            "EMP001": {
                "id": "EMP001",
                "name": "郑思琦",
                "branch": "营业部",
                "position": "客户经理",
                "password": "123456",
                "role": "employee",
                "created_at": datetime.now().isoformat()
            },
            "EMP002": {
                "id": "EMP002",
                "name": "叶文静",
                "branch": "营业部",
                "position": "客户经理",
                "password": "123456",
                "role": "employee",
                "created_at": datetime.now().isoformat()
            },
            "EMP003": {
                "id": "EMP003",
                "name": "李岩英",
                "branch": "营业部",
                "position": "服务经理",
                "password": "123456",
                "role": "employee",
                "created_at": datetime.now().isoformat()
            },
            "EMP000": {
                "id": "EMP000",
                "name": "管理员",
                "branch": "支行",
                "position": "管理员",
                "password": "admin123",
                "role": "admin",
                "created_at": datetime.now().isoformat()
            }
        }
        save_employees(employees)
    
    # 如果业绩数据不存在，创建空文件
    if not os.path.exists(PERFORMANCE_FILE):
        save_performance({})
    
    # 如果设置文件不存在，创建初始设置
    if not os.path.exists(SETTINGS_FILE):
        settings = {
            "system_name": "银行厅堂营销业绩积分管理系统",
            "version": "1.0.0",
            "points_config": POINTS_CONFIG,
            "created_at": datetime.now().isoformat()
        }
        save_settings(settings)

# ==================== 数据读写函数 ====================
def load_employees():
    """加载员工数据"""
    with open(EMPLOYEES_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_employees(employees):
    """保存员工数据"""
    with open(EMPLOYEES_FILE, 'w', encoding='utf-8') as f:
        json.dump(employees, f, ensure_ascii=False, indent=2)

def load_performance():
    """加载业绩数据"""
    with open(PERFORMANCE_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_performance(performance):
    """保存业绩数据"""
    with open(PERFORMANCE_FILE, 'w', encoding='utf-8') as f:
        json.dump(performance, f, ensure_ascii=False, indent=2)

def load_tasks():
    """加载任务目标数据"""
    if not os.path.exists(TASKS_FILE):
        return {}
    with open(TASKS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_tasks(tasks):
    """保存任务目标数据"""
    with open(TASKS_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def load_settings():
    """加载设置"""
    with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_settings(settings):
    """保存设置"""
    with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
        json.dump(settings, f, ensure_ascii=False, indent=2)

# ==================== 积分计算函数 ====================
def calculate_points(performance):
    """计算积分"""
    points = 0
    points += performance.get('deposit', 0) * POINTS_CONFIG['deposit']
    points += performance.get('low_cost_deposit', 0) * POINTS_CONFIG['low_cost_deposit']
    points += performance.get('wealth_management', 0) * POINTS_CONFIG['wealth_management']
    points += performance.get('insurance', 0) * POINTS_CONFIG['insurance']
    points += performance.get('precious_metal', 0) * POINTS_CONFIG['precious_metal']
    points += performance.get('phone_call', 0) * POINTS_CONFIG['phone_call']
    points += performance.get('wechat', 0) * POINTS_CONFIG['wechat']
    points += performance.get('micro_salon', 0) * POINTS_CONFIG['micro_salon']
    points += performance.get('theme_activity', 0) * POINTS_CONFIG['theme_activity']
    points += performance.get('third_party_card', 0) * POINTS_CONFIG['third_party_card']
    points += performance.get('social_security_card', 0) * POINTS_CONFIG['social_security_card']
    points += performance.get('ss_card_upgrade', 0) * POINTS_CONFIG['ss_card_upgrade']
    points += performance.get('credit_card', 0) * POINTS_CONFIG['credit_card']
    return int(points)

# ==================== 排名计算函数 ====================
def calculate_rankings_by_period(period_type, period_value):
    """计算指定周期的排名"""
    employees = load_employees()
    performance = load_performance()
    
    # 计算该周期内员工的积分
    employee_points = defaultdict(int)
    
    for key, record in performance.items():
        record_date = record['date']  # 格式：20260102
        
        # 判断记录是否属于指定周期
        is_in_period = False
        
        if period_type == 'day':
            # 日榜单：匹配具体日期
            is_in_period = (record_date == period_value)
        
        elif period_type == 'week':
            # 周榜单：匹配年第几周
            record_datetime = datetime.strptime(record_date, '%Y%m%d')
            record_week = record_datetime.strftime('%Y%W')
            is_in_period = (record_week == period_value)
        
        elif period_type == 'month':
            # 月榜单：匹配年月
            is_in_period = (record_date[:6] == period_value)
        
        elif period_type == 'quarter':
            # 季度榜单：匹配年季度
            record_datetime = datetime.strptime(record_date, '%Y%m%d')
            record_quarter = f"{record_datetime.year}Q{(record_datetime.month-1)//3+1}"
            is_in_period = (record_quarter == period_value)
        
        if is_in_period:
            employee_id = record['employee_id']
            employee_points[employee_id] += record['points']
    
    # 分序列排名
    teller_ranking = []
    manager_ranking = []
    
    for emp_id, points in employee_points.items():
        if emp_id in employees:
            emp_data = employees[emp_id]
            emp_info = {
                'id': emp_id,
                'name': emp_data['name'],
                'branch': emp_data['branch'],
                'position': emp_data['position'],
                'points': points
            }
            
            # 根据职位分配到不同序列
            if emp_data['position'] == '柜员':
                teller_ranking.append(emp_info)
            elif emp_data['position'] in ['大堂经理', '财富经理']:
                manager_ranking.append(emp_info)
    
    # 按积分排序
    teller_ranking.sort(key=lambda x: x['points'], reverse=True)
    manager_ranking.sort(key=lambda x: x['points'], reverse=True)
    
    return {
        'teller': teller_ranking,
        'manager': manager_ranking
    }

def calculate_all_rankings():
    """计算所有周期的排名"""
    now = datetime.now()
    
    periods = {
        'day': now.strftime('%Y%m%d'),
        'week': now.strftime('%Y%W'),
        'month': now.strftime('%Y%m'),
        'quarter': f"{now.year}Q{(now.month-1)//3+1}"
    }
    
    rankings = {}
    
    for period_type in ['day', 'week', 'month', 'quarter']:
        period_value = periods[period_type]
        rankings[period_type] = calculate_rankings_by_period(period_type, period_value)
    
    return rankings

def calculate_rankings():
    """计算排名 - 兼容原有函数，返回月榜单"""
    now = datetime.now()
    current_month = now.strftime('%Y%m')
    return calculate_rankings_by_period('month', current_month)

# ==================== 路由定义 ====================
@app.route('/')
def index():
    """首页"""
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """登录页面"""
    if request.method == 'POST':
        employee_id = request.form.get('employee_id')
        password = request.form.get('password')
        
        employees = load_employees()
        
        # 验证登录
        from werkzeug.security import check_password_hash
        for emp_id, emp_data in employees.items():
            if emp_id == employee_id and check_password_hash(emp_data['password'], password):
                session['employee_id'] = emp_id
                session['employee_name'] = emp_data['name']
                session['branch'] = emp_data['branch']
                session['role'] = emp_data['role']
                
                # 根据角色跳转到不同页面
                if emp_data['role'] == 'admin':
                    return redirect(url_for('admin_dashboard'))
                else:
                    return redirect(url_for('dashboard'))
        
        flash('员工ID或密码错误！', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """退出登录"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    """员工仪表盘"""
    if 'employee_id' not in session:
        return redirect(url_for('login'))
    
    # 获取今日业绩
    today = datetime.now().strftime('%Y%m%d')
    employee_id = session['employee_id']
    performance = load_performance()
    
    today_key = f"{employee_id}_{today}"
    today_performance = performance.get(today_key, {})
    
    # 获取累计积分（所有日期的总积分）
    monthly_points = 0
    for key, record in performance.items():
        if key.startswith(employee_id):
            monthly_points += record.get('points', 0)
    
    # 获取排名
    personal_ranking, _ = calculate_rankings()
    rank = None
    
    # 在当前员工所属序列中查找排名
    employees = load_employees()
    current_employee = employees.get(employee_id)
    if current_employee:
        position = current_employee['position']
        if position == '柜员':
            # 在柜员序列中查找排名
            for i, emp in enumerate(personal_ranking['teller']):
                if emp['id'] == employee_id:
                    rank = i + 1
                    break
        elif position in ['大堂经理', '财富经理']:
            # 在大堂经理和财富经理序列中查找排名
            for i, emp in enumerate(personal_ranking['manager']):
                if emp['id'] == employee_id:
                    rank = i + 1
                    break
    
    return render_template('dashboard.html', 
                         today_performance=today_performance,
                         monthly_points=monthly_points,
                         rank=rank)

@app.route('/submit_performance', methods=['GET', 'POST'])
def submit_performance():
    """业绩填报"""
    if 'employee_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        # 获取表单数据
        performance_data = {
            'employee_id': session['employee_id'],
            'date': datetime.now().strftime('%Y%m%d'),
            'deposit': float(request.form.get('deposit', 0)),
            'low_cost_deposit': float(request.form.get('low_cost_deposit', 0)),
            'wealth_management': float(request.form.get('wealth_management', 0)),
            'insurance': float(request.form.get('insurance', 0)),
            'precious_metal': float(request.form.get('precious_metal', 0)),
            'phone_call': int(request.form.get('phone_call', 0)),
            'wechat': int(request.form.get('wechat', 0)),
            'micro_salon': int(request.form.get('micro_salon', 0)),
            'theme_activity': int(request.form.get('theme_activity', 0)),
            'third_party_card': int(request.form.get('third_party_card', 0)),
            'social_security_card': int(request.form.get('social_security_card', 0)),
            'ss_card_upgrade': int(request.form.get('ss_card_upgrade', 0)),
            'credit_card': int(request.form.get('credit_card', 0)),
            'submitted_at': datetime.now().isoformat()
        }
        
        # 计算积分
        performance_data['points'] = calculate_points(performance_data)
        
        # 保存数据
        performance = load_performance()
        key = f"{session['employee_id']}_{performance_data['date']}"
        performance[key] = performance_data
        save_performance(performance)
        
        # 更新任务完成率
        tasks = load_tasks()
        employee_id = session['employee_id']
        
        if 'employees' in tasks and employee_id in tasks['employees']:
            emp_tasks = tasks['employees'][employee_id]
            
            # 映射业绩指标到任务指标
            indicator_mapping = {
                'deposit': '存款',
                'low_cost_deposit': '低成本存款',
                'wealth_management': '理财',
                'insurance': '保险',
                'precious_metal': '贵金属',
                'phone_call': '电访',
                'wechat': '企业微信',
                'micro_salon': '微沙龙',
                'theme_activity': '主题活动',
                'third_party_card': '三方绑卡',
                'social_security_card': '社保卡',
                'ss_card_upgrade': '社保卡二代换三代',
                'credit_card': '信用卡'
            }
            
            # 更新每个指标的已完成数量
            for perf_key, task_key in indicator_mapping.items():
                if task_key in emp_tasks.get('tasks', {}):
                    # 累加当日业绩到已完成
                    emp_tasks['tasks'][task_key]['已完成'] += performance_data.get(perf_key, 0)
                    
                    # 累加到月已完成和周已完成
                    emp_tasks['tasks'][task_key]['月已完成'] += performance_data.get(perf_key, 0)
                    emp_tasks['tasks'][task_key]['周已完成'] += performance_data.get(perf_key, 0)
                    
                    # 重新计算完成率
                    total = emp_tasks['tasks'][task_key].get('总任务', 1)
                    completed = emp_tasks['tasks'][task_key]['已完成']
                    emp_tasks['tasks'][task_key]['完成率'] = round((completed / total * 100), 2)
                    
                    # 重新计算月完成率和周完成率
                    monthly_total = emp_tasks['tasks'][task_key].get('月目标', 1)
                    monthly_completed = emp_tasks['tasks'][task_key]['月已完成']
                    emp_tasks['tasks'][task_key]['月完成率'] = round((monthly_completed / monthly_total * 100), 2)
                    
                    weekly_total = emp_tasks['tasks'][task_key].get('周目标', 1)
                    weekly_completed = emp_tasks['tasks'][task_key]['周已完成']
                    emp_tasks['tasks'][task_key]['周完成率'] = round((weekly_completed / weekly_total * 100), 2)
            
            save_tasks(tasks)
        
        flash(f'业绩提交成功！当日积分：{performance_data["points"]}分', 'success')
        return redirect(url_for('submit_performance'))
    
    return render_template('submit_performance.html')

@app.route('/ranking')
def ranking():
    """排名页面 - 支持多周期榜单"""
    if 'employee_id' not in session:
        return redirect(url_for('login'))
    
    # 获取榜单类型参数（day, week, month, quarter），默认为月榜单
    period_type = request.args.get('period', 'month')
    
    # 计算所有榜单
    all_rankings = calculate_all_rankings()
    
    # 获取指定周期的榜单
    if period_type in all_rankings:
        personal_ranking = all_rankings[period_type]
    else:
        personal_ranking = {'teller': [], 'manager': []}
    
    # 计算网点排名（基于当前周期）
    employees = load_employees()
    performance = load_performance()
    
    now = datetime.now()
    if period_type == 'day':
        period_value = now.strftime('%Y%m%d')
    elif period_type == 'week':
        period_value = now.strftime('%Y%W')
    elif period_type == 'month':
        period_value = now.strftime('%Y%m')
    elif period_type == 'quarter':
        period_value = f"{now.year}Q{(now.month-1)//3+1}"
    else:
        period_value = now.strftime('%Y%m')
    
    # 计算网点排名
    branch_points = defaultdict(int)
    for key, record in performance.items():
        record_date = record['date']
        
        # 判断记录是否属于指定周期
        is_in_period = False
        if period_type == 'day':
            is_in_period = (record_date == period_value)
        elif period_type == 'week':
            record_datetime = datetime.strptime(record_date, '%Y%m%d')
            record_week = record_datetime.strftime('%Y%W')
            is_in_period = (record_week == period_value)
        elif period_type == 'month':
            is_in_period = (record_date[:6] == period_value)
        elif period_type == 'quarter':
            record_datetime = datetime.strptime(record_date, '%Y%m%d')
            record_quarter = f"{record_datetime.year}Q{(record_datetime.month-1)//3+1}"
            is_in_period = (record_quarter == period_value)
        
        if is_in_period:
            employee_id = record['employee_id']
            if employee_id in employees:
                branch = employees[employee_id]['branch']
                branch_points[branch] += record['points']
    
    branch_ranking = []
    for branch, points in branch_points.items():
        branch_ranking.append({
            'branch': branch,
            'points': points
        })
    
    branch_ranking.sort(key=lambda x: x['points'], reverse=True)
    
    return render_template('ranking.html', 
                         personal_ranking=personal_ranking,
                         branch_ranking=branch_ranking,
                         period_type=period_type,
                         all_rankings=all_rankings)

@app.route('/personal')
def personal():
    """个人中心"""
    if 'employee_id' not in session:
        return redirect(url_for('login'))
    
    employee_id = session['employee_id']
    performance = load_performance()
    
    # 获取最近30天的数据
    end_date = datetime.now()
    start_date = end_date - timedelta(days=29)
    
    history_data = []
    current_date = start_date
    while current_date <= end_date:
        date_str = current_date.strftime('%Y%m%d')
        key = f"{employee_id}_{date_str}"
        record = performance.get(key, {})
        history_data.append({
            'date': date_str,
            'data': record
        })
        current_date += timedelta(days=1)
    
    # 计算月度累计
    monthly_total = defaultdict(float)
    current_month = datetime.now().strftime('%Y%m')
    for key, record in performance.items():
        if key.startswith(employee_id) and current_month in key:
            for field in ['deposit', 'low_cost_deposit', 'wealth_management', 
                         'insurance', 'precious_metal', 'phone_call', 'wechat',
                         'micro_salon', 'theme_activity', 'third_party_card',
                         'social_security_card', 'ss_card_upgrade', 'credit_card']:
                monthly_total[field] += record.get(field, 0)
    
    monthly_points = sum(record.get('points', 0) for key, record in performance.items() 
                          if key.startswith(employee_id) and current_month in key)
    
    return render_template('personal.html', 
                         history_data=history_data,
                         monthly_total=monthly_total,
                         monthly_points=monthly_points)

@app.route('/admin/dashboard')
def admin_dashboard():
    """管理后台"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    employees = load_employees()
    performance = load_performance()
    
    # 统计数据
    total_employees = len([e for e in employees.values() if e['role'] in ['employee', 'admin']])
    total_branches = len(set([e['branch'] for e in employees.values()]))
    total_records = len(performance)
    
    # 今日数据
    today = datetime.now().strftime('%Y%m%d')
    today_records = [r for k, r in performance.items() if k.endswith(f'_{today}')]
    today_points = sum(r.get('points', 0) for r in today_records)
    
    return render_template('admin_dashboard.html',
                         total_employees=total_employees,
                         total_branches=total_branches,
                         total_records=total_records,
                         today_points=today_points)

@app.route('/api/performance/<employee_id>/<date>', methods=['GET'])
def get_performance(employee_id, date):
    """获取指定员工的指定日期业绩（API）"""
    performance = load_performance()
    key = f"{employee_id}_{date}"
    return jsonify(performance.get(key, {}))

@app.route('/tasks')
def tasks_overview():
    """任务目标总览"""
    if 'employee_id' not in session:
        return redirect(url_for('login'))
    
    tasks = load_tasks()
    employees = load_employees()
    
    # 获取当前员工的任务
    employee_id = session['employee_id']
    employee_tasks = tasks.get('employees', {}).get(employee_id, {})
    
    # 计算任务完成率
    for indicator, task_info in employee_tasks.get('tasks', {}).items():
        completed = task_info.get('已完成', 0)
        total = task_info.get('总任务', 1)
        task_info['完成率'] = round((completed / total * 100), 2) if total > 0 else 0
    
    return render_template('tasks_overview.html',
                         employee=employees.get(employee_id, {}),
                         tasks=employee_tasks)

@app.route('/admin/tasks')
def admin_tasks():
    """管理后台 - 任务目标管理"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    tasks = load_tasks()
    employees = load_employees()
    
    # 计算所有员工的任务完成情况
    summary = {}
    for emp_id, emp_tasks in tasks.get('employees', {}).items():
        emp_info = employees.get(emp_id, {})
        summary[emp_id] = {
            'name': emp_info.get('name', '未知'),
            'branch': emp_info.get('branch', '未知'),
            'position': emp_info.get('position', '未知'),
            'indicators': {},  # 各指标完成情况
            '综合完成率': 0,
            '加权完成率': 0
        }
        
        # 定义指标权重（基于积分权重）
        weights = {
            '存款': 3,
            '低成本存款': 5,
            '理财': 3,
            '保险': 5,
            '贵金属': 3,
            '电访': 1,
            '企业微信': 1,
            '微沙龙': 3,
            '主题活动': 20,
            '三方绑卡': 1,
            '社保卡': 5,
            '社保卡二代换三代': 2,
            '信用卡': 3
        }
        
        total_weight = 0
        weighted_completion = 0
        
        for indicator, task_info in emp_tasks.get('tasks', {}).items():
            total_task = task_info.get('总任务', 0)
            completed = task_info.get('已完成', 0)
            weight = weights.get(indicator, 1)
            
            # 计算该指标的完成率
            if total_task > 0:
                completion_rate = (completed / total_task) * 100
            else:
                completion_rate = 0
            
            # 记录各指标完成情况
            summary[emp_id]['indicators'][indicator] = {
                '总任务': total_task,
                '已完成': completed,
                '完成率': round(completion_rate, 2)
            }
            
            # 计算加权完成率
            total_weight += weight
            weighted_completion += completion_rate * weight
        
        # 计算综合完成率（简单平均）
        indicator_count = len(summary[emp_id]['indicators'])
        if indicator_count > 0:
            summary[emp_id]['综合完成率'] = round(
                sum(ind['完成率'] for ind in summary[emp_id]['indicators'].values()) / indicator_count, 2
            )
        
        # 计算加权完成率
        if total_weight > 0:
            summary[emp_id]['加权完成率'] = round(weighted_completion / total_weight, 2)
    
    return render_template('admin_tasks.html',
                         summary=summary,
                         employees=employees)

@app.route('/admin/tasks/<employee_id>')
def admin_employee_tasks(employee_id):
    """管理后台 - 查看员工详细任务"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    tasks = load_tasks()
    employees = load_employees()
    
    employee_tasks = tasks.get('employees', {}).get(employee_id, {})
    employee = employees.get(employee_id, {})
    
    # 计算每个任务的完成率
    for indicator, task_info in employee_tasks.get('tasks', {}).items():
        completed = task_info.get('已完成', 0)
        total = task_info.get('总任务', 1)
        task_info['完成率'] = round((completed / total * 100), 2) if total > 0 else 0
    
    return render_template('admin_employee_tasks.html',
                         employee=employee,
                         tasks=employee_tasks)

@app.route('/admin/tasks/set', methods=['GET', 'POST'])
def admin_set_tasks():
    """管理后台 - 设置任务目标"""
    if 'employee_id' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    employees = load_employees()
    
    if request.method == 'POST':
        employee_id = request.form.get('employee_id')
        indicator = request.form.get('indicator')
        total_task = float(request.form.get('total_task', 0))
        
        if employee_id and indicator and total_task > 0:
            tasks = load_tasks()
            
            if 'employees' not in tasks:
                tasks['employees'] = {}
            
            if employee_id not in tasks['employees']:
                emp = employees.get(employee_id, {})
                tasks['employees'][employee_id] = {
                    'name': emp.get('name', '未知'),
                    'branch': emp.get('branch', '未知'),
                    'position': emp.get('position', '未知'),
                    'tasks': {}
                }
            
            tasks['employees'][employee_id]['tasks'][indicator] = {
                '总任务': total_task,
                '已完成': 0
            }
            
            save_tasks(tasks)
            flash(f'已为员工 {employee_id} 设置 {indicator} 任务目标：{total_task}', 'success')
        
        return redirect(url_for('admin_set_tasks'))
    
    return render_template('admin_set_tasks.html', employees=employees)

# 注册员工管理蓝图
app.register_blueprint(employee_bp)

# ==================== 主程序 ====================
if __name__ == '__main__':
    init_data()
    print("="*60)
    print("🏦 银行厅堂营销业绩积分管理系统")
    print("="*60)
    print(f"📁 数据目录: {DATA_DIR}")
    print(f"🌐 访问地址: http://localhost:5000")
    print(f"📝 测试账号: EMP001, 密码: 123456")
    print(f"🔧 管理员账号: EMP000, 密码: admin123")
    print("="*60)
    print("⚠️  提示：请确保没有其他程序占用5000端口")
 