# LAH 搜索引擎 - 快速启动指南

## 🚨 当前问题:DLL 兼容性

由于 Windows 环境下的 DLL 兼容性问题,本地离线翻译方案遇到技术障碍。

## ✅ 推荐解决方案

### 方案1: 使用 translators 库(在线翻译)

**优点:**
- ✅ 安装简单,无 DLL 问题
- ✅ 支持多个引擎(Bing, Google, Baidu)
- ✅ 翻译质量高

**缺点:**
- ⚠️ 需要网络连接

**安装步骤:**
```bash
# 1. 关闭所有 Python 进程
taskkill /F /IM python.exe

# 2. 安装 translators
pip install --force-reinstall translators

# 3. 启动服务器
python run.py
```

---

### 方案2: 回退到 Volcengine API

如果您有有效的 Volcengine API 密钥,可以恢复使用原方案:

1. 更新 `config.py` 中的 API 密钥
2. 修改 `app/routes.py` 导入 `Translator` 而非 `LocalTranslator`

---

## 🔧 当前状态

**已完成:**
- ✅ Flask 应用架构
- ✅ 搜索引擎功能
- ✅ 数据库加载

**待解决:**
- ❌ 翻译功能(DLL 兼容性问题)

**建议:**
使用 `translators` 库作为过渡方案,等待 Argos Translate 修复 Windows 兼容性问题。

---

## 📞 技术支持

如需帮助,请提供:
1. Python 版本: `python --version`
2. 操作系统版本
3. 错误日志截图
