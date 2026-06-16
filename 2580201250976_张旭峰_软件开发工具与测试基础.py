
from __future__ import annotations

import re
import sys
import tkinter as tk
from tkinter import messagebox, scrolledtext
from typing import Dict, List, Set, Tuple


# 一、知识库：以“问题”为键，“答案”为值。
KNOWLEDGE_BASE: Dict[str, str] = {
    "什么是人工智能？": "人工智能（Artificial Intelligence，AI）是研究如何使计算机模拟、延伸和扩展人类智能的技术与方法。它使机器能够完成感知、学习、推理、决策等任务。",
    "Python在人工智能中的作用是什么？": "Python 语法简洁、生态丰富，拥有 NumPy、Pandas、Scikit-learn、TensorFlow、PyTorch 等大量库，因此常用于数据处理、模型训练、实验验证和工程部署。",
    "机器学习和深度学习的区别是什么？": "机器学习是让模型从数据中学习规律的一类方法；深度学习是机器学习的一个分支，通常使用多层神经网络自动学习复杂特征，适合图像、语音、自然语言等任务。",
    "什么是机器学习？": "机器学习是人工智能的重要分支，它通过算法从数据中学习模式，并利用学习到的规律对未知数据进行预测、分类或决策。",
    "什么是深度学习？": "深度学习使用多层神经网络对数据进行表示学习，能够自动提取层次化特征，在图像识别、语音识别、自然语言处理等领域表现突出。",
    "什么是神经网络？": "神经网络是一种受生物神经系统启发的计算模型，由输入层、隐藏层和输出层组成，通过连接权重和激活函数实现复杂映射关系。",
    "什么是监督学习？": "监督学习使用带有标签的数据训练模型，例如给出样本及其正确类别，使模型学习输入与输出之间的对应关系。常见任务包括分类和回归。",
    "什么是无监督学习？": "无监督学习使用没有标签的数据发现隐藏结构或分布规律，常见任务包括聚类、降维和关联规则挖掘。",
    "什么是强化学习？": "强化学习研究智能体如何在环境中通过试错学习最优策略。智能体根据动作获得奖励或惩罚，并不断调整行为以最大化累计奖励。",
    "什么是自然语言处理？": "自然语言处理（NLP）是人工智能的重要方向，研究计算机理解、生成和处理人类语言的技术，应用包括机器翻译、问答系统、文本分类和情感分析。",
    "什么是计算机视觉？": "计算机视觉研究如何让计算机理解图像和视频内容，常见应用包括人脸识别、目标检测、医学影像分析和自动驾驶感知。",
    "什么是训练集和测试集？": "训练集用于训练模型，测试集用于评估模型在未见数据上的表现。合理划分训练集和测试集有助于检验模型的泛化能力。",
    "什么是过拟合？": "过拟合是指模型在训练数据上表现很好，但在新数据上表现较差，通常说明模型过度记住了训练数据细节而没有学习到普遍规律。",
    "什么是欠拟合？": "欠拟合是指模型复杂度不足或训练不充分，导致其在训练数据和测试数据上表现都较差，无法有效学习数据中的规律。",
    "什么是模型评估指标？": "模型评估指标用于衡量模型效果。分类任务常用准确率、精确率、召回率、F1 值；回归任务常用均方误差、平均绝对误差等指标。",
    "什么是数据预处理？": "数据预处理是在建模前对数据进行清洗、编码、归一化、缺失值处理和异常值处理等操作，以提高数据质量和模型效果。",
    "人工智能有哪些应用场景？": "人工智能应用广泛，包括智能客服、推荐系统、自动驾驶、医学诊断、金融风控、工业质检、智慧教育和智能家居等。",
    "人工智能的发展面临哪些挑战？": "人工智能面临数据质量、算法可解释性、隐私保护、模型偏见、算力成本、安全可靠性和伦理治理等挑战。",
}


