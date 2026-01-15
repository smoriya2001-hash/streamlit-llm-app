from dotenv import load_dotenv

load_dotenv()

# サンプルアプリ
import streamlit as st

st.title("課題アプリその１")

st.write("#### Webアプリ概要: 2種類の専門家による回答生成アプリ")
st.write("このWebアプリは、優秀なファッションスタイリストと医療の専門家、2種類の専門家による回答を生成するアプリです。") 
st.write("#### 操作方法: ボダンで選択した動作モードに応じた質問を入力し、回答を得る")
st.write("##### 動作モードA: 優秀なファッションスタイリストによる回答 ")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで回答ができます。")
st.write("##### 動作モードB: 医療の専門家による回答")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで回答ができます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["優秀なファッションスタイリストによる回答", "医療の専門家による回答"]
)

st.divider()

if selected_item == "優秀なファッションスタイリストによる回答":
    input_message = st.text_input(label="テキストを入力してください。")

    from langchain_openai import ChatOpenAI

    from langchain_core.messages import SystemMessage, HumanMessage

    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

    messages = [
        SystemMessage(content="あなたは優秀なファッションスタイリストです。"),
        HumanMessage(content=input_message),
    ]

    result = llm.invoke(messages)

else:
    input_message = st.text_input(label="テキストを入力してください。")

    from langchain_openai import ChatOpenAI

    from langchain_core.messages import SystemMessage, HumanMessage

    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

    messages = [
        SystemMessage(content="あなたは医療の専門家です。"),
        HumanMessage(content=input_message),
    ]

    result = llm(messages)

if st.button("実行"):
    st.divider()

    if selected_item == "優秀なファッションスタイリストによる回答":
        if input_message:
            st.write(f"回答: **{result}**")

        else:
            st.error("質問となるテキストを入力してから「実行」ボタンを押してください。")

    else:
        if input_message:
            st.write(f"回答: **{result}**")

        else:
            st.error("質問となるテキストを入力してから「実行」ボタンを押してください。")
