# 读取data文件夹里的所有文件
import os
def get_all_files(directory='data'):
    """获取指定目录下的所有文件路径列表"""
    file_list = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_list.append(file)
    return file_list

print(get_all_files())