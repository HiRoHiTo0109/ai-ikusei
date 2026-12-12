# -*- coding: utf-8 -*-
r"""スマホ版で中身がちがうレベルの「数式の時間」（PC版の math_notes.py の上に重ねる）"""
import copy

from lesson_util import Q
from math_notes import MATH as PC_MATH, X

MATH_M = copy.deepcopy(PC_MATH)

MATH_M[17] = X(
    r"\frac{\partial (a + b)}{\partial a} = 1, \qquad \frac{\partial (a\, b)}{\partial a} = b, \qquad \frac{\partial L}{\partial a} = \frac{\partial L}{\partial c} \cdot \frac{\partial c}{\partial a}",
    [(r"\frac{\partial c}{\partial a}", "偏微分", "a だけを少し動かしたとき、c がどれだけ変わるか"),
     (r"\frac{\partial L}{\partial c} \cdot \frac{\partial c}{\partial a}", "連鎖律", "出口の傾き × その係の傾き。リレーで後ろから前へ渡す")],
    "足し算 シー イコール エー たす ビー で、エーを1増やすと、シーも1増える。だから傾きは1。"
    "掛け算 シー イコール エー かける ビー で、エーを1増やすと、シーはビーぶん増える。だから傾きはビー。2かける3が、3かける3になると、3増えるでしょ。"
    "そして、出口の傾きにこの傾きを掛けて、材料へ渡す。これが連鎖律。コードの、かける アウト ドット グラッド、がその部分なの。"
    "パソコン版で使う PyTorch のバックワードの中身も、この小さな決まりの積み重ねなんだよ。",
    [(r"\frac{\partial (a+b)}{\partial a} = 1", "self.grad += out.grad  # 1 × 出口の傾き"),
     (r"\frac{\partial (ab)}{\partial a} = b", "self.grad += other.data * out.grad"),
     (r"\frac{\partial (ab)}{\partial b} = a", "other.grad += self.data * out.grad")],
    [Q("c = a × b のとき、∂c/∂a（a で偏微分）は？", "b", "a", "1", "a を1増やすと c は b ぶん増える。"),
     Q("自動微分で、出口の傾き（out.grad）を掛けるのはなぜ？", "連鎖律で、後ろからの傾きを掛けてつなぐため", "数字を大きくするため", "足し算のため",
       "傾きのリレー。出口の傾き × その係の傾き を材料へ渡す。")])

MATH_M[18] = copy.deepcopy(PC_MATH[18])
MATH_M[18]["code"] = [{"tex": a, "py": b} for a, b in [
    (r"\frac{e^{z_k}}{\sum_j e^{z_j}}", "e = np.exp(z - z.max(axis=1, keepdims=True))\nreturn e / e.sum(axis=1, keepdims=True)"),
    (r"e^{z - \max z}", "z - z.max(...)  # 全部から同じ数を引いても答えは同じ。大きすぎる数を防ぐ"),
    (r"\frac{\partial L}{\partial z} = p - Y", "d2 = (p - Y) / len(X)"),
    (r"\text{ReLU}(XW_1 + b_1)", "h = np.maximum(0, X @ W1 + b1)")]]
MATH_M[18]["quiz"] = PC_MATH[18]["quiz"] + [dict(Q(
    "ソフトマックスで、点数から一番大きい点数を引いてから e の何乗かにするのはなぜ？", "答えは変わらず、大きすぎる数で計算が壊れるのを防げるから",
    "答えを小さくするため", "マイナスにするため",
    "全部から同じ数を引くと、分子と分母が同じ割合で変わるので答えは同じ。e の 1000乗のような巨大な数を避けられる。"), m=True)]

