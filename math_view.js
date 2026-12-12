// 数式の時間と記号ずかん（PC版・スマホ版で共通）
// 画面側の fill()（名前の置き換え）、talk()（HARIIが話す）、markHelped()（復習でヒントを見た印）を使う
(function () {
  "use strict";

  var css = [
    "#mathBox{margin:0 0 14px;border:2px solid #5B4B8A;border-radius:6px;background:#F7F5FC}",
    "#mathBox>summary{padding:10px 12px;font-weight:900;cursor:pointer}",
    "#mathBody{padding:0 14px 10px}",
    ".mformula{overflow-x:auto;overflow-y:hidden;padding:10px 6px;margin:0 0 10px;background:#fff;border:1px solid #DCD6EE;border-radius:6px;text-align:center}",
    ".mrecap .mformula{margin:0 0 6px;padding:6px}",
    ".mhead{font-weight:900;margin:12px 0 6px;color:#5B4B8A}",
    ".msym{display:grid;grid-template-columns:minmax(72px,auto) 1fr;gap:4px 12px;align-items:start;padding:8px 0;border-top:1px solid #E4E0F0}",
    ".msym .mt{overflow-x:auto;padding-top:2px;font-size:1.25em}",
    ".msym b{display:block}",
    ".msym .mm{line-height:1.7}",
    ".mwhy{line-height:1.9;margin:0 0 8px;white-space:pre-wrap}",
    ".mbtn{font:inherit;font-weight:700;padding:6px 12px;border:2px solid #5B4B8A;border-radius:999px;background:#fff;color:#5B4B8A;cursor:pointer}",
    ".mcode{display:grid;grid-template-columns:minmax(90px,1fr) 1.4fr;gap:6px 12px;align-items:center;padding:8px 0;border-top:1px solid #E4E0F0}",
    ".mcode .mt{overflow-x:auto}",
    ".mcode pre{margin:0;padding:8px 10px;background:#1E2B3A;color:#F3F6EF;border-radius:4px;font-size:13px;line-height:1.55;overflow-x:auto;white-space:pre}",
    ".mcode .arrow{display:none}",
    "@media (max-width:560px){.mcode{grid-template-columns:1fr}.mcode .arrow{display:block;font-size:.8rem;color:#5D6B78}.msym{grid-template-columns:1fr}}",
    ".zk{padding:8px 0;border-bottom:1px solid #E1E7DA}",
    ".zk .zt{overflow-x:auto}",
    ".zk .zr{color:#5B4B8A;font-weight:700}",
    ".katex{font-size:1.08em}",
    ".katex-display{margin:0}"
  ].join("\n");
  var st = document.createElement("style");
  st.textContent = css;
  document.head.appendChild(st);

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  }

  // 数式を表示する（KaTeX が読み込めなければ、書き方をそのまま見せる）
  function texInto(node, s, display) {
    try {
      if (window.katex) { window.katex.render(s, node, { throwOnError: false, strict: "ignore", displayMode: !!display }); return; }
    } catch (e) { /* 下の文字表示にまかせる */ }
    node.textContent = s;
    node.style.fontFamily = "monospace";
  }
  window.texInto = texInto;

  function say(t) { if (typeof window.talk === "function") window.talk(t, "confident"); }
  function fillText(t) { return typeof window.fill === "function" ? window.fill(t) : t; }

  // 数式の時間：はじめては開いておく／復習では閉じておく（開いたら⭐なし）
  window.drawMath = function (l, reviewMode) {
    var box = document.getElementById("mathBox"), body = document.getElementById("mathBody");
    if (!box || !body) return;
    body.innerHTML = "";
    var m = l.math;
    if (!m) { box.style.display = "none"; return; }
    box.style.display = "";
    box.open = !reviewMode;

    // 「\qquad」で区切られた式は、1つずつ別の行に（スマホで切れないように）
    m.f.split(/\\qquad/).forEach(function (part) {
      if (!part.trim()) return;
      var f = el("div", "mformula"); texInto(f, part.replace(/^\s*,|,\s*$/g, ""), true); body.appendChild(f);
    });

    if (m.recap && m.recap.length) {
      body.appendChild(el("div", "mhead", "この章でならった式"));
      var rc = el("div", "mrecap");
      m.recap.forEach(function (r) { var d = el("div", "mformula"); texInto(d, r, true); rc.appendChild(d); });
      body.appendChild(rc);
    }

    if (m.sym && m.sym.length) {
      body.appendChild(el("div", "mhead", "記号の読み方"));
      m.sym.forEach(function (s) {
        var row = el("div", "msym"), t = el("div", "mt"), x = el("div", "mm");
        texInto(t, s.tex, false);
        x.appendChild(el("b", "", s.read));
        x.appendChild(document.createTextNode(fillText(s.mean)));
        row.append(t, x); body.appendChild(row);
      });
    }

    if (m.why) {
      body.appendChild(el("div", "mhead", "なぜこの式なの？"));
      body.appendChild(el("p", "mwhy", fillText(m.why)));
      var b = el("button", "mbtn", "🔊 HARIIに読んでもらう");
      b.type = "button";
      b.onclick = function () { say(fillText(m.why)); };
      body.appendChild(b);
    }

    if (m.code && m.code.length) {
      body.appendChild(el("div", "mhead", "式とコードの対応（式のこの部分 → コードのこの部分）"));
      m.code.forEach(function (c) {
        var row = el("div", "mcode"), t = el("div", "mt");
        texInto(t, c.tex, false);
        row.append(t, el("div", "arrow", "↓ コードでは"), el("pre", "", c.py));
        body.appendChild(row);
      });
    }
  };

  // 記号ずかん：ここまでに出てきた記号を集める（同じ記号は最初の1回だけ）
  window.drawZukan = function (lessons, upto) {
    var box = document.getElementById("zukanList");
    if (!box) return;
    box.innerHTML = "";
    var seen = {}, n = 0;
    lessons.forEach(function (l) {
      if (l.id > upto || !l.math) return;
      (l.math.sym || []).forEach(function (s) {
        if (seen[s.tex]) return;
        seen[s.tex] = true; n++;
        var d = el("div", "zk"), t = el("div", "zt");
        texInto(t, s.tex, false);
        d.append(t, el("div", "zr", s.read), el("div", "", fillText(s.mean)), el("div", "small", l.title));
        box.appendChild(d);
      });
    });
    if (!n) box.appendChild(el("p", "small", "レベルを進めると、ここに記号が集まっていきます。"));
  };
})();
