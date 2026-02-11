"""
简单翻译测试脚本
"""
import sys
sys.path.insert(0, '.')

from app.services.local_translator import LocalTranslator

print("测试翻译功能...")
print("=" * 50)

test_text = "Hallo Welt"
print(f"原文: {test_text}")

try:
    result = LocalTranslator.translate(test_text)
    print(f"译文: {result}")
    print("=" * 50)
    print("✅ 翻译成功!")
except Exception as e:
    print(f"❌ 翻译失败: {e}")
    import traceback
    traceback.print_exc()
