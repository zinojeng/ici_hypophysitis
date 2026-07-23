# ICI-related Hypophysitis — 深度文獻回顧

免疫檢查點抑制劑（ICI）相關**腦下垂體炎（hypophysitis）**與**垂體功能低下（hypopituitarism）**的證據導向深度文獻回顧。以研究大綱為起點，執行「三層外部知識管線 + 第二輪深挖 + 多代理敵對稽核」，把一手與指標性文獻**全文落地**後重新綜整而成。

## 核心成品

| 檔案 | 內容 |
|---|---|
| **[`ICI_hypophysitis_深度文獻回顧.md`](ICI_hypophysitis_深度文獻回顧.md)** | **主文**：7 大部分 + 專章反思「兩章背後的思維」+ 未來臨床照顧建議 |
| [`ICI_hypophysitis.md`](ICI_hypophysitis.md) | 原始研究大綱（20 章議題，起點） |
| [`_citations.md`](_citations.md) | 20 篇引用清單（📄 全文 / 📌 轉述）+ DOI + 本地 MD 對照 |
| [`MISSING_FULLTEXT.md`](MISSING_FULLTEXT.md) | 未落地文獻與被攔下的污染 PDF 紀錄 |
| [`撰寫方法論.md`](撰寫方法論.md) | 本次管線執行紀錄與攔下的幻覺案例 |
| [`原始PDF/`](原始PDF/) | 19 篇全文 PDF + LlamaParse 轉的 Markdown |
| [`分析/`](分析/) | 結構化 findings（round1/round2 extractions JSON） |

## 主文結構

- **Part I** 命名與疾病分類：ir-hypophysitis vs ir-adrenalitis vs isolated ACTH deficiency（2025 國際共識如何以 ACTH 重畫線）
- **Part II** 兩大致病典範：CTLA-4 型（抗體直接補體傷害）vs PD-1/PD-L1 型（paraneoplastic corticotroph 選擇性傷害）
- **Part III** 診斷：ACTH 正常不排除 AI、動態測試陷阱、MRI 的限度
- **Part IV** 高劑量類固醇爭議：從觀察研究到唯一的 CORTICI RCT
- **Part V** Biomarker 與早期預測（APA、HLA、ACTH 波動）
- **Part VI** 長期恢復、rechallenge 與癌症預後（含方法學陷阱）
- **Part VII** 專章反思：兩章背後的典範轉移 + 未來臨床照顧藍圖

## 證據基礎

19 篇全文驗證（📄）+ 1 篇次級轉述（📌），涵蓋：奠基機轉研究（Iwama 2014、Caturegli 2016、Kanie 2021）、指標世代（Faje 2014/2018、Min 2015）、唯一 RCT（CORTICI 2025）、biomarker（Kobayashi 2021、Bando 2024、Quandt 2023）、與臨床指引（ESE 2022、2025 國際共識）。

**方法學原則**：LLM 只做組織與改寫；所有事實性數字可 `grep` 驗回本地全文，每份 PDF 皆開檔比對標題以防資料污染。

## 建置管線

`llamaparse_convert.py` — PDF → Markdown（LlamaParse agentic parse，pdftotext fallback）。

---
*本回顧為教育與研究用途之文獻整理，非臨床指引，不構成個別醫療建議。臨床決策請依最新原始文獻與在地指引，並由合格醫療人員判斷。*
