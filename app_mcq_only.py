import random
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="소프트웨어공학 연습문제 120제 (객관식 전용)",
    page_icon="📝",
    layout="wide",
)

MCQ_BANK = [
    {
        "chapter": "Ch03. 계획",
        "tag": "2025 경간부후보",
        "question": "다음 중 소프트웨어 개발 계획 단계에서 도출해야 할 중요한 2가지 요소로 가장 올바른 것은?",
        "answer": "비용과 일정",
        "options": [
            "비용과 일정",
            "시간과 일정",
            "자원과 도구",
            "비용과 자원",
        ],
        "explanation": "소프트웨어 개발 계획 단계에서는 프로젝트 수행에 필요한 비용과 일정을 산정하고 수립하는 것이 핵심입니다.",
        "option_explanations": {
            "비용과 일정": "정답입니다. 개발 계획 단계에서 프로젝트 수행 비용과 일정을 산정해 기준선을 세웁니다.",
            "시간과 일정": "시간과 일정이 겹치는 표현이며, 계획 단계의 핵심 산출 요소는 비용과 일정입니다.",
            "자원과 도구": "개발 자원·도구 선정도 중요하지만, 계획 단계에서 도출하는 핵심 2대 요소는 비용과 일정입니다.",
            "비용과 자원": "비용 외에 프로젝트 기간을 확정하는 일정 산정이 함께 도출되어야 합니다.",
        },
    },
    {
        "chapter": "Ch03. 계획",
        "tag": "정보처리기사 변형",
        "question": "COCOMO 모델 중 기관 내부에서 개발된 중소 규모의 소프트웨어로 5만 라인 이하의 업무·과학기술용 소프트웨어에 적합한 유형은?",
        "answer": "Organic",
        "options": [
            "Organic",
            "Embedded",
            "Semi-Embedded",
            "Semi-Detached",
        ],
        "explanation": "Organic(단순형)은 50 KDSI(5만 라인) 이하의 비교적 소규모·단순 업무용 소프트웨어에 적합합니다.",
        "option_explanations": {
            "Organic": "정답입니다. 50 KDSI(5만 라인) 이하의 비교적 단순·소규모 업무 및 과학기술용 SW에 적합합니다.",
            "Embedded": "300 KDSI 이상이고 하드웨어와 강하게 결합된 실시간 제어 시스템에 해당합니다.",
            "Semi-Embedded": "COCOMO의 표준 기본 유형 명칭이 아닙니다.",
            "Semi-Detached": "50~300 KDSI 규모이며 트랜잭션 처리나 혼합 특성을 가진 중간형 프로젝트에 적합합니다.",
        },
    },
    {
        "chapter": "Ch03. 계획",
        "tag": "2025 경간부후보",
        "question": "기능 점수 산출 항목 설명 중 올바른 것을 모두 고른 것은? (가) 외부 입력: 내부 파일 내용에 영향을 주는 사용자·제어 입력을 트랜잭션 단위로 카운트 (나) 외부 조회: 계산·통계·그래프·최종 보고서 등 외부 출력 제공 카운트 (다) 내부 논리 파일: 생성·사용·관리되는 사용자 데이터 및 제어 정보 그룹 카운트 (라) 외부 인터페이스 파일: 시스템 간 전달·공유되는 파일 카운트",
        "answer": "(가), (다), (라)",
        "options": [
            "(가), (다)",
            "(가), (다), (라)",
            "(나), (다), (라)",
            "(가), (나), (다), (라)",
        ],
        "explanation": "(가) EI, (다) ILF, (라) EIF 설명이 옳습니다. 계산·통계·파생 보고서 산출은 외부 출력(EO)에 해당합니다.",
        "option_explanations": {
            "(가), (다)": "(라) 외부 인터페이스 파일(EIF) 설명도 맞으므로 누락된 선택지입니다.",
            "(가), (다), (라)": "정답입니다. (가) EI, (다) ILF, (라) EIF가 정확하며 (나)의 계산·통계·보고서는 외부 출력(EO) 설명입니다.",
            "(나), (다), (라)": "(나)는 외부 조회(EQ)가 아니라 외부 출력(EO)에 가까운 설명입니다.",
            "(가), (나), (다), (라)": "(나)가 잘못된 설명이므로 전체 포함 선택지는 오답입니다.",
        },
    },
    {
        "chapter": "Ch03. 계획",
        "tag": "정보처리기사 변형",
        "question": "비용 예측을 위한 기능 점수 방법에 대한 설명 중 가장 옳지 않은 것은?",
        "answer": "기능 점수는 원시 코드의 구현에 이용되는 프로그래밍 언어에 종속적이다.",
        "options": [
            "기능 점수는 원시 코드의 구현에 이용되는 프로그래밍 언어에 종속적이다.",
            "경험을 바탕으로 단순, 보통, 복잡한 정도에 따라 가중치를 부여한다.",
            "프로젝트의 영향도와 가중치의 합을 이용해 실질 기능 점수를 계산한다.",
            "입력, 출력, 질의, 파일, 인터페이스의 개수로 소프트웨어의 규모를 표현한다.",
        ],
        "explanation": "기능 점수(FP)는 구현 프로그래밍 언어나 기술에 독립적으로 사용자 관점의 기능 규모를 측정합니다.",
        "option_explanations": {
            "기능 점수는 원시 코드의 구현에 이용되는 프로그래밍 언어에 종속적이다.": "정답(옳지 않은 설명)입니다. 기능 점수(FP)는 구현 언어나 기술 스택과 무관하게 기능 규모를 측정합니다.",
            "경험을 바탕으로 단순, 보통, 복잡한 정도에 따라 가중치를 부여한다.": "맞는 설명입니다. 기능 유형별 복잡도(단순·보통·복잡)에 따라 가중치를 적용합니다.",
            "프로젝트의 영향도와 가중치의 합을 이용해 실질 기능 점수를 계산한다.": "맞는 설명입니다. 미조정 기능점수(UFP)에 기술적 복잡도/영향도 보정을 반영해 FP를 산출합니다.",
            "입력, 출력, 질의, 파일, 인터페이스의 개수로 소프트웨어의 규모를 표현한다.": "맞는 설명입니다. EI, EO, EQ, ILF, EIF 등 기능 항목 수를 기반으로 규모를 산출합니다.",
        },
    },
    {
        "chapter": "Ch03. 계획",
        "tag": "2025 군무원",
        "question": "기능 점수 산정 방법에 대한 설명 중 가장 적절하지 않은 것은?",
        "answer": "측정의 일관성을 유지하기 위해 개발 기술, 개발 방법, 품질 수준 등을 고려하지 않는다.",
        "options": [
            "측정의 일관성을 유지하기 위해 개발 기술, 개발 방법, 품질 수준 등을 고려하지 않는다.",
            "소프트웨어 규모를 측정하는 방법이다.",
            "소프트웨어의 요구사항 복잡도를 측정한다.",
            "사용자 관점이 아닌 구현 관점의 요구 기능을 정량적으로 산정한다.",
        ],
        "explanation": "기능 점수 산정에서는 보정 계수 등을 통해 시스템 특성·품질·연계 수준 등 환경 요인을 반영합니다.",
        "option_explanations": {
            "측정의 일관성을 유지하기 위해 개발 기술, 개발 방법, 품질 수준 등을 고려하지 않는다.": "정답(적절하지 않은 설명)입니다. 기능 점수 산정에서는 시스템 특성·환경·품질 요인 등을 함께 반영합니다.",
            "소프트웨어 규모를 측정하는 방법이다.": "맞는 설명입니다. 기능 단위로 소프트웨어의 기능적 규모를 정량화합니다.",
            "소프트웨어의 요구사항 복잡도를 측정한다.": "맞는 설명입니다. 입출력·파일 연계 등 기능 구성의 복잡도를 반영합니다.",
            "사용자 관점이 아닌 구현 관점의 요구 기능을 정량적으로 산정한다.": "제시된 선택지 기준으로는 해당 보기 외의 항목이 적절하지 않은 설명으로 출제되었습니다.",
        },
    },
]