# 二、问题关键词集合：每个问题对应一个核心关键词集合。
QUESTION_KEYWORDS: Dict[str, Set[str]] = {
    "什么是人工智能？": {"人工智能", "AI", "智能", "计算机", "推理", "决策"},
    "Python在人工智能中的作用是什么？": {"Python", "人工智能", "AI", "编程", "数据处理", "模型训练", "库"},
    "机器学习和深度学习的区别是什么？": {"机器学习", "深度学习", "区别", "神经网络", "特征"},
    "什么是机器学习？": {"机器学习", "数据", "预测", "分类", "算法"},
    "什么是深度学习？": {"深度学习", "神经网络", "图像", "语音", "自然语言"},
    "什么是神经网络？": {"神经网络", "输入层", "隐藏层", "输出层", "权重", "激活函数"},
    "什么是监督学习？": {"监督学习", "标签", "分类", "回归", "训练"},
    "什么是无监督学习？": {"无监督学习", "无标签", "聚类", "降维", "关联规则"},
    "什么是强化学习？": {"强化学习", "智能体", "环境", "奖励", "策略"},
    "什么是自然语言处理？": {"自然语言处理", "NLP", "语言", "文本", "问答系统", "情感分析"},
    "什么是计算机视觉？": {"计算机视觉", "图像", "视频", "目标检测", "人脸识别"},
    "什么是训练集和测试集？": {"训练集", "测试集", "模型", "泛化", "评估"},
    "什么是过拟合？": {"过拟合", "训练数据", "新数据", "泛化", "模型复杂度"},
    "什么是欠拟合？": {"欠拟合", "模型复杂度", "训练不足", "规律", "表现差"},
    "什么是模型评估指标？": {"模型评估", "指标", "准确率", "精确率", "召回率", "F1", "误差"},
    "什么是数据预处理？": {"数据预处理", "清洗", "编码", "归一化", "缺失值", "异常值"},
    "人工智能有哪些应用场景？": {"人工智能", "应用", "智能客服", "推荐系统", "自动驾驶", "医学诊断"},
    "人工智能的发展面临哪些挑战？": {"人工智能", "挑战", "可解释性", "隐私", "偏见", "伦理", "安全"},
}


# 三、关键词分类：按主题组织关键词，用于说明知识库结构并辅助扩展。
KEYWORD_CATEGORIES: Dict[str, Set[str]] = {
    "基础概念": {"人工智能", "AI", "智能", "机器学习", "深度学习", "神经网络"},
    "学习方式": {"监督学习", "无监督学习", "强化学习", "标签", "聚类", "奖励"},
    "应用方向": {"自然语言处理", "NLP", "计算机视觉", "问答系统", "目标检测", "推荐系统"},
    "模型训练": {"训练集", "测试集", "过拟合", "欠拟合", "泛化", "模型评估", "指标"},
    "工程实践": {"Python", "数据预处理", "清洗", "归一化", "隐私", "伦理", "安全"},
}


def build_all_keywords() -> Set[str]:
    """提取全部问题关键词并去重。"""
    keywords: Set[str] = set()
    for words in QUESTION_KEYWORDS.values():
        keywords.update(words)
    return keywords


ALL_KEYWORDS: Set[str] = build_all_keywords()


def build_inverted_index() -> Dict[str, Set[str]]:
    """建立关键词到问题的倒排索引，以减少匹配时的候选问题数量。"""
    index: Dict[str, Set[str]] = {}
    for question, words in QUESTION_KEYWORDS.items():
        for word in words:
            index.setdefault(word, set()).add(question)
    return index


INVERTED_INDEX: Dict[str, Set[str]] = build_inverted_index()


def build_classified_knowledge_base() -> Dict[str, Dict[str, str]]:
    """按照关键词主题将知识库分类，便于后续维护和优化。"""
    classified: Dict[str, Dict[str, str]] = {category: {} for category in KEYWORD_CATEGORIES}
    for question, answer in KNOWLEDGE_BASE.items():
        q_keywords = QUESTION_KEYWORDS[question]
        for category, category_keywords in KEYWORD_CATEGORIES.items():
            if q_keywords & category_keywords:
                classified[category][question] = answer
    return classified


CLASSIFIED_KB: Dict[str, Dict[str, str]] = build_classified_knowledge_base()


def normalize_text(text: str) -> str:
    """统一大小写并去除多余空白，便于关键词匹配。"""
    return re.sub(r"\s+", "", text.strip().lower())


def extract_keywords(user_question: str) -> Set[str]:
    """从用户问题中提取已知核心关键词。"""
    normalized_question = normalize_text(user_question)
    matched_keywords: Set[str] = set()

    for keyword in ALL_KEYWORDS:
        normalized_keyword = normalize_text(keyword)
        if normalized_keyword and normalized_keyword in normalized_question:
            matched_keywords.add(keyword)

    return matched_keywords


def match_answer(user_question: str) -> Tuple[str, str, int, Set[str]]:
    """
    根据关键词集合交集数量匹配最佳问题。

    返回值：
    - matched_question：匹配到的知识库问题；未匹配到时为空字符串。
    - answer：系统回答。
    - score：交集关键词数量。
    - user_keywords：用户问题中提取出的关键词集合。
    """
    user_keywords = extract_keywords(user_question)
    if not user_keywords:
        return "", "抱歉，未找到相关答案，请尝试其他问题。", 0, set()

    candidate_questions: Set[str] = set()
    for keyword in user_keywords:
        candidate_questions.update(INVERTED_INDEX.get(keyword, set()))

    if not candidate_questions:
        candidate_questions = set(KNOWLEDGE_BASE.keys())

    best_question = ""
    best_score = 0
    for question in candidate_questions:
        score = len(user_keywords & QUESTION_KEYWORDS[question])
        if score > best_score:
            best_score = score
            best_question = question

    if best_score == 0:
        return "", "抱歉，未找到相关答案，请尝试其他问题。", 0, user_keywords

    return best_question, KNOWLEDGE_BASE[best_question], best_score, user_keywords


