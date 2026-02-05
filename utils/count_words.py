# 统计get_files.py中获取的文件中的单词数量
import os
def count_words_in_files(file_list, directory='data'): 
    """统计指定文件列表中每个文件的单词数量"""
    word_count_dict = {}
    for file in file_list:
        file_path = os.path.join(directory, file)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                words = content.split()
                word_count_dict[file] = len(words)
        except Exception as e:
            print(f"无法读取文件 {file_path}: {e}")
    return word_count_dict

result = count_words_in_files(['sample01.txt', 'sample02.txt'])
print(result)