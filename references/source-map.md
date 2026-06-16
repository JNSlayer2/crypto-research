# Crypto Research Source Map｜資料源地圖

必須使用當前的一手或高品質資料源。能用 API 就優先用 API，並在報告附 URL。

## 一般市場資料

- CoinGecko：價格、市值、FDV、流通供給、交易量、開發者 metadata。
  - `https://api.coingecko.com/api/v3/coins/{id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=true&sparkline=false`
- CoinMarketCap：交叉核對價格、排名、FDV。
- Binance/OKX/Coinbase API：若已上市，查 spot/futures volume、order book、open interest。

## DeFi 與鏈上指標

- DeFiLlama chains：`https://api.llama.fi/v2/chains`
- 歷史 chain TVL：`https://api.llama.fi/v2/historicalChainTvl/{Chain}`
- 協議清單：`https://api.llama.fi/protocols`
- DEX overview：`https://api.llama.fi/overview/dexs/{Chain}`
- Fees/revenue overview：`https://api.llama.fi/overview/fees/{Chain}`
- Protocol fees/revenue summary：`https://api.llama.fi/summary/fees/{slug}?dataType=dailyFees|dailyRevenue`
- Stablecoins：`https://stablecoins.llama.fi/stablecoins?chain={Chain}`
- Yields/激勵：`https://yields.llama.fi/pools`

## 用戶活動

- Artemis API/dashboard：DAU、transactions、stablecoin activity（若支援該鏈）。
- Token Terminal：revenue、users、developer metrics（若支援）。
- Dune/Flipside/Allium：app-level 分解；一定要看 methodology。
- 原生 explorer/RPC：總交易數、驗證者、blocks/checkpoints、top contracts。

## Tokenomics

- 官方 token schedule / circulation API 優先。
- 若有 ETF/ETP/trust 文件，SEC filings 或 prospectus 可作為代幣分配交叉證據。
- TokenUnlocks/CryptoRank/Messari 作為第二層解鎖交叉檢查。
- Explorer rich list 只有在 methodology 清楚、且能處理原生幣/合約代幣差異時才採用。

## 團隊與建設

- 官方 docs、GitHub organization、release notes、官方 postmortem。
- 公司/基金會公告可用於融資/grant，但重大資金資訊最好用可靠媒體交叉驗證。
- GitHub：commits、releases、contributors、issues、外部維護者。
- 安全：官方 postmortem、audit reports、Rekt/DeFiLlama hacks、CoinDesk/The Block 等事件報導。


## 價格、技術面與衍生品資料

- CoinGecko/CoinMarketCap：ATH、距高點回撤、市值/FDV、歷史價格快照。
- TradingView 或交易所 K 線：週線/月線結構、前高、成交量、均線、相對強弱。
- Binance/OKX/Bybit API：spot/perp volume、order book depth、open interest、funding rate。
- Coinglass/Laevitas/Velo：OI、funding、清算、basis、期現結構（若可取得）。
- TokenUnlocks/CryptoRank/官方 circulation：解鎖與價格反應對照。
- Explorer/Nansen/Arkham/Bubblemaps：大戶與交易所流入流出；只在來源可靠時使用。

## 資料品質規則

1. 官方 docs 適合查協議設計與排程，但解讀通常偏正面。
2. Dashboard 適合查數據，但 methodology 可能不同；要引用並交叉核對。
3. 新聞適合查事件與融資，不適合單獨證明採用。
4. 社群貼文是弱證據，除非連到資料或官方 artifact。
5. 資料缺失、過時、methodology 不明時，一定要標註不確定性。

## 項目本體實地考察來源

優先查項目自己可驗證的 artifact，並和第三方交叉：

- 官方 docs / `.md` 文件 / `llms.txt`：適合快速定位可抓取頁面。
- 官方 explorer / Blockscout / Etherscan-like API：查 chain stats、blocks、transactions、contracts、rich list。
- RPC endpoint：`eth_chainId`、`eth_blockNumber`、`eth_getBlockByNumber` 抽樣；抽樣結果只能證明鏈活著與短時間活性。
- 官方 token / treasury / metrics API：供給、財庫、用戶、app 指標；若官方 API 之間數字不一致，必須在報告中列入口徑風險。
- 官方 governance/forum/proposal：查供給重發行、財庫支出、升級、grant；proposal 通過不等於已產生需求。
- 官方 app / waitlist / testnet / mainnet product：實際操作優先於新聞稿；waitlist 與合作公告只能算需求訊號。

