#!/usr/bin/env python3
"""Create a simple HTML + Markdown skeleton for a crypto due-diligence report."""
from __future__ import annotations
import argparse
from pathlib import Path
from datetime import datetime

CSS = """
:root{--bg:#0c1220;--panel:#121a2c;--ink:#e8eefc;--muted:#aab6d3;--good:#86efac;--warn:#fde68a;--bad:#fca5a5;--blue:#67e8f9}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.62 -apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans TC',sans-serif}.wrap{max-width:1080px;margin:auto;padding:28px}.hero,.card{background:var(--panel);border:1px solid #263550;border-radius:22px;padding:20px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.num{font-size:28px;font-weight:800}.muted{color:var(--muted)}table{width:100%;border-collapse:collapse;margin:16px 0;background:var(--panel);border-radius:16px;overflow:hidden}th,td{padding:12px;border-bottom:1px solid #263550;text-align:left}.tag{border-radius:999px;padding:3px 9px;background:#263550}.bad{color:var(--bad)}.warn{color:var(--warn)}.good{color:var(--good)}@media(max-width:850px){.grid{grid-template-columns:1fr}.wrap{padding:16px}}
"""

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("project", help="Project/token name, e.g. Sui")
    p.add_argument("--out", default=".", help="Output directory")
    p.add_argument("--date", default=datetime.now().strftime("%Y-%m-%d"))
    args = p.parse_args()
    out = Path(args.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    slug = ''.join(c.lower() if c.isalnum() else '-' for c in args.project).strip('-') or 'crypto-project'
    html = out / f"{slug}_crypto_research_{args.date}.html"
    md = out / f"{slug}_crypto_research_{args.date}.md"
    html.write_text(f"""<!doctype html><html lang='zh-Hant'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{args.project} Crypto Research</title><style>{CSS}</style></head><body><div class='wrap'>
<section class='hero'><h1>{args.project} 深度硬核調查</h1><p class='muted'>快照：{args.date}｜非投資建議｜請填入已驗證數據與來源。</p></section>
<h2>一頁硬結論</h2><div class='card'><p>填入：真正賭點、目前已驗證、最大未驗證風險。若多項目研究，請各自產出單項目報告，不要先做總排名。</p></div>
<h2>項目定位</h2><div class='card'><p>填入：它在自身賽道解決什麼問題，不照官網複述。</p></div>
<h2>本體實地考察</h2><table><tr><th>主張</th><th>證據</th><th>分級</th></tr><tr><td>官方 / RPC / API</td><td>填入 URL 與方法</td><td><span class='tag'>已驗證 / 官方支持 / 反證</span></td></tr></table>
<h2>核心儀表板</h2><div class='grid'><div class='card'><div class='muted'>Market Cap</div><div class='num'>TBD</div></div><div class='card'><div class='muted'>TVL</div><div class='num'>TBD</div></div><div class='card'><div class='muted'>30d Revenue</div><div class='num'>TBD</div></div></div>
<h2>代幣價值捕獲</h2><div class='card'><p>填入：token 持有人捕獲什麼，哪些尚未證明。</p></div>
<h2>財政健康與熊市建設</h2><div class='card'><p>填入：財庫、runway、grant、財庫本幣反身性、仍在建設的關鍵事。</p></div>
<h2>價格結構與籌碼面</h2><div class='card'><p>填入：相對強弱、前高、OI/funding、CEX 深度、解鎖吸收；基本面只作敘事燃料。</p></div>
<h2>風險矩陣</h2><table><tr><th>風險</th><th>等級</th><th>證據</th></tr><tr><td>估值/收入</td><td><span class='tag bad'>TBD</span></td><td>填入來源</td></tr></table>
<h2>來源</h2><ul><li>填入來源 URL</li></ul></div></body></html>""", encoding="utf-8")
    md.write_text(f"# {args.project} Crypto Research ({args.date})\n\n非投資建議。\n\n## 一頁結論\n\nTBD\n\n## 核心數據\n\nTBD\n\n## 風險矩陣\n\nTBD\n\n## 來源\n\nTBD\n", encoding="utf-8")
    print(html)
    print(md)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