def build_mcq_session(chapter="전체", count=None):
    pool = list(MCQ_BANK) if chapter == "전체" else [x for x in MCQ_BANK if x["chapter"] == chapter]
    random.shuffle(pool)
    target_count = len(pool) if count is None else min(count, len(pool))
    picked = pool[:target_count]

    session_items = []
    for i, item in enumerate(picked, start=1):
        opts = list(item["options"])
        random.shuffle(opts)
        session_items.append({
            "q_num": i,
            "chapter": item["chapter"],
            "tag": item["tag"],
            "question": item["question"],
            "answer": item["answer"],
            "options": opts,
            "explanation": item["explanation"],
            "option_explanations": item.get("option_explanations", {}),
        })

    st.session_state.mcq_items = session_items
    st.session_state.mcq_user = {}
    st.session_state.mcq_graded_map = {}
    st.session_state.mcq_all_graded = False
    st.session_state.mcq_current_q = 1
    st.session_state.mcq_nav_open = True
    st.session_state.mcq_seed = random.randint(10000, 99999)


if "mcq_items" not in st.session_state:
    build_mcq_session("전체")
if "mcq_nav_open" not in st.session_state:
    st.session_state.mcq_nav_open = True
if "mcq_single_mode" not in st.session_state:
    st.session_state.mcq_single_mode = True

