from .text_processor import TextProcessor

# 测试表：原始文本、期望是否有效、期望清洗结果
CASES = [
    # 1. 正常中文
    ("你好世界啊", True, "你好世界啊"),

    # 2. 带空白，清洗后应有效
    (" 你 好 世 界 啊 ", True, "你好世界啊"),

    # 3. 长度不足
    ("短", False, "短"),

    # 4. 空字符串
    ("", False, ""),

    # 5. 包含非法字符
    ("你好@世界啊", False, "你好@世界啊"),

    # 6. 超过 max_len=200
    ("a" * 201, False, "a" * 201),
]
def main():
  tp = TextProcessor(5, 200)
  bad =[]

  for raw, exp_ok, exp_clean in CASES:
      got = tp.process_single(raw)       # 实际结果
      expected = (exp_ok, exp_clean)     # 期望结果

      if got != expected:
          bad.append((raw, got, expected))

  if bad:
      print("发现不一致：")
      for item in bad:
          print(item)
  else:
      print("重构通过")   
  return bad
if __name__ == "__main__":
  main()