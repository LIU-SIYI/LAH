import sys
sys.path.insert(0, '.')

from app.services.local_translator import LocalTranslator

print("测试 Argos Translate 翻译功能...")
print("=" * 50)

test_text = "Hallo Welt"
print(f"原文 (德语): {test_text}")

result = LocalTranslator.translate(test_text)
print(f"译文 (中文): {result}")
print("=" * 50)
print("翻译测试完成!")
