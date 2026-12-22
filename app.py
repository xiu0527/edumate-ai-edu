import streamlit as st

st.set_page_config(
    page_title="EduMate · AI与教育辅助学习工作台",
    page_icon="🎓",
    layout="wide",
)

st.title("🎓 EduMate：AI与教育辅助学习工作台")
st.markdown(
    "面向大学生的 **AI 赋能学习平台**，集成文本分析、复习规划、学习风格自测与高效 Prompt 模板库，"
    "帮助你更科学、高效地完成课程学习与写作。"
)

st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    st.info("### ✍️ 作文分析助手\n粘贴中英文文章或上传 `.txt`，自动生成字词统计、评分雷达图、高频词分布与修改建议。")
with col2:
    st.success("### 📅 学习规划器\n输入考试日期、当前基础与章节列表，自动生成按天复习计划表，支持一键导出 CSV。")
with col3:
    st.warning("### 🧭 AI学习风格自测\n完成 6 道轻量选择题，诊断你的学习偏好并推荐最适合的 AI 辅助工具组合。")

st.caption("👈 请在左侧导航栏切换不同功能模块。")

st.divider()

st.subheader("📚 高校常见学习场景 Prompt 模板库")
st.markdown("使用通用 AI 工具时，直接复制下方模板并替换 `【】` 中的内容，回答质量会明显提升。")

category = st.selectbox(
    "选择学习场景",
    ["全部", "论文与写作", "课程复习", "编程与实验", "外语学习"],
)

prompts = [
    {
        "category": "论文与写作",
        "title": "段落学术润色",
        "desc": "保留原意，让表达更正式、逻辑更连贯。",
        "template": "请帮我将下面这段课程论文草稿改写得更具学术性，保持原意不变，优化句式衔接，并在最后用列表说明你修改了哪些地方：\n【在这里粘贴你的段落】",
    },
    {
        "category": "论文与写作",
        "title": "论文大纲拆解",
        "desc": "快速梳理文献综述或课程报告结构。",
        "template": "我正在写一篇关于【主题名称】的大学课程论文，目标字数【字数】。请帮我设计一个清晰的三级标题大纲，并注明每一节需要重点论证的核心观点。",
    },
    {
        "category": "课程复习",
        "title": "费曼学习法概念讲解",
        "desc": "把复杂知识点用大白话讲透。",
        "template": "请用通俗易懂的语言和生活中的类比，向大一学生解释【概念名称】。讲解完后，请出 3 道选择题考考我是否真的理解了。",
    },
    {
        "category": "课程复习",
        "title": "考前重点提纲生成",
        "desc": "把杂乱笔记整理成高频考点。",
        "template": "以下是我的课堂笔记内容：\n【粘贴笔记】\n请帮我提炼出 5 个最可能考到的核心知识点，并整理成“概念-原理-易错点”的对比表格。",
    },
    {
        "category": "编程与实验",
        "title": "代码报错排查",
        "desc": "定位 Python 报错原因并学会怎么改。",
        "template": "我在运行下面这段 Python 代码时遇到了报错：\n代码：\n【粘贴代码】\n报错信息：\n【粘贴报错】\n请告诉我报错原因、如何修改，并给出修改后的完整代码。",
    },
    {
        "category": "外语学习",
        "title": "四六级/雅思作文批改",
        "desc": "从词汇、语法、衔接三方面打分。",
        "template": "请扮演英语写作老师，从语法准确性、词汇丰富度和逻辑连贯性三个维度批改下面这篇作文（满分15分），给出具体修改建议和一份高分范文对比：\n【粘贴英文作文】",
    },
]

filtered = prompts if category == "全部" else [p for p in prompts if p["category"] == category]

for p in filtered:
    with st.expander(f"【{p['category']}】{p['title']} —— {p['desc']}"):
        st.code(p["template"], language="text")

st.divider()
st.markdown(
    "<div style='text-align:center;color:gray;font-size:14px;'>"
    "EduMate · Python 与 AI 教育主题课程设计作品"
    "</div>",
    unsafe_allow_html=True,
)
