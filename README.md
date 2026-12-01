##### 2026.11.9 Day1

\#创建坏境 python -m venv venv

\#激活坏境 venv\\Scripts\\activate

\#安装环境 python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt

\#运行项目 python 脚本名.py

##### 2026.11.10 Day2

VENV\_DEMO\\TWO\_DEMO\_PROJECT

│  main.py

│  \_\_init\_\_.py

│

├─utils

│  │  checker.py

│  │  cleaner.py

│  │  \_\_init\_\_.py

### 2026.11.11 Day3

新增two\_demo\_project\\utils\\textprocessor.py,封装TextProcessor。

支持最小校验长度，内置清洗文本，校验合法性两个实例方法。

运行方式：python -m two\_demo\_project.main

#### \### Day15 重构说明



把 min\_len 和 max\_len 放入 config.json 并注入对象，修改阈值时不必再改业务代码。

入口用 INFO 记录正常结果、用 ERROR 记录异常摘要，让运行过程可追踪，失败时也能统一处理。

TextProcessor 负责文本清洗和校验，main.py 负责读取配置并串联流程，使两者职责更清楚。

##### Day16：

##### 入口已从固定单条文本改为读取配置、扫描目录并逐文件处理，最后输出有效与无效统计。

新增六类回归数据、main() 和入口守卫，并实际验证正常批量流程与配置缺失异常。

增加单文件读取异常处理，清理未使用的 requests 依赖，运行日志不再纳入版本控制。



