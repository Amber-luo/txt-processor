# 输出data文件里的所有文件的文件名、单词数量和前5名高频单词,
from utils.get_files import get_all_files
from utils.count_words import count_words_in_files
from utils.top_words import get_top_words_in_files
# 把结果以csv格式保存到output文件夹下的report.csv文件中
import os
import csv
def generate_report(directory='data', output_directory='output', output_file='report.csv'):
    """生成包含文件名、单词数量和前5名高频单词的报告"""
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)
    file_list = get_all_files(directory)
    word_counts = count_words_in_files(file_list, directory)
    top_words = get_top_words_in_files(file_list, directory, top_n=5)
    report_path = os.path.join(output_directory, output_file)
    with open(report_path, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Filename', 'Word Count', 'Top 5 Words']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for file in file_list:
            top_words_str = ', '.join([f"{word}({count})" for word, count in top_words.get(file, [])])
            writer.writerow({
                'Filename': file,
                'Word Count': word_counts.get(file),
                'Top 5 Words': top_words_str
            })
    print(f"报告已生成: {report_path}")
generate_report()
