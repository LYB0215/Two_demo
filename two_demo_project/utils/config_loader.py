import json
import datetime
from pathlib import Path
from .errors import ConfigLoadError
from .decorators import log_execution
@log_execution
def load_config(config_path, max_age_seconds=None):
    try:
        # 时效校验：传入了阈值才校验，默认跳过
        if max_age_seconds is not None:
            # 获取文件最后修改时间戳
            mtime_ts = Path(config_path).stat().st_mtime
            # 获取当前时间戳
            now_ts = datetime.datetime.now().timestamp()
            # 计算已过去的秒数
            passed_seconds = now_ts - mtime_ts
            # 超过阈值则抛业务异常
            if passed_seconds > max_age_seconds:
                raise ConfigLoadError("配置文件已过期，请更新后重试")

        # 正常读取解析配置
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)

    except FileNotFoundError as e:
        raise ConfigLoadError("文件不存在") from e
    except json.JSONDecodeError as e:
        raise ConfigLoadError("json格式错误") from e
    except PermissionError as e:
        raise ConfigLoadError("文件权限不足，无法读取") from e
    except Exception as e:
        raise ConfigLoadError("未知异常") from e
