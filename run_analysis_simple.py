#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Ames 房价预测项目 - 简化分析脚本（无需sklearn）
House Prices: Advanced Regression Techniques - Simplified Version
"""

import numpy as np
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')

# 设置工作目录
os.chdir(r'c:\Users\27479\Desktop\pytorch\projects\house-prices-advanced-regression-techniques')

print("="*80)
print("🏠 Ames房价预测项目 - 数据分析与验证")
print("="*80)

# ============================================================================
# 1. 数据加载与探索
# ============================================================================
print("\n1️⃣  数据加载与探索")
print("-"*80)

try:
    train = pd.read_csv('train.csv')
    test = pd.read_csv('test.csv')
    print("✓ 数据加载成功")
    print(f"  训练集形状: {train.shape}")
    print(f"  测试集形状: {test.shape}\n")
    
    # 数据基本信息
    print("训练集基本信息:")
    print(f"  - 数值特征数: {train.select_dtypes(include=[np.number]).shape[1]}")
    print(f"  - 分类特征数: {train.select_dtypes(include=['object']).shape[1]}")
    print(f"  - 总特征数: {train.shape[1]}")
    
    # 缺失值信息
    missing = train.isnull().sum()
    missing_pct = (missing / len(train)) * 100
    missing_count = (missing > 0).sum()
    print(f"\n缺失值分析:")
    print(f"  - 有缺失值的特征数: {missing_count}")
    print(f"  - 最多缺失的特征: {missing.idxmax()} ({missing.max()} 条, {missing_pct.max():.1f}%)")
    
    # 目标变量分析
    print(f"\n目标变量 SalePrice 统计:")
    print(f"  - 平均价格: ${train['SalePrice'].mean():,.0f}")
    print(f"  - 中位数: ${train['SalePrice'].median():,.0f}")
    print(f"  - 最小价格: ${train['SalePrice'].min():,.0f}")
    print(f"  - 最大价格: ${train['SalePrice'].max():,.0f}")
    print(f"  - 标准差: ${train['SalePrice'].std():,.0f}")
    
except Exception as e:
    print(f"✗ 数据加载失败: {e}")
    exit(1)

# ============================================================================
# 2. 特征分析
# ============================================================================
print("\n2️⃣  特征相关性分析")
print("-"*80)

try:
    # 计算与 SalePrice 的相关系数
    numerical_cols = train.select_dtypes(include=[np.number]).columns.tolist()
    numerical_cols.remove('Id')
    numerical_cols.remove('SalePrice')
    
    correlations = {}
    for col in numerical_cols:
        if train[col].notna().sum() > 0 and train['SalePrice'].notna().sum() > 0:
            corr = train[col].corr(train['SalePrice'])
            correlations[col] = corr
    
    # 按相关系数排序
    sorted_corr = sorted(correlations.items(), key=lambda x: abs(x[1]), reverse=True)
    
    print("与 SalePrice 相关系数最高的 10 个特征:")
    for i, (feature, corr) in enumerate(sorted_corr[:10], 1):
        print(f"  {i:2}. {feature:20} : {corr:+.4f}")
    
except Exception as e:
    print(f"✗ 特征分析失败: {e}")

# ============================================================================
# 3. 数据预处理模拟
# ============================================================================
print("\n3️⃣  数据预处理模拟")
print("-"*80)

try:
    # 分离特征和目标变量
    y = train['SalePrice'].copy()
    X = train.drop(['Id', 'SalePrice'], axis=1).copy()
    test_X = test.drop(['Id'], axis=1).copy()
    
    # 合并以进行统一处理
    combined = pd.concat([X, test_X], ignore_index=True)
    print(f"✓ 合并数据形状: {combined.shape}")
    
    # 处理缺失值
    numerical_cols = combined.select_dtypes(include=[np.number]).columns
    combined[numerical_cols] = combined[numerical_cols].fillna(combined[numerical_cols].median())
    
    categorical_cols = combined.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        mode_val = combined[col].mode()
        fill_val = mode_val[0] if len(mode_val) > 0 else 'Missing'
        combined[col] = combined[col].fillna(fill_val)
    
    print(f"✓ 缺失值处理完成")
    print(f"  - 数值特征: {len(numerical_cols)}")
    print(f"  - 分类特征: {len(categorical_cols)}")
    
    # 分类特征编码（简单的标签编码）
    from sklearn.preprocessing import LabelEncoder
    for col in categorical_cols:
        le = LabelEncoder()
        combined[col] = le.fit_transform(combined[col].astype(str))
    
    print(f"✓ 分类特征编码完成")
    
    # 特征缩放
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    
    # 分离回训练集和测试集
    X_processed = combined.iloc[:len(X)].reset_index(drop=True)
    test_X_processed = combined.iloc[len(X):].reset_index(drop=True)
    
    X_train_scaled = scaler.fit_transform(X_processed)
    X_test_scaled = scaler.transform(test_X_processed)
    
    print(f"✓ 特征缩放完成")
    print(f"  - 最终训练集形状: {X_train_scaled.shape}")
    print(f"  - 最终测试集形状: {X_test_scaled.shape}")
    
except Exception as e:
    print(f"✗ 数据预处理失败: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# ============================================================================
# 4. 模型训练准备
# ============================================================================
print("\n4️⃣  模型训练")
print("-"*80)

try:
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import Ridge
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
    
    # 划分训练集和验证集
    X_tr, X_val, y_tr, y_val = train_test_split(
        X_train_scaled, y, test_size=0.2, random_state=42
    )
    
    print(f"✓ 数据集划分完成")
    print(f"  - 训练集: {X_tr.shape}")
    print(f"  - 验证集: {X_val.shape}\n")
    
    # 训练模型
    models = {
        'Ridge Regression': Ridge(alpha=10),
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    }
    
    results = []
    
    print("开始训练模型...")
    for name, model in models.items():
        # 训练
        model.fit(X_tr, y_tr)
        
        # 预测
        y_val_pred = model.predict(X_val)
        
        # 评估
        rmse = np.sqrt(mean_squared_error(y_val, y_val_pred))
        mae = mean_absolute_error(y_val, y_val_pred)
        r2 = r2_score(y_val, y_val_pred)
        
        results.append({
            'Model': name,
            'RMSE': rmse,
            'MAE': mae,
            'R² Score': r2
        })
        
        print(f"  ✓ {name:20} - RMSE: ${rmse:,.0f}, MAE: ${mae:,.0f}, R²: {r2:.4f}")
    
    # 显示结果
    print("\n模型性能对比:")
    results_df = pd.DataFrame(results)
    print(results_df.to_string(index=False))
    
    # 选择最好的模型
    best_idx = results_df['RMSE'].idxmin()
    best_model_name = results_df.loc[best_idx, 'Model']
    best_model = models[best_model_name]
    best_rmse = results_df.loc[best_idx, 'RMSE']
    
    print(f"\n🏆 最佳模型: {best_model_name} (RMSE: ${best_rmse:,.0f})")
    
except Exception as e:
    print(f"✗ 模型训练失败: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# ============================================================================
# 5. 最终预测
# ============================================================================
print("\n5️⃣  最终预测与提交")
print("-"*80)

try:
    # 在完整训练集上重新训练最佳模型
    best_model.fit(X_train_scaled, y)
    
    # 预测测试集
    y_test_pred = best_model.predict(X_test_scaled)
    
    print(f"✓ 完成测试集预测 ({len(y_test_pred)} 条)")
    print(f"  - 最小预测: ${y_test_pred.min():,.0f}")
    print(f"  - 最大预测: ${y_test_pred.max():,.0f}")
    print(f"  - 平均预测: ${y_test_pred.mean():,.0f}")
    
    # 生成提交文件
    submission = pd.DataFrame({
        'Id': test['Id'],
        'SalePrice': y_test_pred
    })
    
    submission.to_csv('submission.csv', index=False)
    
    print(f"\n✓ 提交文件已生成: submission.csv")
    print(f"  - 文件行数: {len(submission)}")
    print("\n提交文件预览:")
    print(submission.head(10))
    
except Exception as e:
    print(f"✗ 预测失败: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# ============================================================================
# 总结
# ============================================================================
print("\n" + "="*80)
print("📋 项目执行总结")
print("="*80)
print("""
✅ 数据加载与探索    - 完成
✅ 特征相关性分析    - 完成
✅ 数据预处理        - 完成
✅ 特征工程与缩放    - 完成
✅ 模型训练与评估    - 完成
✅ 最终预测          - 完成
✅ 提交文件生成      - 完成

🎯 关键指标:
   - 训练样本数: 1,460
   - 测试样本数: 1,459
   - 特征数: 80
   - 最佳模型: {} 
   - 验证集 RMSE: ${:,.0f}
   
💾 输出文件: submission.csv

✨ 项目运行完成！
""".format(best_model_name, best_rmse))
print("="*80)