circle_nums = ["①", "②", "③", "④"]


def is_q_graded(qn: int) -> bool:
    return bool(st.session_state.mcq_all_graded or st.session_state.mcq_graded_map.get(qn, False))


def get_q_color_state(q: dict) -> str:
    qn = q["q_num"]
    if is_q_graded(qn):
        return "correct" if st.session_state.mcq_user.get(qn) == q["answer"] else "wrong"
    if qn in st.session_state.mcq_user:
        return "answered"
    return "unanswered"


def grade_single_question(qn: int):
    if qn in st.session_state.mcq_user:
        st.session_state.mcq_graded_map[qn] = True


def grade_all_questions():
    st.session_state.mcq_all_graded = True
    for q in st.session_state.mcq_items:
        st.session_state.mcq_graded_map[q["q_num"]] = True


def go_to_q(target_n: int):
    total = len(st.session_state.mcq_items)
    if total > 0:
        st.session_state.mcq_current_q = max(1, min(total, target_n))


def build_panel_fill_css(items: list[dict], seed: int, cur_q: int) -> str:
    color_styles = {
        "correct": ("#16a34a", "#15803d", "#ffffff"),
        "wrong": ("#dc2626", "#b91c1c", "#ffffff"),
        "answered": ("#2563eb", "#1d4ed8", "#ffffff"),
    }
    rules = []
    for q in items:
        qn = q["q_num"]
        state = get_q_color_state(q)
        k = f"side_jump_{seed}_{qn}"
        is_cur = qn == cur_q

        sel_bases = [
            f'[class*="st-key-{k}"] button',
            f'[class*="st-key-{k}"] [data-testid^="stBaseButton"]',
            f'button[id*="{k}"]',
        ]
        joined = ",\n".join(sel_bases)
        joined_hover = ",\n".join(f"{s}:hover" for s in sel_bases)

        if state in color_styles:
            bg, hover_bg, fg = color_styles[state]
            border_val = "2.5px solid #facc15" if is_cur else f"1.5px solid {hover_bg}"
            rules.append(
                f"""
                {joined} {{
                    background-color: {bg} !important;
                    background: {bg} !important;
                    color: {fg} !important;
                    border: {border_val} !important;
                }}
                {joined} *,
                {joined} p,
                {joined} span {{
                    color: {fg} !important;
                }}
                {joined_hover} {{
                    background-color: {hover_bg} !important;
                    background: {hover_bg} !important;
                    color: {fg} !important;
                }}
                """
            )
        elif is_cur:
            rules.append(
                f"""
                {joined} {{
                    border: 2.5px solid #f59e0b !important;
                    box-shadow: 0 0 0 1px rgba(245, 158, 11, 0.45) !important;
                }}
                """
            )
    return "<style>" + "\n".join(rules) + "</style>"


chapters = ["전체"] + sorted({x["chapter"] for x in MCQ_BANK})

