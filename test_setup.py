#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
项目测试脚本 - 验证基础设置和数据完整性
House Prices Project - Test Script
"""

import os
import sys
import csv

def test_data_files():
    """测试数据文件是否存在"""
    print("=" * 80)
    print("🔍 项目基础检查")
    print("=" * 80)
    
    files_to_check = [
        'train.csv',
        'test.csv',
        'data_description.txt',
        'sample_submission.csv',
        'run_analysis.py',
        'README.md',
        'QUICKSTART.md',
        'requirements.txt'
    ]
    
    print("\n📁 检查项目文件:")
    all_files_exist = True
    for file in files_to_check:
        if os.path.exists(file):
            file_size = os.path.getsize(file)
            print(f"  ✓ {file:30} ({file_size:,} bytes)")
        else:
            print(f"  ✗ {file:30} (缺失)")
            all_files_exist = False
    
    if not all_files_exist:
        print("\n⚠️  某些文件缺失！")
        return False
    
    print("\n✓ 所有必需文件都存在")
    return True

def test_csv_structure():
    """测试CSV文件结构"""
    print("\n📊 检查CSV文件结构:")
    
    try:
        # 检查 train.csv
        with open('train.csv', 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            headers = next(reader)
            train_rows = sum(1 for _ in reader)
        
        print(f"  ✓ train.csv 结构:")
        print(f"    - 列数: {len(headers)}")
        print(f"    - 行数: {train_rows + 1} (包括header)")
        print(f"    - 特征 + 目标: {len(headers)}")
        
        # 检查 test.csv
        with open('test.csv', 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            headers = next(reader)
            test_rows = sum(1 for _ in reader)
        
        print(f"\n  ✓ test.csv 结构:")
        print(f"    - 列数: {len(headers)}")
        print(f"    - 行数: {test_rows + 1} (包括header)")
        print(f"    - 特征: {len(headers)}")
        
        # 检查 sample_submission.csv
        with open('sample_submission.csv', 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            headers = next(reader)
            submission_rows = sum(1 for _ in reader)
        
        print(f"\n  ✓ sample_submission.csv 结构:")
        print(f"    - 列数: {len(headers)}")
        print(f"    - 行数: {submission_rows + 1} (包括header)")
        print(f"    - 列名: {', '.join(headers)}")
        
        return True
    except Exception as e:
        print(f"  ✗ 检查CSV文件时出错: {e}")
        return False

def test_dependencies():
    """测试依赖包是否安装"""
    print("\n📦 检查Python依赖包:")
    
    required_packages = {
        'pandas': '数据处理',
        'numpy': '数值计算',
        'sklearn': 'scikit-learn - 机器学习',
        'matplotlib': '数据可视化',
        'seaborn': '统计可视化'
    }
    
    optional_packages = {
        'xgboost': 'XGBoost - 高性能梯度提升',
        'lightgbm': 'LightGBM - 轻量级梯度提升',
        'jupyter': 'Jupyter笔记本'
    }
    
    all_required_installed = True
    
    print("\n  必需包:")
    for package, description in required_packages.items():
        try:
            __import__(package)
            print(f"    ✓ {package:15} - {description}")
        except ImportError:
            print(f"    ✗ {package:15} - {description} (缺失)")
            all_required_installed = False
    
    print("\n  可选包:")
    for package, description in optional_packages.items():
        try:
            __import__(package)
            print(f"    ✓ {package:15} - {description}")
        except ImportError:
            print(f"    ○ {package:15} - {description} (未安装)")
    
    if not all_required_installed:
        print("\n⚠️  缺少必需包！")
        print("\n  运行以下命令安装:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\n✓ 所有必需包都已安装")
    return True

def test_data_content():
    """测试数据内容（基础检查）"""
    print("\n📈 检查数据内容:")
    
    try:
        import csv
        
        # 检查 train.csv 的前几行
        with open('train.csv', 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            headers = next(reader)
            first_rows = list(reader)[:3]
        
        print(f"  ✓ train.csv 前3行数据:")
        for i, row in enumerate(first_rows, 1):
            print(f"    行{i}: {len(row)}列，首列值={row[0]}")
        
        # 检查是否有 SalePrice 列
        if 'SalePrice' in headers:
            print(f"\n  ✓ 找到目标变量列: SalePrice (位置: {headers.index('SalePrice')})")
        else:
            print(f"\n  ✗ 未找到目标变量列: SalePrice")
            return False
        
        return True
    except Exception as e:
        print(f"  ✗ 检查数据内容时出错: {e}")
        return False

def main():
    """运行所有测试"""
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    results = []
    results.append(("文件检查", test_data_files()))
    results.append(("CSV结构检查", test_csv_structure()))
    results.append(("数据内容检查", test_data_content()))
    results.append(("依赖包检查", test_dependencies()))
    
    # 打印总结
    print("\n" + "=" * 80)
    print("📋 测试总结")
    print("=" * 80)
    
    all_passed = all(result for _, result in results)
    
    for test_name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {status} - {test_name}")
    
    print("\n" + "=" * 80)
    if all_passed:
        print("✅ 所有基础检查都通过！")
        print("\n现在可以运行:")
        print("  python run_analysis.py")
        print("\n或使用Jupyter笔记本:")
        print("  jupyter notebook House_Price_Prediction.ipynb")
        return 0
    else:
        print("❌ 某些检查失败！")
        print("\n请检查:")
        print("  1. 所有CSV数据文件是否都在项目目录")
        print("  2. 是否已通过 pip install -r requirements.txt 安装依赖")
        print("  3. Python版本是否 >= 3.7")
        return 1

if __name__ == '__main__':
    sys.exit(main())
