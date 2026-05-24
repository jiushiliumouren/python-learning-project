import json
from pathlib import Path

# 获取相对于当前脚本的资源路径
RESOURCES_DIR = Path(__file__).parent.parent / "resources"

# 写入json数据文件
# user = {
#     'name':'宋',
#     'age':'18',
#     'gender':'沃尔玛塑料袋',
#     'hobbies':["reading","swimming"]
# }
# with open(RESOURCES_DIR / 'user.json', 'w', encoding='utf-8') as f:
#     # ensure_ascii 默认为True,中文会变成ascii编码,改为False,非ascii编码会正常输出
#     # Indent 会在输出的json数据中添加缩进（格式化）
#     json.dump(user, f, ensure_ascii=False, indent=2)

# 读取json数据文件
# load 就是将json数据文件读入内存 并将其转换成python对象
with open(RESOURCES_DIR / 'user.json', 'r', encoding='utf-8') as f:
    user = json.load(f)
    print(user)
    print(type(user))


