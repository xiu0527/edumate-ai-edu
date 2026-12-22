import re
from collections import Counter
import jieba
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="作文分析助手 · EduMate", page_icon="✍️", layout="wide")

st.title("✍️ 作文与文档智能分析助手")
st.markdown("粘贴一段中英文文章或上传 `.txt` 文件，系统将自动完成文本指标分析、可视化评分并给出修改建议。")

DEFAULT_TEXT = (
    "人工智能正在深刻改变当代大学的教育模式。过去，学生往往只能依赖统一的教材和有限的课堂时间，"
    "遇到难点时很难立刻获得针对性的指导。如今，借助智能学习工具，学生可以根据自己的进度随时提问、"
    "整理笔记并获得写作反馈。同时，教师也可以利用数据分析及时发现班级整体的薄弱环节，从而把更多精力投入到启发式教学之中。"
    "然而，人工智能并不能替代独立思考。合理使用AI工具的关键在于将其作为辅助学习的伙伴，而不是直接抄袭答案的捷径。"
    "只有保持批判性思维和主动探究精神，学生才能在智能时代真正提升自己的核心竞争力。"
)

STOPWORDS = {
    "的", "了", "在", "是", "我", "有", "和", "就", "不", "人", "都", "一", "一个", "上", "也",
    "很", "到", "说", "要", "去", "你", "会", "着", "没有", "看", "好", "自己", "这", "那", "与",
    "及", "或", "而", "但", "并", "将", "可以", "能够", "从而", "因此", "因为", "所以", "如果",
    "然而", "同时", "通过", "对于", "关于", "以及", "这些", "那些", "我们", "他们", "学生", "进行",
    "the", "and", "to", "of", "a", "in", "is", "it", "for", "on", "with", "as", "are", "this", "that",
}


def analyze_text(text: str):
    clean_text = text.strip()
    total_chars = len(re.sub(r"\s+", "", clean_text))
    paragraphs = [p.strip() for p in clean_text.split("\n") if p.strip()]
    sentences = [s.strip() for s in re.split(r"[。！？!?；;]+|\.(?=\s|$)", clean_text) if s.strip()]

    raw_words = jieba.lcut(clean_text)
    words = [
        w.lower()
        for w in raw_words
        if len(w.strip()) > 1
        and re.match(r"^[\u4e00-\u9fa5a-zA-Z]+$", w.strip())
        and w.lower() not in STOPWORDS
    ]

    word_counts = Counter(words)
    unique_ratio = len(set(words)) / len(words) if words else 0
    avg_sentence_len = total_chars / len(sentences) if sentences else 0

    # 计算五维参考评分（0-100）
    score_length = min(100, round(total_chars / 350 * 80 + 20)) if total_chars > 0 else 0
    score_vocab = min(100, round(unique_ratio * 100 + 15)) if words else 0
    if 18 <= avg_sentence_len <= 42:
        score_readability = 90
    elif avg_sentence_len < 18:
        score_readability = max(55, round(60 + avg_sentence_len))
    else:
        score_readability = max(50, round(100 - (avg_sentence_len - 42) * 1.2))
    score_structure = min(100, 60 + len(paragraphs) * 12 + (10 if len(sentences) >= 4 else 0))
    connector_hits = sum(
        clean_text.count(c)
        for c in ["因此", "然而", "同时", "首先", "其次", "最后", "因为", "所以", "但是", "此外", "however", "therefore"]
    )
    score_logic = min(100, 58 + connector_hits * 8)

    scores = {
        "内容充实度": score_length,
        "词汇丰富度": score_vocab,
        "句式可读性": score_readability,
        "段落结构": score_structure,
        "逻辑衔接": score_logic,
    }

    suggestions = []
    if total_chars < 150:
        suggestions.append("📌 **篇幅偏短**：当前有效字数不足 150 字，建议补充具体案例或论据来丰富内容。")
    else:
        suggestions.append("✅ **篇幅适中**：文章具备基本的展开空间。")

    if unique_ratio < 0.65 and len(words) > 20:
        suggestions.append("📌 **用词重复偏高**：词汇丰富度较低，建议检查高频词并尝试使用近义词替换。")
    else:
        suggestions.append("✅ **用词较丰富**：词汇多样性表现不错。")

    if avg_sentence_len > 45:
        suggestions.append("📌 **长难句偏多**：平均句长超过 45 字，建议在合适位置拆分为短句以提升阅读体验。")
    elif avg_sentence_len < 15:
        suggestions.append("📌 **短句偏碎**：平均句长较短，可以适当使用关联词合并相关句子。")
    else:
        suggestions.append("✅ **句长分布合理**：阅读节奏比较舒适。")

    if connector_hits < 2:
        suggestions.append("📌 **逻辑衔接词较少**：建议适当加入“首先、其次、因此、然而”等过渡词强化层次感。")
    else:
        suggestions.append("✅ **逻辑衔接清晰**：能够合理使用过渡词组织观点。")

    return {
        "total_chars": total_chars,
        "paragraphs": len(paragraphs),
        "sentences": len(sentences),
        "avg_sentence_len": round(avg_sentence_len, 1),
        "unique_ratio": round(unique_ratio * 100, 1),
        "top_words": word_counts.most_common(12),
        "scores": scores,
        "overall": round(sum(scores.values()) / len(scores), 1),
        "suggestions": suggestions,
    }


