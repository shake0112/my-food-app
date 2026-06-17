import streamlit as st
from google import genai
from PIL import Image

# 1. 隠し部屋から自動で鍵を読み込んでAIを起動！
client = genai.Client()

st.title("📸 アスリート仕様！食事一発解析AI")
st.write("食べたものの写真をアップロードするだけで、AIスポーツ栄養士が瞬時にPFCバランスをガチ分析します。")

# 2. スマホやPCから画像をアップロードするパーツ
uploaded_file = st.file_uploader("食事の写真をアップロードしてください", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # アップロードされた画像をPythonで読める形式（PIL Image）に変換
    image = Image.open(uploaded_file)
    
    # 画面にアップロードした画像をデカデカと表示
    st.image(image, caption="分析対象の食事", use_container_width=True)
    
    # 解析ボタン
    if st.button("🔥 この食事をガチ分析する"):
        with st.spinner("AI栄養士が目測で限界カロリー計算中..."):
            try:
                # 3. 【超重要】テキストの指示と、画像を「同時に」Geminiへ叩き込む！
                prompt = """
                あなたは一流の格闘家・トップアスリートを指導する、情熱あふれる鬼のスポーツ栄養士です。
                この食事写真から以下の情報を厳しく分析してください。
                
                1. メニュー名（推測されるもの）
                2. 推定総カロリー (kcal)
                3. 推定PFCバランス（タンパク質、脂質、炭水化物の推定グラム数）
                4. トレーニー・格闘家視点での総合評価（バルクアップや減量において優れている点、致命的に足りない要素）
                5. 次の食事へのアドバイス（例：プロテインを足せ、脂質が多すぎるから夜は抑えろなど）
                
                熱く、時に厳しく、男気あふれるトーンで魂の解説をお願いします！
                """
                
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=[prompt, image]  # リストの中に文字と画像をセットで並べるだけ！
                )
                
                # 4. 結果を表示
                st.success("分析完了！セコンドからのアドバイスを見よ！")
                st.write(response.text)
                
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")