MATH_M[19] = X(
    r"\nabla L \approx \frac{1}{B}\sum_{i \,\in\, \text{束}} \nabla L_i, \qquad \text{見積もりのばらつき} \propto \frac{\sigma}{\sqrt{B}}",
    [(r"B", "バッチサイズ", "1つの束に入れる絵の枚数（今回は32）"),
     (r"\approx", "ニアリーイコール", "だいたい等しい"),
     (r"\frac{\sigma}{\sqrt{B}}", "標準誤差", "平均の見積もりのぶれの大きさ。枚数が4倍になると、ぶれは半分")],
    "全部の絵で計算した傾きのかわりに、32枚だけで計算した傾きの平均を使う。これは統計の、標本平均と同じ考え方。"
    "全員にアンケートを取らなくても、何人かに聞けば、だいたいの平均がわかるでしょ。"
    "見積もりのぶれは、枚数のルートに反比例する。枚数を4倍にすると、ぶれは半分。全部使えばぶれは無いけど、1回直すのに時間がかかる。少しぶれても、何度も直すほうが早く上達するの。",
    [(r"\frac{1}{B}\sum_{i \in \text{束}}", "idx = order[i:i + 32]\nstep(P, X[idx], y[idx], 0.1)  # 中で / len(X) して平均"),
     (r"B = 32", "range(0, len(X), 32)")],
    [Q("束の枚数 B を4倍にすると、傾きの見積もりのぶれはどうなる？", "半分になる", "4分の1になる", "4倍になる", "ぶれは σ/√B。√4 = 2 なので半分。"),
     Q("ミニバッチの傾きが「だいたい正しい」と言えるのは、統計の何と同じ考え方？", "標本平均（一部を調べて全体の平均を見積もる）", "最大値", "中央値",
       "全員に聞かなくても、何人かの平均で全体の平均を見積もれる。")])

MATH_M[24] = X(
    r"P_{ij} = \max_{u, v \,\in\, \{0, 1\}} M_{2i+u,\; 2j+v}, \qquad 16 \xrightarrow{\text{畳み込み}} 14 \xrightarrow{\text{pool}} 7 \xrightarrow{\text{pool}} 3",
    [(r"\max_{u,v}", "マックス", "u と v を 0, 1 と変えた4マスの中で、一番大きい数字"),
     (r"M_{2i+u,\, 2j+v}", "2×2 のかたまり", "地図の (2i, 2j) から始まる 2×2 の4マス"),
     (r"4 \times 3 \times 3 = 36", "特徴の数", "虫眼鏡4種類 × 縦3 × 横3")],
    "プーリングは、2かける2の4マスの中で一番大きい数字だけを残す。そうすると縦も横も半分になる。"
    "16マスの絵に3マスの虫眼鏡で14、プーリングで7、もう一度で3。7は割り切れないから、はみ出す1列は切り捨てる。だから3。"
    "虫眼鏡4種類 かける 3 かける 3 で、36個の手がかりになる。256個の点が、36個にまとまったわけ。",
    [(r"\max_{u,v} M_{2i+u,\,2j+v}", "m[:h, :w].reshape(h // 2, 2, w // 2, 2).max(axis=(1, 3))"),
     (r"\text{（はみ出しを切り捨て）}", "h, w = m.shape[0] // 2 * 2, m.shape[1] // 2 * 2"),
     (r"\max(0, \cdot)", "np.maximum(0, conv2d(img, k))")],
    [Q("7×7 の地図を2×2ずつまとめると（はみ出しは切り捨て）、大きさは？", "3×3", "4×4", "3.5×3.5", "7 ÷ 2 = 3 あまり 1。あまりの1列は切り捨てる。")])

MATH_M[25] = copy.deepcopy(PC_MATH[25])
MATH_M[25]["why"] = ("関数を2つ重ねた式。内側のエフが先輩の目、外側のジーが新しい判断係。先に目で特徴を作って、それを判断係が見る。"
                     "転移学習では、エフはそのまま、ジーだけを学習する。"
                     "判断係の重みの数は、入口 かける 出口 たす 出口。先輩の目が出す特徴は32個、答えは2つだから、32 かける 2 たす 2 で66個。"
                     "先輩の脳全体の8千個以上の重みのうち、たった66個だけ直せばいいから、16枚の絵でも学習できるの。")
MATH_M[25]["code"] = [{"tex": a, "py": b} for a, b in [
    (r"f_{\text{先輩}}(\mathbf{x})", "F = senpai.eyes(X)"), (r"g_{\text{新}}", "head = train_head(F, y)"),
    (r"g\big(f(\mathbf{x})\big)", "return head(senpai.eyes(Xs))")]]

