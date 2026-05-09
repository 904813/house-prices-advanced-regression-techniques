#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
快速验证脚本 - 检查项目完整性（无需pandas等库）
"""

import os
import csv

def format_size(bytes):
    """将字节转换为可读的大小"""
    for unit in ['B', 'KB', 'MB']:
        if bytes < 1024.0:
            return f"{bytes:.1f}{unit}"
        bytes /= 1024.0
    return f"{bytes:.1f}GB"

def main():
    print("\n" + "="*80)
    print("📊 Ames 房价预测项目 - 快速验证")
    print("="*80)
    
    # 检查关键文件
    files_to_check = [
        ('train.csv', '数据'),
        ('test.csv', '数据'),
        ('sample_submission.csv', '数据'),
        ('data_description.txt', '文档'),
        ('run_analysis.py', '脚本'),
        ('House_Price_Prediction.ipynb', '笔记本'),
        ('README.md', '文档'),
        ('QUICKSTART.md', '文档'),
        ('requirements.txt', '配置'),
    ]
    
    print("\n✅ 文件检查:")
    all_exist = True
    total_size = 0
    
    for filename, ftype in files_to_check:
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            total_size += size
            print(f"  ✓ {filename:35} ({ftype:6}) {format_size(size):>10}")
        else:
            print(f"  ✗ {filename:35} (缺失)")
            all_exist = False
    
    print(f"\n总大小: {format_size(total_size)}")
    
    # 检查CSV文件内容
    print("\n📈 CSV 文件检查:")
    
    try:
        with open('train.csv', 'r', encoding='utf-8') as f:
            train_lines = sum(1 for _ in f)
        with open('train.csv', 'r', encoding='utf-8') as f:
            first_line = f.readline()
            col_count = len(first_line.strip().split(','))
        print(f"  ✓ train.csv:")
        print(f"    - 总行数: {train_lines}")
        print(f"    - 数据行: {train_lines - 1}")
        print(f"    - 列数: {col_count}")
    except Exception as e:
        print(f"  ✗ train.csv: {e}")
    
    try:
        with open('test.csv', 'r', encoding='utf-8') as f:
            test_lines = sum(1 for _ in f)
        with open('test.csv', 'r', encoding='utf-8') as f:
            first_line = f.readline()
            col_count = len(first_line.strip().split(','))
        print(f"  ✓ test.csv:")
        print(f"    - 总行数: {test_lines}")
        print(f"    - 数据行: {test_lines - 1}")
        print(f"    - 列数: {col_count}")
    except Exception as e:
        print(f"  ✗ test.csv: {e}")
    
    # 最终报告
    print("\n" + "="*80)
    if all_exist:
        print("✅ 所有文件都已完成！项目可以开始运行。")
        print("\n快速开始:")
        print("  1. pip install -r requirements.txt")
        print("  2. python run_analysis.py")
        print("\n或使用 Jupyter:")
        print("  jupyter notebook House_Price_Prediction.ipynb")
    else:
        print("⚠️  某些文件缺失！请检查。")
    
    print("="*80 + "\n")

if __name__ == '__main__':
    main()
