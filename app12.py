import streamlit as st
import pandas as pd

st.set_page_config(page_title="本のリサーチリスト", layout="centered")

st.title("📚 本のリサーチリスト")

if "memo_data" not in st.session_state:
    st.session_state.memo_data = []

# --- 入力エリア ---
with st.form("input_form", clear_on_submit=True):
    c1, c2 = st.columns(2)
    with c1:
        vol = st.number_input("巻", min_value=1, step=1, value=1)
    with c2:
        page = st.number_input("ページ", min_value=1, step=1, value=1)
    text = st.text_input("引用・メモの一文")
    submit = st.form_submit_button("リストに追加 ＋")

if submit and text:
    new_entry = {"巻": vol, "ページ": page, "内容": text}
    st.session_state.memo_data.append(new_entry)
    st.rerun()

# --- 表示・編集エリア ---
if st.session_state.memo_data:
    st.divider()
    
    # データを並び替えて表示
    df = pd.DataFrame(st.session_state.memo_data)
    df = df.sort_values(by=["巻", "ページ"]).reset_index(drop=True)
    
    # 【追加機能】行削除のUI
    with st.expander("🗑️ データを削除する"):
        # 行番号を選択させる
        delete_idx = st.number_input("削除したい行の番号（一番左の数字）", min_value=0, max_value=len(df)-1, step=1)
        if st.button("選択した行を削除"):
            # 選ばれた行のデータを特定して削除
            target_data = df.iloc[delete_idx].to_dict()
            st.session_state.memo_data = [d for d in st.session_state.memo_data if not (d == target_data)]
            st.success("削除しました")
            st.rerun()

    st.subheader("📋 整理されたリスト")
    # インデックス（行番号）を表示するようにして、削除しやすくします
    st.dataframe(df, use_container_width=True)

    if st.button("全データを消去"):
        st.session_state.memo_data = []
        st.rerun()


        