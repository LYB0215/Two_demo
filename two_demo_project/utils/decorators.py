import time
from functools import wraps
def time_it(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f"{func.__name__}执行耗时:{end - start:.4f}秒")
        return result
    return wrapper
import logging
def log_execution(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        logging.info(f"调用参数:{func.__name__},入参:args={args},kwargs={kwargs}")
        try:
            result=func(*args,**kwargs)
            logging.info(f"函数{func.__name__}调用完成,返回值:{result}")
            return result
        except Exception as e:
            logging.error(f"函数:{func.__name__}执行异常",exc_info=True)
            raise
    return wrapper