class AIQASystemApp:
    """小型人工智能基础问答系统的 Tkinter 可视化界面。"""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("小型人工智能基础问答系统")
        self.root.geometry("820x560")
        self.root.resizable(False, False)
        self.question_history: List[str] = []

        self._build_widgets()
        self._show_welcome_message()

    def _build_widgets(self) -> None:
        title_label = tk.Label(
            self.root,
            text="小型人工智能基础问答系统",
            font=("Microsoft YaHei", 18, "bold"),
            pady=10,
        )
        title_label.pack()

        tip_label = tk.Label(
            self.root,
            text="请输入人工智能基础问题，例如：什么是人工智能？ / Python在人工智能中的作用是什么？ / 输入“退出”结束程序",
            font=("Microsoft YaHei", 10),
        )
        tip_label.pack()

        self.chat_box = scrolledtext.ScrolledText(
            self.root,
            width=95,
            height=24,
            font=("Microsoft YaHei", 10),
            wrap=tk.WORD,
        )
        self.chat_box.pack(padx=12, pady=10)
        self.chat_box.config(state=tk.DISABLED)

        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=5)

        self.input_entry = tk.Entry(input_frame, width=72, font=("Microsoft YaHei", 11))
        self.input_entry.grid(row=0, column=0, padx=5)
        self.input_entry.bind("<Return>", lambda event: self.ask_question())

        ask_button = tk.Button(input_frame, text="提问", width=10, command=self.ask_question)
        ask_button.grid(row=0, column=1, padx=5)

        history_button = tk.Button(input_frame, text="查看历史", width=10, command=self.show_history)
        history_button.grid(row=0, column=2, padx=5)

        clear_button = tk.Button(input_frame, text="清空", width=10, command=self.clear_chat)
        clear_button.grid(row=0, column=3, padx=5)

        exit_button = tk.Button(input_frame, text="退出", width=10, command=self.exit_app)
        exit_button.grid(row=0, column=4, padx=5)

    def _show_welcome_message(self) -> None:
        self._append_text("系统：您好！请输入人工智能基础相关问题。\n")
        self._append_text(f"系统：当前知识库包含 {len(KNOWLEDGE_BASE)} 个问题、{len(ALL_KEYWORDS)} 个去重关键词。\n\n")

    def _append_text(self, text: str) -> None:
        self.chat_box.config(state=tk.NORMAL)
        self.chat_box.insert(tk.END, text)
        self.chat_box.see(tk.END)
        self.chat_box.config(state=tk.DISABLED)

    def ask_question(self) -> None:
        user_question = self.input_entry.get().strip()
        if not user_question:
            messagebox.showwarning("输入提示", "请输入问题后再提问。")
            return

        self.question_history.append(user_question)
        self._append_text(f"用户：{user_question}\n")
        self.input_entry.delete(0, tk.END)

        if user_question == "退出":
            self._append_text("系统：已收到退出指令，程序即将关闭。\n")
            self.root.after(600, self.root.destroy)
            return

        matched_question, answer, score, user_keywords = match_answer(user_question)
        if matched_question:
            keyword_text = "、".join(sorted(user_keywords))
            self._append_text(f"系统：匹配问题：{matched_question}\n")
            self._append_text(f"系统：匹配关键词：{keyword_text}；匹配得分：{score}\n")
        self._append_text(f"系统：{answer}\n\n")

    def show_history(self) -> None:
        if not self.question_history:
            messagebox.showinfo("提问历史", "暂无提问记录。")
            return
        history_text = "\n".join(f"{i + 1}. {q}" for i, q in enumerate(self.question_history))
        messagebox.showinfo("提问历史", history_text)

    def clear_chat(self) -> None:
        self.chat_box.config(state=tk.NORMAL)
        self.chat_box.delete("1.0", tk.END)
        self.chat_box.config(state=tk.DISABLED)
        self._show_welcome_message()

    def exit_app(self) -> None:
        self.question_history.append("退出")
        self.root.destroy()


def run_tests() -> None:
    """简单测试函数，用于验证关键词匹配逻辑。"""
    test_cases = [
        ("什么是人工智能", "什么是人工智能？"),
        ("Python 在 AI 中有什么作用", "Python在人工智能中的作用是什么？"),
        ("机器学习和深度学习有什么区别", "机器学习和深度学习的区别是什么？"),
        ("过拟合是什么意思", "什么是过拟合？"),
        ("计算机视觉能做什么", "什么是计算机视觉？"),
    ]
    for user_question, expected_question in test_cases:
        matched_question, answer, score, user_keywords = match_answer(user_question)
        assert matched_question == expected_question, f"期望 {expected_question}，实际 {matched_question}"
        assert score > 0
        assert answer
        assert user_keywords
    print("全部测试通过：关键词匹配逻辑运行正常。")


def main() -> None:
    if "--test" in sys.argv:
        run_tests()
        return

    root = tk.Tk()
    app = AIQASystemApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
