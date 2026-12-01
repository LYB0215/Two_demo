from pathlib import Path
from .decorators import time_it
from .errors import FileScanError

class FileScanner:
    def __init__(self, root_path):
        self.root = Path(root_path)
        self.total_calls = 0
    
    def is_valid(self):
        return self.root.exists() and self.root.is_dir()
    @time_it
    def scan(self, pattern="*.txt"):
        if not self.is_valid():
            raise FileScanError("目标目录不存在或不是有效目录")
        try:
            return list(self.root.rglob(pattern))
        except PermissionError as e:
            raise FileScanError("目录权限不足，无法完成扫描") from e
        except Exception as e:
            raise FileScanError(f"文件扫描失败:{str(e)}") from e
    @time_it
    def get_total_files(self, pattern="*.txt"):
        if not self.is_valid():
            raise FileScanError("目标目录不存在或不是有效目录")
        try:
            return len(list(self.root.rglob(pattern)))
        except PermissionError as e:
            raise FileScanError("目录权限不足，无法完成扫描") from e
        except Exception as e:
            raise FileScanError(f"文件扫描失败:{str(e)}") from e
    @time_it
    def count_files(self,pattern="*.txt"):
        return len(self.scan(pattern))
            
class AdvancedFileScanner(FileScanner):
    def get_total_files(self,pattern="*.txt"):
        total =super().get_total_files(pattern)
        print("扫描完成")
        self.total_calls+=1
        return total