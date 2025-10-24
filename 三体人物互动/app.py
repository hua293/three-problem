import streamlit as st
import time
import datetime

# 页面配置
st.set_page_config(page_title="罗辑命运模拟器", page_icon="🔫", layout="wide")
st.title("🔫 罗辑：从浪荡学者到执剑人")
st.subheader("——《三体》人物互动文案页")

# 初始化session state
if 'current_step' not in st.session_state:
    st.session_state.current_step = 0
if 'choices' not in st.session_state:
    st.session_state.choices = {}
if 'countdown_start_time' not in st.session_state:
    st.session_state.countdown_start_time = None
if 'temp_choice3' not in st.session_state:
    st.session_state.temp_choice3 = None
if 'confirmed' not in st.session_state:
    st.session_state.confirmed = {1: False, 2: False, 3: False}


def reset_game():
    st.session_state.current_step = 0
    st.session_state.choices = {}
    st.session_state.countdown_start_time = None
    st.session_state.temp_choice3 = None
    st.session_state.confirmed = {1: False, 2: False, 3: False}


# ---------------------- 步骤0：游戏初始界面 ----------------------
if st.session_state.current_step == 0:
    st.write("你现在是罗辑：一个玩世不恭的天体物理学家学家，刚被史强‘请’到联合国。")
    if st.button("开始你的命运", key="step0_start"):
        st.session_state.current_step = 1
        st.rerun()

# ---------------------- 步骤1：面壁者任命 ----------------------
if st.session_state.current_step == 1:
    st.divider()
    st.subheader("【节点1：面壁者的枷锁】")
    st.write("联合国大会上，你被突然任命为‘面壁者’，全场注视着你。")

    choice1 = st.radio(
        "你的选择是？",
        ["当场拒绝，说自己就是个混日子的学者", "沉默接受，先搞清楚怎么回事"],
        key="step1_choice"
    )

    if st.button("确认选择", key="step1_confirm"):
        st.session_state.choices['step1'] = choice1
        st.session_state.confirmed[1] = True

        if choice1 == "当场拒绝，说自己就是个混日子的学者":
            st.error("→ 你被史强强行‘护送’到面壁者基地，你的‘拒绝’被解读为‘战略伪装’。")
            with st.expander("罗辑的内心OS"):
                st.write("""
                麦克风的金属味还粘在嘴唇上，我盯着主席台上那行"面壁者罗辑"的金字，突然想笑。

                上周还在给学生吹牛逼说"宇宙社会学就是哄小孩的"，今天就成了人类文明的防火墙？史强那老小子在台下挤眉弄眼，我知道他心里想的是"这混球装得还挺像"。

                可当厚重的合金门在身后关上时，后颈的冷汗突然冒了出来。他们要的不是罗辑，是一个能把三体人骗到崩溃的疯子——而我，连自己的房贷都骗不过银行。

                早知道当年就不该选修心理学，现在倒好，全世界都等着看我表演"我疯了但我没完全疯"。
                """)
        else:
            st.info("→ 你坐在面壁者的席位上，第一次意识到：这个玩笑，开得太大了。")
            with st.expander("罗辑的内心OS"):
                st.write("""
                掌声像潮水退潮时的浪，一层叠一层拍在耳膜上。我数着天花板上的吊灯——7盏，够吊死七个像我这样的骗子。

                萨伊秘书长的眼镜反着光，她说"只有选择你，因为你是宇宙社会学的提出者"。扯淡，那不过是我泡妞时编的浪漫说辞："整个宇宙都是一座黑暗森林，而你是唯一的萤火虫"。

                手指抠紧了西装裤口袋里的打火机，金属壳硌着掌心。突然想起昨晚和酒吧老板娘的赌局："下次见我，我要么成了救世主，要么成了阶下囚"。看来我赢了，只是这赌注大得能压垮太阳系。

                当他们说"面壁者有权调动全球资源"时，我突然很想点根烟——不是为了耍帅，是怕手抖得太明显。
                """)

    if st.session_state.confirmed[1]:
        if st.button("继续前进 →", key="step1_next"):
            st.session_state.current_step = 2
            st.rerun()

