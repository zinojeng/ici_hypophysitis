# MISSING_FULLTEXT.md — 未取得全文之文獻紀錄

本檔案記錄在三層知識管線中，**經真實性驗證存在、但全文未能落地**的文獻，以及過程中被攔下的資料污染（Polluted PDF）案例。文中若引用這些文獻，一律標 📌（僅 metadata / 經次級全文轉述），禁止對其原文細節做具體斷言。

## 一、驗證存在但全文未取得（📌）

| 文獻 | DOI | 期刊/年 | 未取得原因 | 如何處理 |
|---|---|---|---|---|
| Faje AT, Reynolds K, Zubiri L, et al. Hypophysitis secondary to nivolumab and pembrolizumab is a clinical entity distinct from ipilimumab-associated hypophysitis | 10.1530/EJE-19-0238 | Eur J Endocrinol 2019;181:211–9 | 付費牆；Sci-Hub 該 DOI 於多個 mirror 皆 `no embed/iframe`／`not in database`；出版社直連 HTTP 525 | 其關鍵結論（PD-1/PD-L1 型 hypophysitis 較少 pituitary enlargement、以 isolated ACTH deficiency 為主、發病較晚）已被本地全文 Zhu 2025 consensus、SirDeshpande 2025、van der Leij 2024 明確轉述並附數字，於文中以 📌 引用並溯源至該等次級全文。 |

## 二、過程中被攔下的資料污染案例（Polluted PDF，已剔除）

paper-search-mcp 的 `europepmc` / `openaire` DOI fallback 在數次呼叫中回傳**與請求 DOI 不符的論文**（fuzzy title/DOI 映射錯誤）。每個下載檔都經 `pypdf` 開檔比對第一頁標題，攔下以下污染，全部刪除後改由 PMC render endpoint 或 Sci-Hub 正確取得：

| 請求的論文 | 實際回傳內容（污染） | 攔截方式 |
|---|---|---|
| Husebye 2022 ESE guideline | Nowotny et al. *Prenatal dexamethasone treatment for classic 21-hydroxylase deficiency*（完全不相干） | 開檔第一頁標題比對 |
| Bando 2024 ACTH fluctuation | 僅回傳該文之 1 頁 **Correction (corr1)**，非正文 | 頁數 = 1、標題含 "Correction" |
| Kanie 2021 paraneoplastic | PDF stream 損毀（EOF marker not found） | pypdf 解析失敗 |
| Min 2015 steroid | Simlukafusp phase I study（不相干） | 開檔第一頁標題比對 |
| Iwama 2014（首次 europepmc fallback） | "ICI: From friend to foe" (Rajak) | 開檔第一頁標題比對 |
| Faje 2014（首次 fallback） | 2025 MDPI 不相干論文 | 開檔第一頁標題比對 |
| Faje 2018（首次 fallback） | Wong 2021 HCC ipi/nivo（不相干） | 開檔第一頁標題比對 |

**教訓**：`download_with_fallback` 在缺 `PAPER_SEARCH_MCP_UNPAYWALL_EMAIL` 時，DOI→PMID 的 europepmc 反查極易誤配。凡經該 fallback 落地者，**必須逐檔開啟比對標題**。最終正確取得改走：(1) 有 PMCID 者用 `europepmc.org/articles/{PMCID}?pdf=render`；(2) 付費牆經典文獻用 scihub-mcp（Playwright 繞 DDoS-Guard，需先 `playwright install chromium`）。
