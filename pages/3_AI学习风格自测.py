import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="AI学习风格自测 · EduMate", page_icon="🧭", layout="wide")

st.title("🧭 AI 学习风格与工具匹配自测")
st.markdown("回答下面 6 道选择题，系统会诊断你的学习习惯，并推荐最适合的 AI 辅助学习方式。")

with st.form("quiz_form"):
    q1 = st.radio(
        "1. 遇到一个全新的抽象概念时，你最先希望得到什么？",
        ["通俗的类比和故事讲解", "清晰的结构化大纲和表格", "可直接运行的例子或代码", "一段可以马上练习的小测题"],
    )
    q2 = st.radio(
        "2. 准备期末考试时，你最大的痛点通常是？",
        ["笔记太多太乱，抓不住重点", "背了容易忘，需要高频提问抽查", "写报告/论文时表达不够专业", "做实操题或写代码时经常卡壳"],
    )
    q3 = st.radio(
        "3. 你平时使用 AI 工具最常干什么？",
        ["查资料和总结长文章", "润色写作和翻译", "排查报错和生成代码草稿", "聊天式互动问问题"],
    )
    q4 = st.radio(
        "4. 你更喜欢哪种学习反馈节奏？",
        ["一次给完整详细的教程", "一步步引导我思考，不要直接给答案", "给出关键提示词让我自己查证", "直接指出我的错误并给出改进版"],
    )
    q5 = st.radio(
        "5. 如果让你做一个课程大作业，你最看重哪个环节？",
        ["逻辑清晰、框架严谨", "视觉好看、容易展示", "功能实用、能真正跑通", "创意新颖、有自己的想法"],
    )
    q6 = st.radio(
        "6. 你每天能保持专注的自习时间大约是？",
        ["30分钟以内（适合碎片化快问快答）", "1～2小时（适合模块化学习）", "2小时以上（适合深度学习与项目实战）", "看截止日期，临考前集中突击"],
    )
    submitted = st.form_submit_button("🔍 查看我的诊断报告", type="primary")

if submitted:
    scores = {"总结提炼型": 60, "写作表达型": 60, "实战编程型": 60, "互动探究型": 60}

    if "类比" in q1 or "小测题" in q1:
        scores["互动探究型"] += 15
    if "大纲" in q1:
        scores["总结提炼型"] += 15
    if "代码" in q1:
        scores["实战编程型"] += 15

    if "重点" in q2:
        scores["总结提炼型"] += 18
    elif "抽查" in q2:
        scores["互动探究型"] += 18
    elif "论文" in q2:
        scores["写作表达型"] += 18
    else:
        scores["实战编程型"] += 18

    if "总结" in q3:
        scores["总结提炼型"] += 15
    elif "写作" in q3:
        scores["写作表达型"] += 15
    elif "代码" in q3:
        scores["实战编程型"] += 15
    else:
        scores["互动探究型"] += 15

    if "完整" in q4:
        scores["总结提炼型"] += 10
    elif "引导" in q4:
        scores["互动探究型"] += 10
    elif "改进版" in q4:
        scores["写作表达型"] += 10
    else:
        scores["实战编程型"] += 10

    if "严谨" in q5:
        scores["总结提炼型"] += 10
    elif "展示" in q5:
        scores["写作表达型"] += 10
    elif "跑通" in q5:
        scores["实战编程型"] += 10
    else:
        scores["互动探究型"] += 10

    top_type = max(scores, key=scores.get)

    advice_map = {
        "总结提炼型": (
            "你擅长从宏观把握知识结构，适合把 AI 当成**超级整理秘书**。",
            "推荐使用方式：上传长文档/笔记 → 让 AI 生成三层大纲、对比表格和考前复习清单。",
        ),
        "写作表达型": (
            "你注重语言质量与逻辑呈现，适合把 AI 当成**一对一写作教练**。",
            "推荐使用方式：先写初稿 → 使用本平台的【作文分析助手】查词频与句长 → 再让 AI 做针对性学术润色。",
        ),
        "实战编程型": (
            "你属于“做中学”的高效行动派，适合把 AI 当成**结对编程搭档**。",
            "推荐使用方式：先运行跑通最小原型 → 遇到报错贴代码+错误信息定位原因 → 让 AI 解释核心原理。",
        ),
        "互动探究型": (
            "你在问答和反馈中吸收最快，适合把 AI 当成**苏格拉底式私教**。",
            "推荐使用方式：让 AI 扮演老师出选择题考你，或采用费曼学习法由你复述概念让 AI 挑错。",
        ),
    }

    st.divider()
    st.success(f"### 你的主导 AI 学习风格是：**{top_type}**")
    st.markdown(advice_map[top_type][0])
    st.info(advice_map[top_type][1])

    cats = list(scores.keys())
    vals = list(scores.values())
    fig = go.Figure(
        data=go.Scatterpolar(
            r=vals + [vals[0]],
            theta=cats + [cats[0]],
            fill="toself",
            line_color="#0f766e",
            fillcolor="rgba(15, 118, 110, 0.25)",
        )
    )
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 115])),
        showlegend=False,
        height=380,
    )
    st.plotly_chart(fig, use_container_width=True)
