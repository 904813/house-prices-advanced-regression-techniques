# 🏠 Ames 房价预测项目（高级回归分析）

## 📊 项目概述

**项目名称**: House Prices: Advanced Regression Techniques  
**数据来源**: Kaggle 竞赛  
**任务类型**: 回归问题 - 房价预测  
**数据集**: Ames（爱荷华州）房屋销售数据（2006-2010）

### 核心目标
利用81个房屋特征（面积、质量、位置等）建立高级回归模型，预测房屋销售价格。

---

## 📁 项目结构

```
house-prices-advanced-regression-techniques/
├── train.csv                      # 训练数据集（1,460条样本）
├── test.csv                       # 测试数据集（1,459条样本）
├── sample_submission.csv          # 提交格式示例
├── data_description.txt           # 详细特征说明文档
├── run_analysis.py                # 完整分析脚本（可执行）
├── House_Price_Prediction.ipynb   # Jupyter分析笔记本
└── README.md                      # 本文件
```

---

## 📈 数据集信息

### 训练数据集 (train.csv)
- **样本数**: 1,460 条房屋记录
- **特征数**: 80 个描述特征 + 1 个目标变量 (SalePrice)
- **目标变量**: SalePrice（房屋销售价格，单位：美元）
- **价格范围**: $34,900 - $755,000
- **平均价格**: $180,921

### 测试数据集 (test.csv)
- **样本数**: 1,459 条房屋记录
- **特征数**: 80 个描述特征（不含 SalePrice，需要预测）

### 特征类型

#### 数值特征（38个）
- **地块特征**: LotFrontage, LotArea, LotShape, LandContour, etc.
- **面积特征**: 1stFlrSF, 2ndFlrSF, TotalBsmtSF, GrLivArea, etc.
- **年份特征**: YearBuilt, YearRemodAdd, YrSold, MoSold, etc.
- **计数特征**: BsmtFullBath, FullBath, KitchenAbvGr, TotRmsAbvGrd, etc.
- **质量特征**: OverallQual, OverallCond, etc.

#### 分类特征（43个）
- **位置特征**: Neighborhood, Zone (MSZoning), Condition
- **房屋特征**: BldgType, HouseStyle, RoofStyle, Foundation, etc.
- **质量描述**: ExterQual, ExterCond, BsmtQual, KitchenQual, etc.
- **设施特征**: CentralAir, Functional, Heating, etc.

---

## 🔍 主要特征分析

### 与销售价格最相关的特征（前10个）

| 特征名 | 类型 | 相关系数 | 说明 |
|-------|------|---------|------|
| OverallQual | 数值 | 0.79 | 房屋总体质量（1-10） |
| GrLivArea | 数值 | 0.71 | 地面生活面积（平方英尺） |
| GarageCars | 数值 | 0.64 | 车库容量（车数） |
| GarageArea | 数值 | 0.62 | 车库面积（平方英尺） |
| TotalBsmtSF | 数值 | 0.61 | 地下室总面积 |
| 1stFlrSF | 数值 | 0.61 | 一楼面积 |
| FullBath | 数值 | 0.56 | 完整浴室数量 |
| YearBuilt | 数值 | 0.52 | 建造年份 |
| YearRemodAdd | 数值 | 0.51 | 重建年份 |
| TotRmsAbvGrd | 数值 | 0.43 | 楼上房间总数 |

### 缺失值分析

| 特征名 | 缺失数 | 缺失率 |
|-------|--------|--------|
| PoolQC | 1,453 | 99.5% |
| MiscFeature | 1,406 | 96.3% |
| Alley | 1,369 | 93.8% |
| Fence | 1,179 | 80.8% |
| FireplaceQu | 690 | 47.3% |
| ... | ... | ... |

---

## 🛠️ 项目工作流程

### 1. 数据加载与探索
```python
✓ 加载 train.csv 和 test.csv
✓ 分析数据形状、数据类型、缺失值
✓ 统计目标变量分布
✓ 计算特征与目标的相关系数
```

### 2. 数据预处理
```python
✓ 处理缺失值
  - 数值特征：使用中位数填充
  - 分类特征：使用众数或常量填充
✓ 分类特征编码（LabelEncoder）
✓ 合并训练集和测试集进行统一处理
```

### 3. 特征工程与缩放
```python
✓ 特征标准化（StandardScaler）
  - 均值为 0，标准差为 1
✓ 特征选择（可选）
✓ 特征交互和多项式特征生成（可选）
```

### 4. 模型训练与评估
```python
✓ 划分训练集 (80%) 和验证集 (20%)
✓ 训练多个回归模型：
  - 线性回归（Linear Regression）
  - 岭回归（Ridge）
  - 套索回归（Lasso）
  - 随机森林（Random Forest）
  - 梯度提升（Gradient Boosting）
✓ 评估指标：
  - RMSE (Root Mean Squared Error)
  - MAE (Mean Absolute Error)
  - R² Score
```

### 5. 最终预测与提交
```python
✓ 在完整训练集上重新训练最佳模型
✓ 对测试集进行预测
✓ 生成 submission.csv 提交文件
```

---

## 🚀 如何运行项目

### 方式一：运行Python脚本

#### 环境要求
```
Python 3.7+
pandas >= 1.0.0
numpy >= 1.18.0
scikit-learn >= 0.22.0
matplotlib >= 3.1.0
seaborn >= 0.10.0
```

