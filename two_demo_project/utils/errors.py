class TextProcessError(Exception):
  """文本清洗、校验相关的业务异常"""
  pass
class ConfigLoadError(Exception):
    """配置文件加载、解析相关的业务异常"""
    pass
class FileScanError(Exception):
    """目录扫描、文件读取相关的业务异常"""
    pass