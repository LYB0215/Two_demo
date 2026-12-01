import re
from .cleaner import clean_text
from .errors import TextProcessError

def is_valid(text,min_len=10):
    cleaned = clean_text(text)
    if not cleaned:
        raise TextProcessError("文本不能为空")
    if len(cleaned)<min_len:
        raise TextProcessError(f"文本长度不能低于{min_len}个字符")
    return True
def check_legal_chars(text):
    cleaned = clean_text(text)
    pattern = r"^[\u4e00-\u9fa5a-zA-Z\d]+$"
    result = re.fullmatch(pattern,cleaned)
    return bool(result)
def process_text_batch(text_list):
  if not isinstance(text_list,list):
    raise TextProcessError("参数必须是列表类型")
  result =[]
  for text in text_list:
    clean = clean_text(text)
    if not clean:
      raise TextProcessError("内容为空")
    result.append(clean)
  return result