# 输出get_files.py中获取的文件中的前5名高频单词
import os
from collections import Counter
def get_top_words_in_files(file_list, directory='data', top_n=5):
    """统计指定文件列表中每个文件的前N名高频单词"""
    top_words_dict = {}
    for file in file_list:
        file_path = os.path.join(directory, file)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                words = content.split()
                word_counts = Counter(words)
                top_words = word_counts.most_common(top_n)
                top_words_dict[file] = top_words
        except Exception as e:
            print(f"无法读取文件 {file_path}: {e}")
    return top_words_dict

print(get_top_words_in_files(['sample01.txt', 'sample02.txt']))