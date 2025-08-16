import jieba  # 导入中文分词库
import wordcloud  # 导入词云生成库


def read():
    """读取并预处理文本文件"""
    f = open("2025年第一季度中国货币政策执行报告.txt", "r")  # 打开文本文件
    txt = f.read()  # 读取文件内容
    f.close()  # 关闭文件

    # 去除中文标点符号和常用停用词
    for ch in '，。、（）\n的和为在与对':
        txt = txt.replace(ch, '')

    # 去除空格
    for ch in ' ':
        txt = txt.replace(ch, '')

    words = jieba.lcut(txt)  # 使用jieba进行中文分词

    return words  # 返回分词结果列表


def count(words: list):
    """生成词云图片"""
    txtstr = ' '.join(words)  # 将分词列表合并为用空格分隔的字符串

    # 配置词云参数
    w = wordcloud.WordCloud(font_path="msyh.ttc",  # 设置中文字体
                            width=1200,  # 设置图片宽度
                            height=900,  # 设置图片高度
                            background_color="white",  # 设置背景色
                            max_words=30)  # 设置最大显示词数

    w.generate(txtstr)  # 生成词云
    w.to_file("央行通缩.png")  # 保存词云图片


def main():
    """主函数，程序入口"""
    words = read()  # 读取并处理文本
    count(words)  # 生成词云


if __name__ == "__main__":
    main()  # 当直接运行此脚本时执行main函数