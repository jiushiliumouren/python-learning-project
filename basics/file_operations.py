from pathlib import Path

# 获取相对于当前脚本的资源路径
RESOURCES_DIR = Path(__file__).parent.parent / "resources"

# 读取文件
# 打开文件
# f = open(RESOURCES_DIR / '读取文件入门', 'a', encoding='utf-8')

# ## 读取文件
# content = f.read()
# print(content)

# content_list = f.readlines()
# for line in content_list:
#     print(line.strip())
# try:
#     #写入文件
#     f.write('静夜思(李白)\n\n')
#     f.write('窗前明月光,\n')
#     i = 1/0
#     f.write('疑是地上霜。\n')
#     f.write('举头望明月,\n')
#     f.write('低头思故乡。\n')
# finally:
#     #关闭文件
#     f.close()

# =======================================释放资源（推荐）=========================================
# 打开文件  with open
with open(RESOURCES_DIR / '读取文件入门', 'a', encoding='utf-8') as f:
    # 写入文件
    f.write('静夜思(李白)\n\n')
    f.write('窗前明月光,\n')
    f.write('疑是地上霜。\n')
    f.write('举头望明月,\n')
    f.write('低头思故乡。\n')
