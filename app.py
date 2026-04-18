import streamlit as st
import re

st.set_page_config(
    page_title="noteタイトルSEO診断ツール | 40年エンジニア作",
    page_icon="📊",
    layout="wide"
)

# パスワード認証
def check_password():
    def password_entered():
        if st.session_state["password"] == st.secrets["password"]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.title("📊 noteタイトルSEO診断ツール")
        st.caption("40年エンジニアが作った、noteクリエイター専用ツール")
        st.divider()
        st.subheader("🔐 パスワードを入力してください")
        st.text_input(
            "パスワード",
            type="password",
            on_change=password_entered,
            key="password",
            placeholder="パスワードをここに入力"
        )
        st.info("パスワードの受け取り方はこちら → [ダンちゃんのnote](https://note.com/cinephileangel)")
        st.caption("チップ（100円〜）またはウィッシュリストからのギフトでパスワードをDMでお送りします😭")
        return False
    elif not st.session_state["password_correct"]:
        st.title("📊 noteタイトルSEO診断ツール")
        st.caption("40年エンジニアが作った、noteクリエイター専用ツール")
        st.divider()
        st.subheader("🔐 パスワードを入力してください")
        st.text_input(
            "パスワード",
            type="password",
            on_change=password_entered,
            key="password",
            placeholder="パスワードをここに入力"
        )
        st.error("パスワードが違います😭")
        st.info("パスワードの受け取り方はこちら → [ダンちゃんのnote](https://note.com/cinephileangel)")
        st.caption("チップ（100円〜）またはウィッシュリストからのギフトでパスワードをDMでお送りします😭")
        return False
    else:
        return True

if not check_password():
    st.stop()

# メインツール
st.title("📊 noteタイトルSEO診断ツール")
st.caption("40年エンジニアが作った、noteクリエイター専用ツール | Powered by Python")

st.divider()

# パワーワードリスト
POWER_WORDS = [
    "完全", "全部", "全て", "すべて", "保存版", "徹底", "最強", "最高", "最新",
    "断言", "証明", "解剖", "暴く", "正体", "真実", "本当", "実は", "なぜ",
    "理由", "方法", "やり方", "手順", "ステップ", "ガイド", "入門", "初心者",
    "稼ぐ", "収益", "副業", "在宅", "無料", "タダ", "0円", "ゼロ円",
    "簡単", "たった", "だけ", "のみ", "限定", "秘密", "裏技", "コツ",
    "失敗", "成功", "体験", "実録", "全記録", "公開", "暴露"
]

# SEOキーワードリスト
SEO_KEYWORDS = [
    "note", "Python", "副業", "在宅", "収益化", "稼ぐ", "AI", "スマホ",
    "初心者", "エンジニア", "プログラミング", "ビットコイン", "仮想通貨",
    "映画", "アニメ", "考察", "データ", "分析"
]