# ---------------------- 步骤2：庄颜的出现 ----------------------
if st.session_state.current_step == 2:
    st.divider()
    st.subheader("【节点2：庄颜的礼物】")
    st.write("你向联合国要了一个符合想象的女孩，庄颜出现在你面前。")

    choice2 = st.radio(
        "你会？",
        ["把她当成面壁计划的伪装工具", "动了真心，想和她过普通人的日子"],
        key="step2_choice"
    )

    if st.button("确认选择", key="step2_confirm"):
        st.session_state.choices['step2'] = choice2
        st.session_state.confirmed[2] = True

        if choice2 == "把她当成面壁计划的伪装工具":
            st.warning("→ 你用庄颜做掩护，暗中推演黑暗森林法则，但夜里会盯着她的睡颜发呆。")
            with st.expander("罗辑的日记（节选）"):
                st.write("""
                3月17日 晴  
                她今天问我，为什么总在凌晨三点看星图。我说"科学家的职业病"，她笑着把热牛奶放在我手边，指尖擦过我的手背时，我差点把刚推算出的公式擦掉。

                联合国的密函夹在《星空摄影入门》里："庄颜的存在已让三体舰队产生误判"。很好，这出戏演得越来越像真的了。

                可深夜整理观测数据时，总会看到她画的小太阳——贴在我的电脑边框上，蜡笔颜色褪得厉害。我该提醒自己：这一切都是战略伪装，包括她睡着时蹭在我肩膀上的头发，包括她哼跑调的《小星星》。

                5月2日 阴  
                破壁人二号的威胁信混在她的画册里，红色墨水像血。我把信烧在烟灰缸里，她进来时正好看到灰烬，问我是不是在烤棉花糖。

                "嗯，"我搂过她的腰，"可惜烤糊了。"她的发香混着灰烬味钻进鼻子，突然很怕这伪装哪天会变成真的——怕我再也分不清，是在骗三体人，还是在骗自己。

                床头柜的抽屉里，藏着给她买的戒指。我告诉自己：等战争结束，就说是道具。
                """)
        else:
            st.success("→ 你带着庄颜隐居，直到三体人的破壁警告传来，你才明白：普通人的日子，是奢侈品。")
            with st.expander("罗辑的日记（节选）"):
                st.write("""
                7月9日 雨  
                阿尔卑斯的木屋漏了点雨，庄颜在壁炉前烤面包，黄油味混着松木香气，让我忘了自己的名字。

                她不知道我是面壁者，只当我是个研究星星的怪人。昨天教她认猎户座，她指着参宿四说"像颗快要融化的糖"，我突然想把所有星图都烧掉——管他什么黑暗森林，我只想守着这壁炉过一辈子。

                夜里她枕在我胳膊上，说想要个孩子。我摸着她的头发没说话，枕头下的紧急通讯器硌得骨头疼。联合国的加密信息三天前就到了："三体第一舰队已抵达奥尔特星云"，可我只想假装没看见。

                10月12日 雪  
                水滴突破木星防线的警报，是在给她切生日蛋糕时响起的。奶油沾在她鼻尖上，我盯着突然亮起的全息投影，手开始不受控制地抖。

                "怎么了？"她抬头问我，眼里的烛光晃得我心疼。原来所谓的普通人日子，从来都不是我的权利——我偷来的这两年，早该还了。

                她睡着后，我收拾了行李。在她的画板背面，我写下："等我回来，教你看真正安全的星星"。其实我知道，宇宙里根本没有安全的地方，除非有人把危险挡在门外。
                """)

    if st.session_state.confirmed[2]:
        if st.button("面对最终抉择 →", key="step2_next"):
            st.session_state.current_step = 3
            st.session_state.countdown_start_time = datetime.datetime.now()
            st.session_state.temp_choice3 = None
            st.rerun()

