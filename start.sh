#!/bin/bash

# 银行厅堂营销业绩积分管理系统 - 启动脚本

echo "========================================"
echo "银行厅堂营销业绩积分管理系统"
echo "========================================"
echo
echo "正在启动系统..."
echo

# 检查Python3
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误：未找到Python3"
    echo "请先安装Python3.6或更高版本"
    exit 1
fi

# 运行应用
python3 run.py