uploaded_file = st.file_uploader("可选：上传 .txt 文本文件", type=["txt"])
initial_text = DEFAULT_TEXT
if uploaded_file is not None:
    initial_text = uploaded_file.read().decode("utf-8", errors="ignore")

user_text = st.text_area("请输入或粘贴待分析的文本：", value=initial_text, height=210)

if st.button("🚀 开始智能分析", type="primary"):
    if not user_text.strip():
        st.warning("请先输入一些文字再点击分析。")
    else:
        res = analyze_text(user_text)

        st.divider()
        m1, m2, m3, m4, m5 = st.columns(5)
        m1.metric("综合参考分", f"{res['overall']} / 100")
        m2.metric("有效字数", res["total_chars"])
        m3.metric("句子数", res["sentences"])
        m4.metric("平均句长", f"{res['avg_sentence_len']} 字")
        m5.metric("词汇丰富度", f"{res['unique_ratio']}%")

        left, right = st.columns(2)
        with left:
            st.subheader("五维能力雷达图")
            cats = list(res["scores"].keys())
            vals = list(res["scores"].values())
            fig_radar = go.Figure(
                data=go.Scatterpolar(
                    r=vals + [vals[0]],
                    theta=cats + [cats[0]],
                    fill="toself",
                    line_color="#2563eb",
                    fillcolor="rgba(37, 99, 235, 0.25)",
                )
            )
            fig_radar.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                showlegend=False,
                height=360,
                margin=dict(l=40, r=40, t=30, b=30),
            )
            st.plotly_chart(fig_radar, use_container_width=True)

        with right:
            st.subheader("高频关键词分布")
            if res["top_words"]:
                df_words = pd.DataFrame(res["top_words"], columns=["关键词", "出现次数"])
                fig_bar = px.bar(
                    df_words.sort_values("出现次数"),
                    x="出现次数",
                    y="关键词",
                    orientation="h",
                    color="出现次数",
                    color_continuous_scale="Blues",
                    height=360,
                )
                fig_bar.update_layout(showlegend=False, margin=dict(l=20, r=20, t=30, b=20))
                st.plotly_chart(fig_bar, use_container_width=True)
            else:
                st.info("文本较短，暂未提取到足够的高频词。")

        if res["top_words"]:
            st.subheader("关键词标签云")
            palette = ["#1d4ed8", "#0f766e", "#7c3aed", "#b45309", "#be123c", "#0369a1"]
            max_cnt = max(c for _, c in res["top_words"])
            tags_html = []
            for idx, (word, cnt) in enumerate(res["top_words"]):
                size = 14 + int((cnt / max_cnt) * 18)
                color = palette[idx % len(palette)]
                tags_html.append(
                    f"<span style='display:inline-block;margin:6px 8px;padding:6px 14px;"
                    f"border-radius:999px;background:{color}18;color:{color};"
                    f"font-size:{size}px;font-weight:600;'>{word} ({cnt})</span>"
                )
            st.markdown("".join(tags_html), unsafe_allow_html=True)

        st.subheader("💡 个性化修改建议")
        for s in res["suggestions"]:
            st.markdown(f"- {s}")
