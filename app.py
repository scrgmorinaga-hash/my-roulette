import streamlit as st
import random

st.title("簡易ルーレット")

options = [
    "ROM頭頚部屈曲、MMT頚部屈曲3,4,5", 
    "ROM頭頚部伸展、MMT頸部伸展3,4,5", 
    "ROM体幹屈曲、MMT体幹2,3", 
    "ROM体幹屈曲、MMT3,4,5", 
    "ROM体幹伸展、MMT体幹伸展3,4,5", 
    "ROM体幹右回旋、MMT体幹右回旋3,4,5", 
    "ROM体幹左回旋、MMT体幹左回旋2,3"
]

# ボタンを押すと、このif文の中が実行されます
if st.button("スタート"):
    result = random.choice(options)
    # 画面に大きく結果を表示
    st.header(f"結果：{result}")
else:
    st.write("ボタンを押すと項目が表示されます")

st.write("---")
st.write("現在の候補:", options)