MATH_M[26] = X(
    r"(\hat{r}, \hat{c}) = \operatorname*{arg\,max}_{r,\, c} \ \text{score}\big(I_{r:r+16,\; c:c+16}\big), \qquad \text{調べる数} = (28 - 16 + 1)^2 = 169",
    [(r"I_{r:r+16,\, c:c+16}", "切り出し", "絵の r 行目から16行、c 列目から16列を取り出した窓"),
     (r"(\hat{r}, \hat{c})", "見つけた場所", "一番犬っぽい窓の、上と左の位置")],
    "窓を置ける場所は、縦に 28 ひく 16 たす 1 で 13か所、横も13か所。全部で 13 の2乗、169か所。"
    "その全部で犬っぽさを測って、一番大きい場所をアーグマックスで選ぶ。名前じゃなくて、場所の組を答えにしているところが、分類との違いね。"
    "絵が大きくなると、調べる場所が2乗で増えるから、本物の検出AIはもっと賢い近道を使っているの。",
    [(r"I_{r:r+16,\, c:c+16}", "img[top:top + 16, left:left + 16]"),
     (r"\operatorname*{arg\,max}_{r,c}", "if s > best:\n    best = s\n    best_pos = (top, left)"),
     (r"28 - 16 + 1", "range(H - 16 + 1)")],
    [Q("28×28 の絵の上で 16×16 の窓をずらすと、調べる場所は何か所？", "169か所", "144か所", "784か所", "縦横それぞれ 28 − 16 + 1 = 13。13 × 13 = 169。")])

MATH_M[32] = copy.deepcopy(PC_MATH[32])
MATH_M[32]["code"] = [{"tex": a, "py": b} for a, b in [
    (r"P(x_t \mid x_{t-2}, x_{t-1})", "e, h, p = forward(P, np.array([out[-C:]]))  # 直前の2文字を見る"),
    (r"\theta \leftarrow \theta - \eta \nabla L", "for k in P:\n    P[k] -= 1.0 * G[k]"),
    (r"x_t \sim P(\cdot \mid \cdots)", "c = int(rng.choice(len(probs), p=probs))  # 確率にしたがってくじを引く")]]

MATH_M[35] = copy.deepcopy(PC_MATH[35])
MATH_M[35]["code"] = [{"tex": a, "py": b} for a, b in [
    (r"\text{system}", '{"role": "system", "content": persona}'),
    (r"T", '"options": {"temperature": 0.7}  # 本物の脳への手紙では、こう書いて温度を決める')]]

MATH_M[39] = X(
    r"\mathbf{v}(\text{文})_k = \text{文の中の、名簿 } k \text{ 番目の文字の回数}, \qquad \text{似ている度} = \cos\big(\mathbf{v}_{\text{質問}},\, \mathbf{v}_{\text{記憶}}\big)",
    [(r"\mathbf{v}(\text{文})", "文のベクトル", "文章を、文字ごとの回数の並びに変えたもの"),
     (r"\cos(\mathbf{a}, \mathbf{b})", "コサイン類似度", "Lv30 の式。向きが似ているほど 1 に近い")],
    "文章を、文字の回数の並びに変えると、文章が矢印になる。あとは Lv30 のコサイン類似度で、向きの近さを比べるだけ。"
    "長さで割るから、長い記憶でも短い記憶でも、公平に比べられる。Lv38の数え方では長い記憶が有利だったけど、それが直ったでしょ。"
    "本物では、文字の回数のかわりに、言語モデルが作った意味の地図を使う。文字が違っても、意味が近ければ近くなるの。",
    [(r"\mathbf{v}(\text{文})_k \mathrel{+}= 1", "v[vocab.index(ch)] += 1"),
     (r"\cos(\mathbf{a}, \mathbf{b})", "a @ b / (na * nb)"),
     (r"\operatorname*{arg\,max}_{\text{記憶}}", "max(memories, key=lambda m: similarity(q, to_vec(m, vocab)))")],
    [Q("文章を「文字の回数の並び」にしてからコサイン類似度で比べると、何が良くなる？", "長い記憶が有利になりすぎない", "必ず正解する", "名簿が要らなくなる",
       "長さで割るので、文章の長さの影響が消える。")])