with st.sidebar:
    st.header("⚙️ 객관식 문제 설정")
    st.caption(f"등록 문항 수: {len(MCQ_BANK)}문항 · 보기(①~④) 랜덤 셔플")

    sel_ch = st.selectbox("단원 선택", chapters)
    max_cnt = len(MCQ_BANK) if sel_ch == "전체" else len([x for x in MCQ_BANK if x["chapter"] == sel_ch])
    sel_cnt = st.slider("출제 문항 수", min_value=1, max_value=max(1, max_cnt), value=max(1, max_cnt), step=1)

    if st.button("🔀 새 객관식 시험지 생성", use_container_width=True, type="primary"):
        build_mcq_session(sel_ch, sel_cnt)
        st.rerun()

    st.divider()
    view_choice = st.radio(
        "풀이 화면 모드",
        ["한 문항씩 풀기", "전체 목록 보기"],
        index=0 if st.session_state.mcq_single_mode else 1,
    )
    st.session_state.mcq_single_mode = view_choice == "한 문항씩 풀기"

    done_cnt = len(st.session_state.mcq_user)
    tot_cnt = len(st.session_state.mcq_items)
    st.metric("응답 현황", f"{done_cnt} / {tot_cnt}")
    st.progress(done_cnt / tot_cnt if tot_cnt else 0)
    wrong_only = st.checkbox("오답만 보기 (채점된 문항 기준)", value=False)

    st.divider()
    if st.button("✅ 전체 문제 한 번에 채점", use_container_width=True):
        grade_all_questions()
        st.rerun()

st.title("📝 소프트웨어공학 연습문제 (객관식 전용)")
st.write("**한 문항씩 집중 풀이**와 오른쪽 번호 이동 패널의 **채점·응답 상태 색상 표시**를 지원하는 학습용 앱입니다.")

cur_q_num = st.session_state.mcq_current_q
total_session_q = len(st.session_state.mcq_items)
if total_session_q > 0 and (cur_q_num < 1 or cur_q_num > total_session_q):
    cur_q_num = 1
    st.session_state.mcq_current_q = 1

