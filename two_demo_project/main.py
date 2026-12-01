from .utils.text_processor import TextProcessor
from .utils.config_loader import load_config
import logging
from .utils.file_scanner import FileScanner
from .utils.errors import FileScanError,ConfigLoadError
logging.basicConfig(level = logging.INFO,
format="%(asctime)s:%(levelname)s:%(message)s",
datefmt="%Y-%m-%d %H:%M:%S")
def main():
  try:
    n = load_config("config.json")
    processor = TextProcessor(
    min_len=n["min_len"],
    max_len=n["max_len"]
)
    scanner = FileScanner(n["input_dir"])
    files = scanner.scan(n.get("file_pattern","*.txt"))
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
            t = processor.process_single(text)
            logging.info(f"文件={path},处理结果={t}")
            print(f"文件={path},处理结果={t}")
        except (OSError,UnicodeError) as e:
            logging.error(f"文件读取失败： {path},{e}")
    logging.info(f"处理完成：{processor.stats}")
    print(f"处理统计：{processor.stats}")
  except ConfigLoadError as e:
    logging.error(f"配置加载失败:{e}")
  except FileScanError as e:
    logging.error(f"目录扫描失败:{e}")
  except Exception as e:
    logging.error(f"运行失败:{e}")
if __name__ == "__main__":
  main()
  

    

