import mistakes
import quiz
import words

def build_question_list(num,mistakess,all_words):
    """只做组卷：给数字和两个列表，返回列表。不读输入，不打印。"""
    if num//2>=len(mistakess):
        picked=words.pick(all_words,num-len(mistakess))
        return picked+mistakess
    picked=words.pick(all_words,num-num//2)
    return picked+words.pick(mistakess,num//2)

def run():
    mistakes_list=list(dict.fromkeys(words.load_words("mistake.txt")))
    all_words=words.load_words("words.txt")
    print("你已成功加入异地籍……")
    st_m = input("输入1为通关整个词表，输入2为指定个数：")

    if st_m == "1":
        word_list = all_words
    else:
        num = int(input("请输入要抽取的单词数："))
        word_list = build_question_list(num, mistakes_list, all_words)

    score, wrong_list, rate,timee = quiz.run_quiz(word_list)
    print(f"得分：{score}")
    print(f"错误列表：{wrong_list}")
    print(f"正确率：{rate}")
    print(f"时间：{timee}s")
    mistakess = list(dict.fromkeys(mistakes_list + wrong_list))
    mistakes.save_mistakes("mistake.txt",mistakess)
    if len(wrong_list) > 0:
        print("错题已记入 mistake.txt")
    else:
        print("这么强")
    
if __name__=="__main__":
    mistakes_list=list(dict.fromkeys(words.load_words("mistake.txt")))
    all_words=words.load_words("words.txt")
    print("你已成功加入异地籍……")
    st_m = input("输入1为通关整个词表，输入2为指定个数：")

    if st_m == "1":
        word_list = all_words
    else:
        num = int(input("请输入要抽取的单词数："))
        word_list = build_question_list(num, mistakes_list, all_words)

    score, wrong_list, rate,timee = quiz.run_quiz(word_list)
    print(f"得分：{score}")
    print(f"错误列表：{wrong_list}")
    print(f"正确率：{rate}")
    print(f"时间：{timee}s")
    mistakess = list(dict.fromkeys(mistakes_list + wrong_list))
    mistakes.save_mistakes("mistake.txt",mistakess)
    if len(wrong_list) > 0:
        print("错题已记入 mistake.txt")
    else:
        print("这么强")