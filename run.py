#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
银行厅堂营销业绩积分管理系统 - 启动脚本
"""

import os
import sys
import subprocess

def check_python():
    """检查Python版本"""
    if sys.version_info < (3, 6):
        print("❌ 错误：需要Python 3.6或更高版本")
        print(f"当前版本：{sys.version}")
        sys.exit(1)
    print("✅ Python版本检查通过")

def install_requirements():
    """安装依赖包"""
    print("\n📦 安装依赖包...")
    try:
        # 获取当前脚本所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        requirements_path = os.path.join(current_dir, "requirements.txt")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_path])
        print("✅ 依赖包安装完成")
    except subprocess.CalledProcessError:
        print("❌ 依赖包安装失败")
        print("请手动执行：pip install -r requirements.txt")
        sys.exit(1)

def start_server():
    """启动服务器"""
    print("\n🚀 启动Web服务器...")
    print("="*60)
    print("🏦 银行厅堂营销业绩积分管理系统")
    print("="*60)
    print("🌐 访问地址: http://localhost:5000")
    print("📝 员工账号: EMP001, 密码: emp001（员工ID小写）")
    print("🔧 管理员账号: EMP000, 密码: admin123")
    print("="*60)
    print("⚠️  按 Ctrl+C 停止服务器")
    print("="*60)
    
    # 导入并运行应用
    from app import app
    app.run(debug=True, host='0.0.0.0', port=5000)

def main():
    """主函数"""
    print("="*60)
    print("🏦 银行厅堂营销业绩积分管理系统")
    print("="*60)
    
    # 检查Python版本
    check_python()
    
    # 自动安装依赖（不询问）
    print("\n📦 自动安装依赖包...")
    install_requirements()
    
    # 启动服务器
    start_server()

if __name__ == '__main__':
    main()
