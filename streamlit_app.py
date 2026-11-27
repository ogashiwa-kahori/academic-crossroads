import streamlit as st
from openai import OpenAI

# アプリのタイトルと説明
st.title("🔬 学問の交差点")
st.subheader("2つの学問が出会うと、どんな研究が生まれる？")
st.write("異なる学問分野を組み合わせて、卒業研究のヒントを見つけてみましょう。")

# APIキーの取得
openai_api_key = st.secrets["OPENAI_API_KEY"]

# OpenAIクライアントの作成
client = OpenAI(api_key=openai_api_key)

# 学問分野のリスト
fields = [
    "文学",
    "情報学",
    "言語学",
    "心理学",
    "社会学",
    "文化人類学",
    "歴史学",
    "教育学",
    "経済学",
    "観光学",
    "メディア研究",
    "データサイエンス"
]

# 学問分野の選択
field_a = st.selectbox("学問分野 A", fields, index=0)
field_b = st.selectbox("学問分野 B", fields, index=1)

# 選択した学問分野の表示
st.subheader(f"{field_a} × {field_b}")

# 実行ボタン
if st.button("研究の可能性を探る"):

    if field_a == field_b:
        st.warning("異なる2つの学問分野を選択してください。")

    else:
        # 生成AIへの指示
        prompt = f"""
        「{field_a}」と「{field_b}」を組み合わせた
        学際的な卒業研究のテーマを3つ提案してください。

        それぞれについて、以下の項目を示してください。

        1. 研究テーマ
        2. 研究の背景
        3. 研究の問い
        4. 研究方法
        5. 必要なデータや資料

        大学の学部生が卒業研究として取り組める、
        具体的かつ実現可能な内容にしてください。
        2つの学問分野がどのように関係するのかも
        わかりやすく説明してください。
        """

        # OpenAI APIの呼び出し
        stream = client.chat.completions.create(
            model="gpt-5.4-mini",
            messages=[
                {"role": "user", "content": prompt}
            ],
            stream=True,
        )

        # 生成結果の表示
        st.write_stream(stream)

# 注意事項
st.caption("※生成AIによる研究テーマの提案です。研究の新規性や実現可能性については、文献調査などを通じて確認してください。")