# ---------------------- 步骤3：执剑人的抉择（基于时间的倒计时） ----------------------
if st.session_state.current_step == 3:
    st.divider()
    st.subheader("【终局：执剑人的最后5秒】")
    st.write("你坐在地下掩体里，手放在引力波按钮上，三体探测器已经抵达太阳系。")

    # 样式设置
    st.markdown("""
        <style>
        .countdown {
            font-size: 36px;
            color: #ff4b4b;
            font-weight: bold;
            text-align: center;
            margin: 20px 0;
            padding: 20px;
            border: 2px solid #ff4b4b;
            border-radius: 10px;
            background-color: #fff5f5;
        }
        .choice-container {
            margin: 20px 0;
            padding: 15px;
            background-color: #f0f2f6;
            border-radius: 8px;
        }
        </style>
    """, unsafe_allow_html=True)

    # 选择区域
    st.markdown('<div class="choice-container">', unsafe_allow_html=True)
    st.subheader("你的最终决定：")
    temp_choice = st.radio(
        "",
        ["按下按钮，同归于尽", "犹豫3秒，放下手"],
        key="step3_choice",
        index=0 if st.session_state.temp_choice3 is None else
        (0 if st.session_state.temp_choice3 == "按下按钮，同归于尽" else 1)
    )
    st.session_state.temp_choice3 = temp_choice
    st.markdown('</div>', unsafe_allow_html=True)

    # 倒计时逻辑 - 基于实际时间计算
    countdown_placeholder = st.empty()

    if st.session_state.countdown_start_time:
        elapsed = (datetime.datetime.now() - st.session_state.countdown_start_time).total_seconds()
        remaining = max(0, 5 - int(elapsed))

        if remaining > 0:
            # 倒计时进行中
            countdown_placeholder.markdown(f'<div class="countdown">{remaining} 秒</div>', unsafe_allow_html=True)
            st.info(f"⏳ 剩余决策时间：{remaining}秒")

            # 自动刷新（每0.5秒刷新一次）
            time.sleep(0.5)
            st.rerun()
        else:
            # 倒计时结束
            countdown_placeholder.markdown('<div class="countdown">时间到！请确认选择</div>', unsafe_allow_html=True)
            st.warning("⚠️ 倒计时结束！请确认你的最终选择")

            if st.button("确认最终选择", key="step3_final", type="primary"):
                st.session_state.choices['step3'] = st.session_state.temp_choice3
                st.session_state.current_step = 4
                st.rerun()
    else:
        # 初始化倒计时
        st.session_state.countdown_start_time = datetime.datetime.now()
        st.rerun()

# ---------------------- 步骤4：结局展示 ----------------------
if st.session_state.current_step == 4:
    st.divider()
    st.subheader("【你的命运结局】")

    choice3 = st.session_state.choices.get('step3', "未选择")

    if choice3 == "按下按钮，同归于尽":
        st.balloons()
        st.success("## 🌟 威慑纪元开创者")
        st.write("→ 引力波广播启动，三体星系坐标暴露。你看着屏幕里的光，笑了：我兑现了对庄颜的承诺。")
        with st.expander("执剑人的最后一句话"):
            st.write("""
            "宇宙里没有仁慈的位置，但人类该有选择——哪怕是选择毁灭。"

            **结局分析**：你选择了为人类争取独立自主的权利，以坚定的威慑建立了新的平衡。
            虽然手上沾满了两个文明的鲜血，但人类获得了真正的自由。
            """)
    else:
        st.error("## 💔 人类的罪人")
        st.write("→ 你放下了手，三体舰队入侵，人类成为澳大利亚的囚徒。你看着庄颜的照片，说：我输了。")
        with st.expander("罗辑的忏悔"):
            st.write("""
            "我以为'爱'能当盾牌，却忘了黑暗森林里，只有枪管用。"

            **结局分析**：你被感情所困，在关键时刻犹豫不决。
            虽然保全了暂时的和平，但人类失去了自主权，成为了三体人的附属文明。
            """)

    # 选择回顾
    st.divider()
    st.subheader("📝 你的选择回顾")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("**面壁者任命**")
        st.info(st.session_state.choices.get('step1', '未选择'))

    with col2:
        st.write("**庄颜的选择**")
        st.info(st.session_state.choices.get('step2', '未选择'))

    with col3:
        st.write("**最终抉择**")
        st.info(st.session_state.choices.get('step3', '未选择'))

    if st.button("🔄 重新开始命运", key="step4_reset", on_click=reset_game):
        st.rerun()

# ---------------------- 创作说明 ----------------------
st.divider()
st.write("### 创作说明")
st.write("""
与原著情节略有差异
""")