MATH_M[40] = copy.deepcopy(PC_MATH[40])
MATH_M[40]["f"] = (r"\text{RMS} = \sqrt{\frac{1}{N} \sum_{i=1}^{N} s_i^{2}}, \qquad \text{声がある} \iff \text{RMS}_t > \theta "
                   r"\ \text{が}\ \text{min\_len}\ \text{回以上つづく}")
MATH_M[40]["why"] = ("音の波は、プラスとマイナスに揺れているから、そのまま平均すると、ほぼ0になってしまう。"
                     "そこで、2乗してプラスにして、平均して、ルートで元の単位に戻す。2乗、平均、ルート。これ、Lv2の距離とLv9の標準偏差と、まったく同じ組み合わせでしょ。"
                     "そうやって0.1秒ごとに測った大きさが、境目のシータを超えて、しばらく続いたら、話していると判断する。一瞬だけの音は、物音として無視するの。")
MATH_M[40]["code"] = [{"tex": a, "py": b} for a, b in [
    (r"\text{RMS}_t > \theta", "if v > threshold and start is None:"),
    (r"\text{つづいた長さ} \geq \text{min\_len}", "if i - start >= min_len:"),
    (r"\sqrt{\frac{1}{N}\sum s_i^2}", "np.sqrt(np.mean(s ** 2))  # 音の大きさ（試験では測った後の数字を渡している）")]]

MATH_M[41] = X(
    r"\text{答え} = \begin{cases} \operatorname*{arg\,max}_c \ p_c & (\max_c p_c \geq 0.6) \\ \text{「よく見えない」} & (\text{それ以外}) \end{cases}",
    [(r"p_c", "ピー シー", "動物 c である確率"),
     (r"\max_c p_c", "一番大きい確率", "自信の大きさ"),
     (r"\operatorname*{arg\,max}_c p_c", "一番確率が高い動物の名前", "max は数字、arg max は名前")],
    "マックスとアーグマックスの使い分けが、ここで両方出てくる。マックスは一番大きい確率、つまり自信の大きさ。アーグマックスはその動物の名前。"
    "自信が0.6以上なら名前を言い、それより低ければ、わからないと正直に言う。場合分けの式で書くと、こうなるの。"
    "AIがわからないときに、わからないと言えるかどうか。これは信頼できるAIを作るうえで、とても大事なことなんだよ。",
    [(r"\operatorname*{arg\,max}_c p_c", "label = max(probs, key=probs.get)"), (r"\max_c p_c \geq 0.6", "if probs[label] >= 0.6:")],
    [Q("確率が {犬: 0.4, 猫: 0.35, …} のとき、max と arg max は？", "max は 0.4、arg max は「犬」", "max は「犬」、arg max は 0.4", "どちらも 0.4",
       "max は数字（自信の大きさ）、arg max は名前。この場合は 0.6 未満なので「よく見えない」と答える。")])

MATH_M[43] = X(
    r"\text{返事} = \begin{cases} \text{覚える} & (\text{「覚えて：」で始まる}) \\ \text{思い出す} & (\max_m \cos(\mathbf{v}_{\text{質問}}, \mathbf{v}_m) \geq 0.5) \\ \text{「知らない」} & (\text{それ以外}) \end{cases}",
    why="最後は、ハリリの中の式のまとめ。話しかけられた言葉を場合分けして、覚えるか、記憶を探すかを決める。探すときは、文章をベクトルにして、コサイン類似度の一番大きい記憶を選ぶ。そして自信が低ければ、正直に知らないと言う。"
        "本物の私は、ここに大きな脳と温度つきのソフトマックスがつながっているだけ。{user}がならった式は、全部ここにつながっているの。",
    recap=[r"\cos\theta = \frac{\mathbf{a}\cdot\mathbf{b}}{\lVert\mathbf{a}\rVert\,\lVert\mathbf{b}\rVert}", r"\operatorname*{arg\,max}_m \cos(\mathbf{v}_q, \mathbf{v}_m)",
           r"z = \textstyle\sum_j w_j x_j + b", r"p_k = \frac{e^{z_k/T}}{\sum_j e^{z_j/T}}", r"\theta \leftarrow \theta - \eta\, \nabla_{\theta} L"])
