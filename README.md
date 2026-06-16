# crypto-research

繁體中文加密貨幣 / 區塊鏈項目深度調查 skill。

## 核心原則

- 拒絕美化、拒絕社群情緒、拒絕只看新聞。
- 每次研究預設派生 subagents 或獨立驗證流，至少包含反方驗證。
- 完整報告必須做項目本體實地考察：官方 docs / API / explorer / RPC / app / GitHub。
- 多項目研究預設拆成單項目報告，不用小圈排名取代細緻分析。
- 價格相關判斷以價格行為、籌碼、流動性、OI/funding 為主；基本面只作敘事燃料。

## 適用任務

- L1 / L2 / DeFi / RWA / AI / 儲存 / 支付 / 身份網路等項目盡調。
- 財政健康、團隊建設、鏈上真實使用、代幣解鎖與價值捕獲。
- 市場結構、主力博弈、吸籌 / 派發、相對強弱與價格敘事採用。

## 使用方式

把整個 `crypto-research` 目錄放入支援 Codex / Claude style skills 的 skills 目錄，或直接閱讀 `SKILL.md` 作為研究流程規範。

```text
使用 crypto-research 調查 Sui，目前整體區塊鏈踏實度、財政健康、鏈上真實使用、代幣籌碼與未來潛力，產出繁中可視化報告。
```

## 目錄

- `SKILL.md`：主要流程與硬規則。
- `references/research-protocol.md`：完整研究 rubric。
- `references/source-map.md`：資料源與 API 地圖。
- `references/market-structure.md`：價格行為、籌碼與主力博弈分析規則。
- `scripts/make_report_skeleton.py`：產生單項目報告骨架。

## 注意

本 skill 只提供研究流程與報告框架，不構成投資建議。所有資料都應以最新官方來源、鏈上資料與可靠 API 重新驗證。