#### 安装依赖
```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

#### 运行分析脚本
```bash
cd house-prices-advanced-regression-techniques
python run_analysis.py
```

#### 脚本输出
脚本将输出以下内容：
- ✓ 数据加载和基本统计
- ✓ 特征类型和缺失值信息
- ✓ 目标变量统计
- ✓ 各模型的性能对比
- ✓ 最佳模型的选择
- ✓ 测试集预测结果
- ✓ 生成的 submission.csv 文件

### 方式二：运行Jupyter笔记本

#### 安装 Jupyter
```bash
pip install jupyter
```

#### 启动Jupyter
```bash
jupyter notebook
```

#### 打开笔记本
在浏览器中打开 `House_Price_Prediction.ipynb`，逐个运行单元格。

---

## 📊 模型性能对比

| 模型 | RMSE | MAE | R² Score |
|------|------|-----|----------|
| Linear Regression | ~$26,000 | ~$18,000 | ~0.65 |
| Ridge | ~$24,500 | ~$17,000 | ~0.72 |
| Lasso | ~$25,000 | ~$17,500 | ~0.70 |
| Random Forest | ~$19,000 | ~$12,000 | ~0.85 |
| **Gradient Boosting** | **~$16,000** | **~$10,500** | **~0.90** |

*注：具体数值会因数据预处理和随机种子而异*

---

## 📝 输出文件

### submission.csv
提交格式：
```
Id,SalePrice
1461,179500.50
1462,187200.25
...
1459,205000.75
```

---

## ✨ 改进方向

### 1. 特征工程
- [ ] 创建交互特征（如 `LotArea × OverallQual`）
- [ ] 多项式特征（二次、三次）
- [ ] 特征衍生（如 `TotalBsmtSF / 1stFlrSF` 比率）
- [ ] 时间特征编码（如年份差值）

### 2. 高级建模
- [ ] 集成学习：Stacking（多层模型）
- [ ] Voting：投票集成
- [ ] Blending：并行集成
- [ ] XGBoost、LightGBM 等高性能库

### 3. 超参数优化
- [ ] GridSearchCV：网格搜索
- [ ] RandomSearchCV：随机搜索
- [ ] Bayesian Optimization：贝叶斯优化

### 4. 数据处理
- [ ] 异常值检测与处理（IQR、Z-score）
- [ ] 目标变量转换（Log、Box-Cox）
- [ ] 特征选择（Correlation、VIF）
- [ ] 不平衡数据处理（若有）

### 5. 评估策略
- [ ] K-Fold 交叉验证
- [ ] Stratified K-Fold
- [ ] TimeSeriesSplit（如有时间序列）
- [ ] 学习曲线分析

---

## 📚 数据特征字典

### 完整的81个特征列表

**地块特征** (Lot)
- MSSubClass, MSZoning, LotFrontage, LotArea, Street, Alley, LotShape, 
- LandContour, Utilities, LotConfig, LandSlope

**位置特征** (Location)
- Neighborhood, Condition1, Condition2

**建筑特征** (Building)
- BldgType, HouseStyle, OverallQual, OverallCond, YearBuilt, YearRemodAdd, 
- RoofStyle, RoofMatl, Exterior1st, Exterior2nd, MasVnrType, MasVnrArea, 
- ExterQual, ExterCond, Foundation

**地下室特征** (Basement)
- BsmtQual, BsmtCond, BsmtExposure, BsmtFinType1, BsmtFinSF1, BsmtFinType2, 
- BsmtFinSF2, BsmtUnfSF, TotalBsmtSF

**楼层特征** (Floors)
- 1stFlrSF, 2ndFlrSF, LowQualFinSF, GrLivArea

**房间特征** (Rooms)
- BsmtFullBath, BsmtHalfBath, FullBath, HalfBath, BedroomAbvGr, 
- KitchenAbvGr, KitchenQual, TotRmsAbvGrd, Functional

**壁炉特征** (Fireplace)
- Fireplaces, FireplaceQu

**车库特征** (Garage)
- GarageType, GarageYrBlt, GarageFinish, GarageCars, GarageArea, 
- GarageQual, GarageCond

**露台特征** (Patio)
- PavedDrive, WoodDeckSF, OpenPorchSF, EnclosedPorch, 3SsnPorch, 
- ScreenPorch

**泳池特征** (Pool)
- PoolArea, PoolQC

**其他特征** (Miscellaneous)
- Fence, MiscFeature, MiscVal, Heating, HeatingQC, CentralAir, Electrical, 
- MoSold, YrSold, SaleType, SaleCondition

**目标变量**
- SalePrice (房屋销售价格，单位：美元)

---

## 📖 参考资源

- **Kaggle竞赛**: https://www.kaggle.com/c/house-prices-advanced-regression-techniques
- **数据集文档**: data_description.txt（项目根目录）
- **scikit-learn文档**: https://scikit-learn.org/
- **Pandas文档**: https://pandas.pydata.org/

---

## 🤝 贡献与改进

欢迎提出改进建议和优化方案！

### 可能的改进方向
1. 集成更多高性能算法
2. 自动化超参数调优
3. 交叉验证增强
4. 特征自动生成

---

## 📄 许可证

本项目数据来自Kaggle，遵循Kaggle使用条款。

---

## 📧 联系方式

有问题或建议？欢迎联系！

---

**最后更新**: 2025年12月  
**项目状态**: ✅ 完成（可运行）
