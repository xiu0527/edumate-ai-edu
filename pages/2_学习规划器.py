from datetime import date, timedelta
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="学习规划器 · EduMate", page_icon="📅", layout="wide")

st.title("📅 个性化学习与复习规划器")
st.markdown("输入你的目标课程、考试日期和章节列表，系统将自动生成可执行的复习计划表，并支持导出为 Excel 可直接打开的 CSV 文件。")

col1, col2 = st.columns(2)
with col1:
    course_name = st.text_input("目标课程 / 考试名称", value="Python 程序设计期末考")
    exam_date = st.date_input("目标考试 / 截止日期", value=date.today() + timedelta(days=14))
    level = st.radio("当前基础自评", ["零基础/较薄弱", "掌握基本概念", "基础较好/冲刺高分"], index=1, horizontal=True)
with col2:
    daily_hours = st.slider("每天可用学习时长（小时）", min_value=0.5, max_value=8.0, value=2.5, step=0.5)
    raw_topics = st.text_area(
        "复习章节/任务清单（每行一个）",
        value="基础语法与数据类型\n函数与模块封装\n文件读写与异常处理\npandas 数据分析与清洗\n可视化图表与项目实战\n真题模拟与错题复盘",
        height=140,
    )

days_left = (exam_date - date.today()).days

if days_left <= 0:
    st.warning("考试日期需要晚于今天，请重新选择日期。")
else:
    st.info(f"⏳ 距离 **{course_name}** 还有 **{days_left}** 天，预计累计可用学习时间 **{days_left * daily_hours:.1f} 小时**。")

if st.button("✨ 生成复习计划表", type="primary") and days_left > 0:
    topics = [t.strip() for t in raw_topics.split("\n") if t.strip()]
    if not topics:
        st.warning("请至少输入一个章节或学习任务。")
    else:
        if level == "零基础/较薄弱":
            phase_weights = {"概念精学": 0.50, "专项练习": 0.30, "复盘总结": 0.20}
        elif level == "掌握基本概念":
            phase_weights = {"概念精学": 0.30, "专项练习": 0.45, "复盘总结": 0.25}
        else:
            phase_weights = {"概念精学": 0.15, "专项练习": 0.45, "复盘总结": 0.40}

        plan_rows = []
        for i in range(days_left):
            current_day = date.today() + timedelta(days=i + 1)
            progress = (i + 1) / days_left
            if progress <= phase_weights["概念精学"]:
                stage = "第一阶段：概念精学"
                action = "梳理核心定义，配合 AI 生成类比解释与思维导图"
            elif progress <= phase_weights["概念精学"] + phase_weights["专项练习"]:
                stage = "第二阶段：专项练习"
                action = "完成对应习题与实操任务，记录报错或卡壳点"
            else:
                stage = "第三阶段：复盘冲刺"
                action = "重做错题、自测核心考点并进行模拟演练"

            topic = topics[i % len(topics)]
            plan_rows.append(
                {
                    "日期": current_day.strftime("%Y-%m-%d"),
                    "复习阶段": stage,
                    "当日重点章节": topic,
                    "建议时长(小时)": daily_hours,
                    "学习策略建议": action,
                }
            )

        df_plan = pd.DataFrame(plan_rows)

        st.subheader("🗓️ 专属复习计划表")
        st.dataframe(df_plan, use_container_width=True, hide_index=True)

        csv_bytes = df_plan.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 下载计划表（CSV，Excel 可直接打开）",
            data=csv_bytes,
            file_name=f"{course_name}_复习计划.csv",
            mime="text/csv",
        )

        c_left, c_right = st.columns(2)
        with c_left:
            st.subheader("各阶段时间分配")
            stage_sum = df_plan.groupby("复习阶段", as_index=False)["建议时长(小时)"].sum()
            fig_pie = px.pie(stage_sum, names="复习阶段", values="建议时长(小时)", hole=0.4)
            st.plotly_chart(fig_pie, use_container_width=True)
        with c_right:
            st.subheader("各章节累计投入时长")
            topic_sum = df_plan.groupby("当日重点章节", as_index=False)["建议时长(小时)"].sum()
            fig_bar = px.bar(topic_sum, x="当日重点章节", y="建议时长(小时)", color="当日重点章节")
            fig_bar.update_layout(showlegend=False)
            st.plotly_chart(fig_bar, use_container_width=True)