def analyze_title(title):
    score = 0
    feedback = []
    details = {}

    # 1. 文字数チェック（理想：20〜40文字）
    length = len(title)
    details["文字数"] = length
    if 20 <= length <= 40:
        score += 25
        feedback.append(("✅", f"文字数が理想的です（{length}文字）"))
    elif length < 20:
        score += 10
        feedback.append(("⚠️", f"文字数が少ないです（{length}文字）。20〜40文字が理想です"))
    else:
        score += 15
        feedback.append(("⚠️", f"文字数がやや多いです（{length}文字）。40文字以内が理想です"))

    # 2. 数字チェック
    numbers = re.findall(r'\d+', title)
    details["数字"] = numbers
    if numbers:
        score += 20
        feedback.append(("✅", f"数字が入っています（{', '.join(numbers)}）。クリック率が上がります"))
    else:
        feedback.append(("❌", "数字を入れるとクリック率が上がります（例：3ステップ、5分で、40年）"))

    # 3. パワーワードチェック
    found_power = [w for w in POWER_WORDS if w in title]
    details["パワーワード"] = found_power
    if len(found_power) >= 2:
        score += 25
        feedback.append(("✅", f"パワーワードが{len(found_power)}個入っています（{', '.join(found_power)}）"))
    elif len(found_power) == 1:
        score += 15
        feedback.append(("⚠️", f"パワーワードが1個入っています（{found_power[0]}）。もう1個追加するとさらに効果的です"))
    else:
        feedback.append(("❌", f"パワーワードが入っていません。例：完全・断言・保存版・実は・なぜ・全部公開"))

    # 4. SEOキーワードチェック
    found_seo = [w for w in SEO_KEYWORDS if w in title]
    details["SEOキーワード"] = found_seo
    if found_seo:
        score += 20
        feedback.append(("✅", f"SEOキーワードが入っています（{', '.join(found_seo)}）"))
    else:
        feedback.append(("⚠️", "検索されやすいキーワードを入れると流入が増えます"))

    # 5. 読点・区切り文字チェック
    separators = ["——", "｜", "：", "。", "、"]
    found_sep = [s for s in separators if s in title]
    if found_sep:
        score += 10
        feedback.append(("✅", "区切り文字でタイトルが読みやすくなっています"))
    else:
        feedback.append(("💡", "「——」や「｜」で区切るとタイトルが読みやすくなります"))

    return score, feedback, details

# メインUI
title_input = st.text_area(
    "📝 診断したいnote記事のタイトルを入力してください",
    placeholder="例：Pythonで映画データを自動収集——40年エンジニアが全手順を公開する",
    height=100
)

if st.button("🔍 SEOスコアを診断する", type="primary"):
    if title_input.strip():
        score, feedback, details = analyze_title(title_input.strip())

        st.divider()

        # スコア表示
        col1, col2 = st.columns([1, 2])

        with col1:
            if score >= 80:
                st.metric("総合スコア", f"{score}点", "優秀")
                st.success("このタイトルは売れる可能性が高い！")
            elif score >= 60:
                st.metric("総合スコア", f"{score}点", "良好")
                st.info("あと少しの改善で売れるタイトルになります")
            elif score >= 40:
                st.metric("総合スコア", f"{score}点", "要改善")
                st.warning("改善の余地があります")
            else:
                st.metric("総合スコア", f"{score}点", "要大幅改善")
                st.error("タイトルの見直しをおすすめします")

        with col2:
            st.subheader("📋 診断結果")
            for icon, message in feedback:
                st.write(f"{icon} {message}")

        st.divider()

        # 詳細データ
        st.subheader("📊 詳細データ")
        col3, col4, col5 = st.columns(3)

        with col3:
            st.metric("文字数", f"{details['文字数']}文字")
            st.caption("理想：20〜40文字")

        with col4:
            st.metric("数字の数", f"{len(details['数字'])}個")
            if details['数字']:
                st.caption(f"含まれる数字：{', '.join(details['数字'])}")

        with col5:
            st.metric("パワーワード数", f"{len(details['パワーワード'])}個")
            if details['パワーワード']:
                st.caption(f"{', '.join(details['パワーワード'])}")

        st.divider()

        # 改善案
        st.subheader("💡 改善案")
        st.write("現在のタイトル：")
        st.code(title_input.strip())

        if score < 80:
            improved = title_input.strip()
            suggestions = []

            if not details['数字']:
                suggestions.append("・数字を追加する（例：「3つの」「40年」「5分で」）")
            if len(details['パワーワード']) < 2:
                suggestions.append("・パワーワードを追加する（例：「完全」「断言」「全公開」「保存版」）")
            if len(title_input) < 20:
                suggestions.append("・タイトルをもう少し具体的にする（20文字以上が理想）")
            if "——" not in title_input and "｜" not in title_input:
                suggestions.append("・「——」や「｜」で区切って読みやすくする")

            for s in suggestions:
                st.write(s)

    else:
        st.warning("タイトルを入力してください")

st.divider()
st.caption("このツールは40年エンジニアがPythonで作りました | パスワードはチップ（100円〜）またはウィッシュリストのギフトでお送りします😭")
st.caption("詳しくはこちら → https://note.com/cinephileangel")
