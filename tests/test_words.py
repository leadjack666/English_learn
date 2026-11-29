import os
import sys

# 让 import 能找到上一层的 words.py
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import words
import mistakes
import main

def test_load_words_正常():
    result = words.load_words("words.txt")
    assert len(result) == 50
    assert ("abandon", "放弃") in result


def test_load_words_文件不存在():
    result = words.load_words("这个文件不存在.txt")
    assert result == []

def test_load_words_格式错行():
    result = words.load_words("words_malformed.txt")
    assert len(result) == 4

def test_pick_不重复():
    result = words.pick(words.load_words("words.txt"),10)
    assert len(set(result)) == 10

def test_pick_词不够():
    five = [("a", "甲"), ("b", "乙"), ("c", "丙"), ("d", "丁"), ("e", "戊")]
    result = words.pick(five, 10)
    assert len(result) == 5

def test_存读往返(tmp_path):
    p = tmp_path / "m.txt"
    mistakes.save_mistakes(p, [("a", "甲")])
    assert words.load_words(p) == [("a", "甲")]

def test_去重(tmp_path):
    p = tmp_path / "m.txt"
    mistakes.save_mistakes(p, [("a", "甲")])
    mistakes.save_mistakes(p, [("a", "甲")])
    assert words.load_words(p) == [("a", "甲")]
    
def test_组卷_一半来自错题(tmp_path):
    p = tmp_path / "m.txt"
    total_words = words.load_words("words.txt")
    mistakes.save_mistakes(p, [("a", "甲"),("b", "乙")])
    wrong_list=words.load_words("m.txt")
    result=main.build_question_list(4,wrong_list,total_words)
    assert len(result)==4
    assert set(result).issubset(set(total_words))

def test_组卷_错题不够(tmp_path):
    p = tmp_path / "m.txt"
    total_words = words.load_words("words.txt")
    mistakes.save_mistakes(p, [("a", "甲")])
    wrong_list=words.load_words("m.txt")
    result=main.build_question_list(4,wrong_list,total_words)
    assert len(result)==4
    assert set(result).issubset(set(total_words))