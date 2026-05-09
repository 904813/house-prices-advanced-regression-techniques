#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Ames 房价预测项目 - 主分析脚本
House Prices: Advanced Regression Techniques
"""

import numpy as np
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')

# 设置工作目录
os.chdir(r'c:\Users\27479\Desktop\pytorch\projects\house-prices-advanced-regression-techniques')

print("="*80)
print("🏠 Ames房价预测项目 - 完整分析流程")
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
    
except Exception as e:
    print(f"✗ 数据加载失败: {e}")
    exit(1)

# ============================================================================
# 2. 数据预处理
# ============================================================================
print("\n2️⃣  数据预处理")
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
    
    # 分类特征编码
    from sklearn.preprocessing import LabelEncoder
    for col in categorical_cols:
        le = LabelEncoder()
        combined[col] = le.fit_transform(combined[col].astype(str))
    
    print(f"✓ 分类特征编码完成")
    
    # 分离回训练集和测试集
    X_processed = combined.iloc[:len(X)].reset_index(drop=True)
    test_X_processed = combined.iloc[len(X):].reset_index(drop=True)
    
    print(f"✓ 预处理完成")
    print(f"  - 最终训练集形状: {X_processed.shape}")
    print(f"  - 最终测试集形状: {test_X_processed.shape}")
    
except Exception as e:
    print(f"✗ 数据预处理失败: {e}")
    exit(1)

# ============================================================================
# 3. 特征缩放
# ============================================================================
print("\n3️⃣  特征缩放")
print("-"*80)

try:
    from sklearn.preprocessing import StandardScaler
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_processed)
    X_test_scaled = scaler.transform(test_X_processed)
    
    X_train_scaled = pd.DataFrame(X_train_scaled, columns=X_processed.columns)
    X_test_scaled = pd.DataFrame(X_test_scaled, columns=test_X_processed.columns)
    
    print("✓ 特征缩放完成 (StandardScaler)")
    print(f"  - 训练集缩放后均值: {X_train_scaled.mean().mean():.6f}")
    print(f"  - 训练集缩放后标准差: {X_train_scaled.std().mean():.6f}")
    
except Exception as e:
    print(f"✗ 特征缩放失败: {e}")
    exit(1)

# ============================================================================
# 4. 模型训练与评估
# ============================================================================
print("\n4️⃣  模型训练与评估")
print("-"*80)

try:
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import Ridge, Lasso
    from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
    from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
    
    # 划分训练/验证集
    X_tr, X_val, y_tr, y_val = train_test_split(
        X_train_scaled, y, test_size=0.2, random_state=42
    )
    
    print(f"✓ 数据集划分完成")
    print(f"  - 训练集: {X_tr.shape}")
    print(f"  - 验证集: {X_val.shape}\n")
    
    # 定义和训练模型
    models = {
        'Ridge (α=10)': Ridge(alpha=10),
        'Lasso (α=100)': Lasso(alpha=100),
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1),
        'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42)
    }
    
    results = []
    best_rmse = float('inf')
    best_model_name = None
    best_model_obj = None
    
    print("模型训练进度:")
    for name, model in models.items():
        try:
            # 训练
            model.fit(X_tr, y_tr)
            
            # 验证集预测
            y_val_pred = model.predict(X_val)
            
            # 评估
            rmse = np.sqrt(mean_squared_error(y_val, y_val_pred))
            mae = mean_absolute_error(y_val, y_val_pred)
            r2 = r2_score(y_val, y_val_pred)
            
            results.append({
                'Model': name,
                'RMSE': rmse,
                'MAE': mae,
                'R²': r2
            })
            
            if rmse < best_rmse:
                best_rmse = rmse
                best_model_name = name
                best_model_obj = model
            
            print(f"  ✓ {name:25} RMSE: ${rmse:>10,.0f}  MAE: ${mae:>10,.0f}  R²: {r2:.4f}")
        except Exception as e:
            print(f"  ✗ {name:25} 训练失败: {e}")
    
    # 显示结果摘要
    print(f"\n🏆 最佳模型: {best_model_name} (RMSE: ${best_rmse:,.0f})")
    
except Exception as e:
    print(f"✗ 模型训练失败: {e}")
    exit(1)

# ============================================================================
# 5. 最终预测与提交
# ============================================================================
print("\n5️⃣  最终预测与提交")
print("-"*80)

try:
    # 在完整训练集上重新训练最佳模型
    best_model_obj.fit(X_train_scaled, y)
    
    # 预测测试集
    y_test_pred = best_model_obj.predict(X_test_scaled)
    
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
    print(f"\n提交文件预览:")
    print(submission.head(10))
    
except Exception as e:
    print(f"✗ 预测或提交生成失败: {e}")
    exit(1)

# ============================================================================
# 项目总结
# ============================================================================
print("\n" + "="*80)
print("📋 项目总结")
print("="*80)
print("""
✓ 数据加载与探索    - 1460条训练样本，81个特征
✓ 数据预处理        - 缺失值处理，分类特征编码
✓ 特征缩放          - StandardScaler标准化
✓ 模型训练与评估    - 多个回归模型对比
✓ 最终预测与提交    - 生成submission.csv提交文件

🎯 关键指标:
   - 最佳模型: {} (验证集RMSE: ${:,.0f})
   - 训练样本数: 1,460
   - 测试样本数: 1,459
   - 特征数: 80
   
💾 输出文件: submission.csv (位于项目根目录)

✨ 后续改进方向:
   1. 特征工程 - 交互特征、多项式特征、衍生特征
   2. 集成学习 - Stacking、Voting、Blending
   3. 超参数调优 - GridSearchCV、RandomSearchCV
   4. 异常值处理 - IQR方法、Z-score方法
   5. 交叉验证 - K-Fold CV、Stratified CV
""".format(best_model_name, best_rmse))

print("="*80)
print("✅ 项目运行完成！")
print("="*80)