st.markdown("""
<style>
[class*="st-key-side_jump_"] button,
button[id*="side_jump_"] {
    padding: 0.25rem 0.1rem !important;
    min-height: 2.05rem !important;
    height: 2.05rem !important;
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    line-height: 1 !important;
    white-space: nowrap !important;
}
[class*="st-key-side_jump_"] button p,
button[id*="side_jump_"] p {
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    line-height: 1 !important;
    margin: 0 !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown(build_panel_fill_css(st.session_state.mcq_items, st.session_state.mcq_seed, cur_q_num), unsafe_allow_html=True)

if st.session_state.mcq_nav_open:
    main_col, side_nav_col = st.columns([3.0, 1.8], gap="medium")
else:
    main_col, side_nav_col = st.columns([5.6, 0.55], gap="small")

with main_col:
    graded_total = sum(1 for q in st.session_state.mcq_items if is_q_graded(q["q_num"]))
    ok_total = sum(
        1 for q in st.session_state.mcq_items
        if is_q_graded(q["q_num"]) and st.session_state.mcq_user.get(q["q_num"]) == q["answer"]
    )
    mode_label = "한 문항씩 풀기" if st.session_state.mcq_single_mode else "전체 목록 보기"

    candidate_items = st.session_state.mcq_items
    if wrong_only:
        candidate_items = [
            q for q in candidate_items
            if not (is_q_graded(q["q_num"]) and st.session_state.mcq_user.get(q["q_num"]) == q["answer"])
        ]

    if st.session_state.mcq_single_mode and candidate_items:
        matched = [q for q in candidate_items if q["q_num"] == cur_q_num]
        display_items = matched if matched else [candidate_items[0]]
    else:
        display_items = candidate_items

    shown_q_num = display_items[0]["q_num"] if (st.session_state.mcq_single_mode and display_items) else cur_q_num
    st.caption(
        f"모드: {mode_label} · 채점 완료: {graded_total}문항 · 정답: {ok_total}문항 · "
        f"현재 문항: {shown_q_num:03d}번 / {total_session_q:03d}번"
    )

    if not display_items:
        st.info("표시할 문항이 없습니다. 오답만 보기 필터를 해제하거나 다른 문항을 선택해 주세요.")

    for q in display_items:
        qn = q["q_num"]
        chosen = st.session_state.mcq_user.get(qn)
        graded_now = is_q_graded(qn)
        correct = chosen == q["answer"]

        with st.container(border=True):
            top_l, top_r = st.columns([4.2, 1.5])
            with top_l:
                status_tag = (
                    "🟩 채점완료·정답" if (graded_now and correct)
                    else ("🟥 채점완료·오답" if graded_now
                    else ("🟦 답변 입력됨" if qn in st.session_state.mcq_user else "⬜ 미응답"))
                )
                st.markdown(f"### {qn:03d}. {q['question']}")
                st.caption(f"상태: `{status_tag}`")
            with top_r:
                st.caption(f"{q['chapter']} | `{q['tag']}`")

            labeled_opts = [f"{circle_nums[i]} {opt}" for i, opt in enumerate(q["options"])]
            cur_idx = q["options"].index(chosen) if chosen in q["options"] else None

            picked_label = st.radio(
                label=f"문항 {qn}",
                options=labeled_opts,
                index=cur_idx,
                key=f"mcq_{st.session_state.mcq_seed}_{qn}",
                label_visibility="collapsed",
                disabled=graded_now,
            )

            if picked_label is not None:
                st.session_state.mcq_user[qn] = picked_label.split(" ", 1)[1]

            act_c1, act_c2, act_c3, act_c4 = st.columns([1.6, 1.1, 1.1, 2.2])
            with act_c1:
                if not graded_now:
                    if st.button("⚡ 바로 채점", key=f"grade_now_{st.session_state.mcq_seed}_{qn}", use_container_width=True, type="primary"):
                        if qn not in st.session_state.mcq_user:
                            st.warning("보기를 먼저 선택해 주세요.")
                        else:
                            grade_single_question(qn)
                            st.rerun()
                else:
                    if st.button("↩️ 다시 풀기", key=f"re_q_{st.session_state.mcq_seed}_{qn}", use_container_width=True):
                        st.session_state.mcq_graded_map[qn] = False
                        st.session_state.mcq_all_graded = False
                        st.rerun()
            with act_c2:
                if st.session_state.mcq_single_mode:
                    if st.button("◀ 이전", key=f"card_prev_{st.session_state.mcq_seed}_{qn}", disabled=qn <= 1, use_container_width=True):
                        go_to_q(qn - 1)
                        st.rerun()
            with act_c3:
                if st.session_state.mcq_single_mode:
                    if st.button("다음 ▶", key=f"card_next_{st.session_state.mcq_seed}_{qn}", disabled=qn >= total_session_q, use_container_width=True):
                        go_to_q(qn + 1)
                        st.rerun()

            if graded_now:
                ans_symbol = circle_nums[q["options"].index(q["answer"])]
                if correct:
                    st.success(f"정답입니다! ({ans_symbol} {q['answer']})")
                else:
                    st.error(f"오답입니다. 정답은 **{ans_symbol} {q['answer']}** 입니다.")
                st.markdown("**📖 전체 선택지 해설**")
                opt_exps = q.get("option_explanations", {})
                for idx_o, opt_txt in enumerate(q["options"]):
                    sym = circle_nums[idx_o]
                    is_ans_opt = opt_txt == q["answer"]
                    is_user_opt = opt_txt == chosen
                    badges = []
                    if is_ans_opt:
                        badges.append("정답")
                    if is_user_opt:
                        badges.append("내 선택")
                    badge_str = f" `{' · '.join(badges)}`" if badges else ""
                    detail_exp = opt_exps.get(opt_txt, q["explanation"])
                    st.markdown(f"- **{sym} {opt_txt}**{badge_str}: {detail_exp}")
                st.info(f"**핵심 요약:** {q['explanation']}")

    st.divider()
    c1, c2, c3 = st.columns([1.2, 1.4, 1.4])
    with c1:
        if st.session_state.mcq_single_mode:
            if st.button("◀ 이전 문항", key="bot_prev_q", disabled=cur_q_num <= 1, use_container_width=True):
                go_to_q(cur_q_num - 1)
                st.rerun()
    with c2:
        if st.button("✅ 전체 채점하기", use_container_width=True, type="primary"):
            grade_all_questions()
            st.rerun()
    with c3:
        if st.session_state.mcq_single_mode and cur_q_num < total_session_q:
            if st.button("다음 문항 ▶", key="bot_next_q", use_container_width=True):
                go_to_q(cur_q_num + 1)
                st.rerun()
        elif st.button("🔄 전체 다시 풀기 (재셔플)", use_container_width=True):
            build_mcq_session(sel_ch, sel_cnt)
            st.rerun()

with side_nav_col:
    st.markdown('<div id="sticky-nav-anchor"></div>', unsafe_allow_html=True)
    with st.container(border=True):
        if not st.session_state.mcq_nav_open:
            if st.button("◀", key="expand_nav_btn", help="문제번호 이동 패널 펼치기", use_container_width=True):
                st.session_state.mcq_nav_open = True
                st.rerun()
        else:
            hdr_l, hdr_r = st.columns([3.5, 1])
            with hdr_l:
                st.markdown("**🧭 문제번호 이동**")
            with hdr_r:
                if st.button("▶", key="collapse_nav_btn", help="문제번호 이동 패널 접기", use_container_width=True):
                    st.session_state.mcq_nav_open = False
                    st.rerun()

            st.caption("채점: `초록` 정답 · `빨강` 오답 / 미채점: `파랑` 입력 · `회색` 미응답")

            q_nums = [q["q_num"] for q in st.session_state.mcq_items]
            solved_nums = [n for n in q_nums if n in st.session_state.mcq_user]
            unsolved_nums = [n for n in q_nums if n not in st.session_state.mcq_user]

            m1, m2 = st.columns(2)
            m1.metric("푼 문제", f"{len(solved_nums)}")
            m2.metric("안 푼 문제", f"{len(unsolved_nums)}")

            prev_c, next_c = st.columns(2)
            with prev_c:
                if st.button("◀ 이전", key="side_prev_q", disabled=cur_q_num <= 1, use_container_width=True):
                    go_to_q(cur_q_num - 1)
                    st.rerun()
            with next_c:
                if st.button("다음 ▶", key="side_next_q", disabled=cur_q_num >= len(q_nums), use_container_width=True):
                    go_to_q(cur_q_num + 1)
                    st.rerun()

            if q_nums:
                target_q = st.selectbox(
                    "번호 직접 선택",
                    options=q_nums,
                    index=max(0, min(len(q_nums) - 1, cur_q_num - 1)),
                    format_func=lambda n: (
                        f"{n:03d}번 — "
                        + (
                            ("정답" if st.session_state.mcq_user.get(n) == next(x["answer"] for x in st.session_state.mcq_items if x["q_num"] == n) else "오답")
                            if is_q_graded(n)
                            else ("푼 문제" if n in st.session_state.mcq_user else "안 푼 문제")
                        )
                    ),
                    key="side_q_select",
                )
                if st.button("📍 선택 번호로 이동", key="side_go_q", use_container_width=True):
                    go_to_q(target_q)
                    st.rerun()

            st.divider()
            chunk_size = 5
            for start_idx in range(0, len(q_nums), chunk_size):
                row_nums = q_nums[start_idx:start_idx + chunk_size]
                btn_cols = st.columns(len(row_nums), gap="small")
                for idx_b, n in enumerate(row_nums):
                    if btn_cols[idx_b].button(f"{n}", key=f"side_jump_{st.session_state.mcq_seed}_{n}", use_container_width=True):
                        go_to_q(n)
                        st.rerun()

            with st.expander("📋 푼 / 안 푼 번호 목록", expanded=False):
                st.markdown("**이미 푼 문제**")
                st.write(", ".join(f"{n:03d}" for n in solved_nums) if solved_nums else "없음")
                st.markdown("**안 푼 문제**")
                st.write(", ".join(f"{n:03d}" for n in unsolved_nums) if unsolved_nums else "없음")

components.html("""
<script>
(function() {
  const doc = window.parent.document;
  function applySticky() {
    const anchor = doc.getElementById("sticky-nav-anchor");
    if (!anchor) return;
    let col = anchor.parentElement;
    while (col && col.parentElement) {
      const parent = col.parentElement;
      const testId = parent.getAttribute("data-testid") || "";
      if (testId === "stHorizontalBlock" && parent.children.length >= 2 && parent.lastElementChild === col) {
        col.style.position = "sticky";
        col.style.top = "2.8rem";
        col.style.alignSelf = "flex-start";
        col.style.maxHeight = "calc(100vh - 3.5rem)";
        col.style.overflowY = "auto";
        col.style.zIndex = "40";
        break;
      }
      col = parent;
    }
  }
  applySticky();
  const obs = new MutationObserver(applySticky);
  obs.observe(doc.body, { childList: true, subtree: true });
})();
</script>
""", height=0)
