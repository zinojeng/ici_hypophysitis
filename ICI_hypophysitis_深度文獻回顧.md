# ICI 相關腦下垂體炎與垂體功能低下：深度文獻回顧

> **這份文件是什麼**：以 `ICI_hypophysitis.md`（研究大綱）為起點，執行「三層外部知識管線 + 第二輪深挖」，把大綱背後真正的一手與指標性文獻**全文落地**後重新閱讀、比對、綜整而成的深度回顧。全文所有數字、比例、OR/HR、cutoff 皆逐字（verbatim）取自本地全文 Markdown，可被 `grep` 驗回原始 PDF。
>
> **符號**：📄 = 本地全文驗證（PDF 下載、開檔比對標題、LlamaParse 轉 MD、可 grep）｜📌 = 僅 metadata／經次級全文轉述。引用編號對應 `_citations.md`。
>
> **語料規模**：第一輪 6 篇種子文獻 + 第二輪 13 篇指標性文獻 = **19 篇全文（📄）**，另 1 篇（Faje 2019, EJE）經次級全文轉述（📌）。

---

## 摘要

免疫檢查點抑制劑（ICI）相關的垂體毒性，其臨床與研究核心早已不是「ICI 會造成低 cortisol」這句話，而是四個層層遞進的問題：**它究竟是哪一種垂體毒性、如何可靠診斷、如何避免致命的 adrenal crisis，以及在荷爾蒙替代後如何維持或重新開始抗癌治療。** 2025 年由 25 位國際專家以 modified Delphi 法建立的共識疾病定義 [1]，把過去混用的名詞正式拆解為 **ir-hypophysitis（垂體炎，造成續發性/中樞性腎上腺功能不全）** 與 **ir-adrenalitis（腎上腺炎，造成原發性腎上腺功能不全）** 兩個分別以 **ACTH 為關鍵鑑別點**的診斷，並各自給予 definite / probable / possible 分級 [1]。

本回顧環繞兩條主軸展開，也就是使用者指定要「思考背後思維」的兩個章節：**（一）疾病命名與分類的知識論**，以及**（二）CTLA-4 型與 PD-1/PD-L1 型兩大致病典範**。全文從一手機轉研究（Iwama 2014 [7]、Caturegli 2016 [8]、Kanie 2021 [14]）、指標性世代研究（Faje 2014 [9]、Min 2015 [11]、Faje 2018 [10]）、唯一一項隨機對照試驗（CORTICI, Theiler-Schwetz 2025 [12]）、biomarker 研究（Kobayashi 2021 [13]、Bando 2024 [17]、Quandt 2023 [18]）到臨床指引（ESE, Husebye 2022 [19]）逐一深讀，最後收斂為前瞻性的臨床照顧建議。

---

## 方法：三層知識管線 + 第二輪深挖

1. **第一層（外部搜尋與真實性驗證）**：以大綱 `ICI_hypophysitis.md` 內的 8 條 References 為種子，經 PMID/DOI 驗證後鎖定 6 篇可取得全文的核心文獻。
2. **第二層（全文落地）**：`paper-search-mcp` 的 `download_with_fallback`（OA-first）為主、Europe PMC render endpoint 與 scihub-mcp 為備援，取得 PDF 後以 **LlamaParse（agentic parse）** 轉 Markdown。**每一個 PDF 都開檔比對第一頁標題／作者／語言與 metadata 是否一致**，攔下約 7 份 sci-hub/OA fuzzy-match 造成的「內容錯誤型污染 PDF」（詳見 `MISSING_FULLTEXT.md`）。
3. **第二輪深挖**：以 6 篇第一輪全文的 References 段落抽取被高頻共引的 seminal papers（Iwama 2014、Caturegli 2016、Faje 2014/2018/2019、Min 2015、Husebye 2022、CORTICI RCT、Kobayashi 2021、Kanie 2021、Percik 2020、Patel 2024、Bando 2024、Quandt 2023），重跑第一層 + 第二層，共取得 13 篇第二輪全文。
4. **第三層（幻覺校正）**：所有百分比、樣本數、OR/HR、cutoff 逐一 `grep` 回本地 MD；DOI 以 doi.org / Crossref resolve；13 類幻覺逐項稽核。
5. **硬規則**：LLM 只做組織與改寫，事實一律以外部全文為準、可 grep 驗回。

---

# Part I ── 命名與疾病分類：一個正在收斂的知識論

## 1.1 為什麼「定義」是整個主題的第一章

不同研究的發生率、預後與恢復率差異，很大一部分不是生物學差異，而是**定義差異**。同一位病人：只要你把診斷門檻放在「有頭痛 + MRI 腫大」，他叫 hypophysitis；放在「單獨 ACTH 缺乏、影像正常」，他叫 isolated ACTH deficiency；放在「≥2 條軸長期缺乏」，他叫 hypopituitarism。這三個名字描述的常常是**同一個病在不同時間窗、不同 ICI 類別下的切片**。

Percik 等人（2023, EC-22-0513，本回顧經次級全文轉述）提出、並被 van der Leij 2024 [4] 與 Angelousi 2025 [2] 明確採用的三分法，把這條線畫清楚：

- **IR-hypophysitis**：保留給**有症狀期**——有頭痛、影像顯示垂體發炎/腫大者；
- **isolated ACTH deficiency（IAD）**：PD-(L)1 誘發、無局部症狀、無其他垂體軸異常、影像無垂體炎證據者；
- **IR-hypopituitarism**：長期**≥2 條**垂體荷爾蒙缺乏。 〔van der Leij 明言「Our results underscore the use of this new nomenclature」[4]〕

## 1.2 2025 國際共識如何重新畫線 [1]

Zhu 等人（J Immunother Cancer 2025;13:e011865 📄 [1]）以 RAND/UCLA 法、25 人專家團、兩輪投票，**Survey 1 的 41 條陳述全數達成共識** [1]，把垂體-腎上腺疾病拆成兩個核心診斷，並以 **ACTH 為分水嶺**：

| | **ir-Hypophysitis（續發性/中樞 AI）** | **ir-Adrenalitis（原發性 AI）** |
|---|---|---|
| 病灶 | 垂體發炎 | 腎上腺發炎 |
| Cortisol | 低 | 低 |
| **ACTH** | **低／不當地正常（< ULN）** | **高（definite > 2×ULN；probable 1–2×ULN）** [1] |
| 礦皮質素 | 正常 | 缺乏（低鈉、高鉀、renin 升高） |
| 發生率 | anti-CTLA-4 5.6%、combination 8.8–10.5%、anti-PD-1/PD-L1 0.5–1.1% [1] | < 1% [1] |

共識同時給出可操作的生化門檻：**definite ir-hypophysitis** = 早晨 cortisol < 5 mcg/dL（138 nmol/L）+ 低／不當正常 ACTH；**intermediate cortisol（5–13 mcg/dL；138–359 nmol/L）** 則需在「距垂體受損不早於 6 週」時做 cosyntropin 反應不足佐證 [1]。並援引資料指出**早晨 cortisol < 5 mcg/dL 最能預測 AI，> 13 mcg/dL（365 nmol/L）最能預測正常 HPA 軸**，但兩者皆非絕對、與 assay 相關 [1]。

一個關鍵的臨床時窗判準：共識把**歸因窗口**訂為「ICI 治療中或距最後一劑 12 個月內」，其依據是「**94% 需住院的 E-irAE 發生在 ICI 起始後 12 個月內**」[1]。

## 1.3 「這一章背後的思維」——超越證據等級的三個判斷

第一個要「思考背後思維」的章節就是分類。它的深層意義不只在證據等級（共識屬 expert consensus，非 RCT），而在三個知識論選擇：

1. **從「症候」到「解剖-免疫定位」**：舊框架把所有「低 cortisol」丟進一個桶；新框架逼你先問**病灶在垂體還是腎上腺**（ACTH 定位），再問**在垂體是廣泛還是選擇性corticotroph**。Percik 2020 [15] 甚至畫出一個把「diffuse hypophysitis／isolated corticotroph damage／adrenalitis」映射到「前葉各軸 × 標靶腺」的模型 [15]。分類本身變成一張**致病地圖**。
2. **isolated ACTH deficiency 被「折疊」進 hypophysitis 的張力**：2025 共識並未把 IAD 立為獨立診斷，而是把它視為 ir-hypophysitis 「最常見且幾乎永久」的表現型 [1]；但 Percik/van der Leij 學派主張它在臨床上（無症狀、影像正常、單軸）值得獨立命名 [4,15]。這個未完全收斂的張力，正是不同研究發生率異質的根源。
3. **分類是為了「可比較」而非「完美」**：共識明說標準化分級的目的，是讓真實世界與臨床試驗資料能一致擷取、支撐未來的 biomarker 與風險分層研究 [1]。換言之，定義的價值在於**降低下游所有研究的雜訊**。

---

# Part II ── 兩大致病典範：CTLA-4 型 vs PD-1/PD-L1 型

這是第二個要「思考背後思維」的章節，也是整個主題最深的一層。表面上兩型只是「發生率與影像不同」，實際上它們代表**兩種完全不同的免疫傷害機轉**，並因此推導出不同的臨床行為。

## 2.1 CTLA-4 型：抗體直接打在垂體上的「on-target」發炎

Iwama 等人（Sci Transl Med 2014 📄 [7]）是奠基性的機轉論文。核心發現：

- **CTLA-4 抗原「異位」表現在一部分垂體內分泌細胞上**（小鼠中主要在 PRL- 與 TSH- 分泌細胞，GH/ACTH/FSH 細胞與 folliculo-stellate 細胞為陰性）[7]；CTLA-4 mRNA 在全部 10 個小鼠垂體皆可測得，低於脾與胸腺、但高於甲狀腺 [7]。
- **單次注射 CTLA-4 抗體即可在垂體引發古典途徑補體沉積**（PRL 細胞上 C3 4 ± 1%、C3d 7 ± 2%；PRL 與 TSH 細胞上 C4d 6 ± 2%），control IgG 則無 [7]；抗 CTLA-4 組垂體單核細胞浸潤 30 ± 9／高倍視野 vs control 3 ± 1（P = 0.001）[7]。
- **抗體亞型決定毒性**：ipilimumab 為 IgG1（會固定補體），跨 21 個臨床試驗 hypophysitis 平均發生率約 4%（106/2853，range 1–25%）；tremelimumab 為 IgG2（補體固定弱），僅 1%（10/917）[7]。
- 病人層面：20 位病人中 7 位有 hypophysitis，其**垂體抗體在 baseline 皆陰性、發病後全部轉陽**，13 位無 hypophysitis 者則全陰 [7]。

Caturegli 等人（Am J Pathol 2016 📄 [8]）提供了**第一份病理證實**的屍檢證據，把機轉補完為 **type II（IgG 依賴的補體固定 + 吞噬）+ type IV（T 細胞依賴）合併型過敏反應**：

- Index case（79 歲、間皮瘤、tremelimumab 10 mg/kg）前葉近乎全毀（約 30% 實質壞死、其餘纖維化，僅少數腺泡殘留），thyrotroph/gonadotroph 消失 [8]；
- **抗體亞型專一性沉積**：tremelimumab 為 IgG2，垂體細胞上驗到 IgG2 而無 IgG1，且 C4d 沉積於細胞與血管 [8]；CD68+ 巨噬細胞吞噬內分泌細胞碎片、CD4+/CD20+ 淋巴細胞浸潤與異位淋巴濾泡（type IV）[8]；
- 秒殺一個常見誤解：屍檢資料庫中 5 位 ipilimumab 病人（皆 3 mg/kg）**全部無臨床 hypophysitis**——**同劑量不同人結果不同**，作者推測與**個體垂體 CTLA-4 表現量差異**有關（37 個手術垂體腺瘤 + 11 個正常垂體證實表現量差異極大）[8]，並提出以 CTLA-4 genotyping/表現量做風險分層 [8]。

臨床表現型（CTLA-4 型的「指紋」）由 Faje 2014 [9]、Min 2015 [11]、Faje 2018 [10] 三個 MGH/Dana-Farber 世代夯實：

- **發生率高**：ipilimumab 單藥 hypophysitis 11%（17/154）[9]、13%（25 例，95% CI 9–19%）[11]、up to 12% [10]；
- **早發**：中位發病 8.4 週（IQR 6.9–10.3）[9]、9 週（range 5–36）[11]；
- **多軸受損 + 垂體腫大**：Faje 2014 中**中樞甲狀腺低下發生於全部 IH 病例**、17 例全部有瀰漫性垂體腫大且腫大常先於臨床診斷、非 IH 病人 26 位序列 MRI 皆無腫大（高專一性）[9]；
- **男性、年長為風險因子**：男性 15.6% vs 女性 3.6%（OR 4.73）[9]、男 16.1% vs 女 8.7% [11]——**與經典 lymphocytic hypophysitis 女多於男（1:6）相反** [11]；
- **腫大快速消退、與類固醇劑量無關**：Faje 2018 顯示影像消退 1 個月內 52%、2 個月 82%、3 個月 100%，高低劑量無差（P = 1.00），甚至 4 天即消退 [10]。

## 2.2 PD-1/PD-L1 型：corticotroph 選擇性、常為 paraneoplastic 的「isolated ACTH deficiency」

PD-1/PD-L1 不表現於垂體，抗體無法直接打垂體，於是機轉走另一條路。Kanie 等人（Cancer Immunol Immunother 2021 📄 [14]）提出並證實 **paraneoplastic（腫瘤旁腫瘤症候群）模型**：

- 20 位 ICI-RH（18 位 PD-1/PD-L1、2 位 combination），**全部有 ACTH 缺乏**，僅 3 位加 TSH、1 位加 LH/FSH 缺乏 [14]；
- 3/20（15%）驗到 anti-pituitary antibody，其中 2 例為 **anti-corticotroph（anti-POMC）**；這兩位（case #2、#14）的腫瘤（惡性黑色素瘤、腎細胞癌）**異位表現 ACTH**，且血清專一辨識 29-kDa 的 POMC，其他病人與健康對照皆無此 band [14]；
- 由此推導 **10% 的 PD-1/PD-L1 型 hypophysitis 與 anti-corticotroph 自體免疫有關** [14]；
- 機轉解釋：腫瘤異位表現 ACTH/POMC（跨癌別並不罕見，而異位表現其他垂體荷爾蒙極罕見），誘發 POMC 專一的自體反應 T 細胞與抗體，經 ICI 放大後**選擇性摧毀 corticotroph** [14]——這正好解釋為何 PD-1/PD-L1 型如此偏好 isolated ACTH deficiency；
- 發病時程也分層：combination 9.0 週、PD-1 20.5 週、PD-L1 54.0 週 [14]。

Percik 2020（Autoimmun Rev 📄 [15]）從流行病學把這件事推向臨床主軸：**IAD 已從免疫治療前的罕見病，變成 ICI 相關 HPA 軸傷害的主流**——1615 位中 IAD 14 位（0.87%）、hypophysitis 6 位（0.37%）、adrenalitis 0 位 [15]；

- **風險因子**：同時（合併或序貫）暴露於 PD-1/PD-L1 + ipilimumab 相較單用 PD-1/PD-L1，IAD 勝算 OR 6.98（95% CI 2.38–20.47, p<0.001）[15]；**女性** OR 3.67（95% CI 1.13–11.84, p=0.03）[15]；ICI 種類數 1/2/3 種對應 0.4%/2.8%/6.1%（p<0.001）[15]；**ipilimumab 單藥 0/17 例 IAD** [15]；
- **表現隱匿**：asthenia 100%、anorexia 64%、噁心/嘔吐 64%，礦皮質素功能保留（無鹽渴、無高鉀、無低血糖）故易被漏 [15]；發病中位 5.8 個月（range 3–16）、平均 8 個 ICI cycle [15]；
- 腎上腺**體積縮小**（右 14.7%、左 17.6%，p=0.021/0.0069）但 FDG-PET 無攝取，佐證病灶在中樞（corticotroph）而非腎上腺 [15]。

Patel 2024（Endocr Connect 📄 [16]）把「corticotroph 選擇性」講到最透徹，並提出**它根本是「corticotroph 的專病」**：

- 954 位 ICI 病人中 37 位（3.9%）hypophysitis [16]；**cortisol/ACTH 缺乏 100% 永久不恢復**（中位追蹤 3.5 年、最長 6.5 年，10 位在 >3 年正式複測仍無改善，全體存活者終身替代）[16]；ACTH 在 28 位量測者全部 < 10 ng/L [16]；
- **其他軸的異常是暫時的「旁觀者效應」**：raised prolactin 5/31（16%）、hypogonadotrophic hypogonadism 8/34（24%），多會自行緩解，故不應過度治療 [16]；IGF-1 在 26/26 正常 [16]；
- **一個獨特的影像指紋**：前葉「linear striations（線狀條紋）」出現在 7/27 掃描、且**發病 3 個月後就看不到**，其位置對應 corticotroph 最密集的前中葉區域，從解剖上支持「細胞型選擇性攻擊」[16]；垂體/柄腫大 7/27 且**全部發生在 dual PD-1+CTLA-4 病人**、皆消退 [16]。

Kobayashi 2021（JITC 📄 [13]）用 biomarker 把兩型的**免疫時序差異**釘死：

- **anti-PD-1 驅動的 IAD 常在 baseline 就有 anti-pituitary antibody（APA）**（11/17, 64.7% vs 對照 1/40, 2.5%），對應「PD-1 作用於 effector phase、活化既存自體反應 T 細胞」[13]；baseline APA 陽性對 IAD 診斷 specificity 97.5%、PPV 91.7% [13]；
- **anti-CTLA-4 誘發的 hypophysitis 在 baseline APA 全陰、治療中才 de novo 轉陽**（3/4，發病前 2–3 週），對應「CTLA-4 作用於 priming phase、誘發全新自體免疫」[13]。

## 2.3 兩型對照總表（皆逐字取自本地全文）

| 特徵 | **CTLA-4 型** | **PD-1/PD-L1 型** |
|---|---|---|
| 機轉 | 抗體直接結合垂體 CTLA-4 → type II（補體 C3/C3d/C4d、吞噬）+ type IV [7,8] | PD-1/PD-L1 不在垂體 → paraneoplastic：腫瘤異位 ACTH/POMC → anti-corticotroph 自體免疫 [14,15] |
| 發生率 | 5.6%（combination 8.8–10.5%）[1]；ipilimumab 單藥 11–13% [9,11] | 0.5–1.1% [1]；PD-1/PD-L1 單藥約 1% |
| 發病時間 | 早（中位 ~8.4–10.5 週）[9,19] | 晚（中位 27 週）[19]；PD-L1 可達 54 週 [14] |
| 荷爾蒙缺乏 | 多軸 panhypopituitarism（ACTH 95%、續發甲低 85%、性腺 75%）[19] | 多為 isolated ACTH deficiency（97%）+ 低鈉（63%）[19] |
| MRI 異常 | 常見（up to 80% [1]；81% [19]；ipilimumab 全部腫大 [9]） | 少見（< 20% [1]；18% [19]） |
| APA 時序 | baseline 陰、治療中轉陽（de novo）[13] | baseline 常已陽性 [13] |
| 性別傾向 | 男 > 女 [9,11] | 女性為 IAD 風險因子 [15] |
| **ACTH 軸恢復** | **幾乎不恢復** [1,9,11] | **幾乎不恢復** [15,16,18] |

## 2.4 「這一章背後的思維」——為什麼分兩型比證據等級更重要

1. **同一個臨床終點（永久 ACTH 缺乏），兩條完全不同的因果路徑**。這解釋了一個看似矛盾的現象：ACTH 軸兩型都難恢復，但**別的軸不一樣**——CTLA-4 型的 TSH/性腺軸因為是「廣泛發炎後」，反而**有較高恢復機會**（van der Leij: 恢復率 ACTH 0%、TSH 92%、LH/FSH 70% [4]）；PD-1 型的其他軸異常則是暫時旁觀者效應 [16]。臨床推論：**不要對 ACTH 軸嘗試停藥複測，但值得在 3 個月後重評 TSH/性腺軸** [4]。
2. **機轉決定 biomarker**。因為兩型免疫時序不同，同一個 biomarker（APA）在兩型的意義相反：對 PD-1 型看 **baseline**，對 CTLA-4 型看 **治療中 seroconversion** [13]。這是「機轉思維」直接改寫「監測策略」的範例。
3. **「isolated ACTH deficiency」可能是一種 paraneoplastic 現象**，意味著它與**腫瘤本身的抗原表現**相連——這打開了一個尚未被利用的推論：發生 IAD 是否代表更強的抗腫瘤免疫、更好的預後？（見 Part VI）。

---

# Part III ── 診斷：ACTH 判讀的陷阱、動態測試與影像的限度

## 3.1 生化診斷：ACTH「正常」不能排除腎上腺功能不全

這是本回顧最具臨床衝擊的一節。Ishibashi 2025（Front Endocrinol 📄 [5]）挑戰了「ACTH 在參考範圍內就排除中樞 AI」的直覺：

- 49 位 ICI-IAD 中，**14.3%（7/49）屬「ACTH-preserved（≥10 pg/mL）」**，其 cortisol 卻與 ACTH-depleted 組一樣低（1.4 vs 0.55 µg/dL, p=0.35，無顯著差）[5]；
- 其中接受 short Synacthen test 者反應皆不足（peak cortisol < 18 µg/dL；全體 24 位受測、preserved 組 3 位），且 CRH 刺激後 ACTH 反應皆 < 1.5 倍基礎值 [5]；
- **gel filtration chromatography 在全部 3 位 preserved 病例驗到 high-molecular-weight（HMW）ACTH**（corrected peak 5.3 vs 1.9 pg/mL, p=0.017）——即分泌了**結構異常、生物活性低的 ACTH** [5]；LC-MS/MS 顯示上下游類固醇一致被壓抑（各步驟 p 皆不顯著），代表無論 ACTH 數字多少，類固醇生成都塌了 [5]；
- 全部 ACTH-preserved 病例都是 anti-PD-(L)1 單藥，combination 病例全在 depleted 組 [5]。

**臨床推論**：**不能單用 basal ACTH 排除 AI**；初評應同時看症狀 + ACTH + cortisol，遇到「ACTH 相對 cortisol 不當偏高」時要動態測試 [5]。

Bando 2024（JITC 📄 [17]）從另一端補上：**ACTH 在發病前會「先升後崩」**——ICI-RH 病人發病前 ACTH 由 pre 37.4 升到 peak 64.4 pg/mL（1.72 倍, p=0.0026），但 cortisol 不同步上升（11.8→14.5 µg/dL, p=0.1742），ACTH/cortisol 比上升（3.30→4.60, p=0.0070）[17]；ACTH peak 到發病中位 70 天 [17]，提供了**發病前的預警窗口**。此升高被解讀為與 paraneoplastic 模型一致（分泌弱活性 ACTH isoform、腫瘤流出 bioinactive ACTH）[17]。

## 3.2 動態功能測試的陷阱

- **早期中樞 AI，腎上腺尚未萎縮，250 µg cosyntropin test 可能偽陰性**：2025 共識明確「de-emphasize」近期發病續發 AI 的 cosyntropin，因為它可以「數週內都偽正常」，只適合 rule in、不適合 rule out [1]；Quandt 2023 亦註明 per NCCN，診斷 CPI-hypophysitis **不需** cosyntropin [18]。
- 各家 cutoff（皆 assay-dependent）：CORTICI [12] 採早晨 cortisol < 3 µg/dL（83 nmol/L）示中樞 AI、> 15 µg/dL 排除，中間帶做刺激測試（peak < 18.1 µg/dL 為 AI）；Patel 2024 [16] 用 short Synacthen「30/60 分 cortisol 上升 ≥ 200 nmol/L 到 ≥ 440 nmol/L」排除；Kanie/Kobayashi [13,14] 用 CRH 100 µg（peak cortisol < 18 µg/dL + ACTH 反應 < 2 倍）。
- **測試前務必扣除外源類固醇干擾**：Patel 註明做 Synacthen 前應停治療劑量類固醇、抽血當天先不給早上 hydrocortisone、若用了吸入/外用/眼藥水類固醇則取消測試 [16]。

## 3.3 影像（MRI）：不是診斷必要條件

Angelousi 2025（J Neuroendocrinol 📄 [2]）以生化確診世代做縱向 MRI，把「影像的限度」量化：

- baseline MRI 異常僅 **53.3%（32/60）**，最常見是垂體腫大（25%，15/60）[2]；
- **58.8% 病人兩次影像都正常**——證明「正常 MRI 不能排除 ir-hypophysitis」[2]；
- 只有「**多軸缺乏**」獨立預測 MRI 異常（multivariable OR 3.67, 95% CI 1.01–13.33, p=0.048）；isolated ACTH deficiency 者影像多正常 [2]；
- **影像會動態演變**：初期腫大者 57.1% 在追蹤時轉為體積縮小，支持「發炎→萎縮/empty sella」模型 [2]；corticotrope 軸恢復僅 1/66（1.5%）[2]。

指引在此**分歧**：ESE 即使有症狀也不常規建議垂體 MRI，ESMO 則支持早期 MRI [2]——本回顧視此為需前瞻性研究解決的缺口。多份研究一致主張：**診斷靠臨床 + 生化，不靠影像**（Ohta 2025 系統回顧中影像 96.9% 有做但 75% 正常 [6]；CORTICI 僅 2/18 有典型 MRI 徵象 [12]；Bando 21 位造影者無一腫大 [17]）。

## 3.4 臨床表現與診斷延遲

Ohta 2025（Front Endocrinol 系統回顧 📄 [6]）綜整 64 個案例：中樞 AI（hypophysitis/IAD）佔 **92.2%（59 例）**、原發 adrenalitis 僅 7.8%（5 例）[6]。

- 最早/最常見症狀：**疲倦 67.2%**、噁心 28.1%、食慾差 25.0%、低血壓 21.9% [6]；73.7% 病人有 ≥3 個同時症狀（症狀叢集是紅旗）[6]；
- 支持性生化線索：**低鈉（< 130 mmol/L）42.2%、eosinophilia 28.1%**、低血糖 18.8% [6]；晨間 cortisol < 5 µg/dL 者達 90.6% [6]；
- **15.6% 在停藥後才發病**（最長停藥後 8 個月）[6]——長期監測不可省；
- ACTH 軸恢復僅 9.4%（6/64）[6]，26.6% 在內分泌監督下安全 restart ICI，31.3% 達客觀腫瘤反應 [6]。

---

# Part IV ── 高劑量類固醇的爭議：從觀察研究到第一個 RCT

## 4.1 觀察證據：高劑量無益，甚至有害

- **Min 2015（Clin Cancer Res 📄 [11]）**：ipilimumab hypophysitis 中，**高劑量類固醇（HDS，> 30 mg hydrocortisone/日 > 1 週）沒有改善內分泌恢復頻率或時間**；續發 AI **恢復率 0%**，13/13 在停 HDS 後 2–12 月複測仍持續 AI [11]；HDS 組續發甲低恢復反而較差（46% vs 89%, Fisher p=0.07）[11]；一年存活 HDS 80% vs 無 HDS 89%（log-rank p=0.33，數字上更差）[11]。結論：**建議荷爾蒙替代、不常規 HDS**。
- **Faje 2018（Cancer 📄 [10]）**：以「同一種 irAE、不同類固醇劑量」的設計移除 irAE 本身預示較好預後的干擾，發現 **HDS 與顯著較短 OS 與 TTF 相關**（univariate OS HR 0.24, P=.002 favoring low-dose；multivariate OS HR 0.24 [95% CI 0.07–0.62]）[10]；PFS 亦然（HR 0.36, 95% CI 0.14–0.77, P=.007）[10]；**這是第一篇提示高劑量類固醇可能削弱 ICI 抗腫瘤效益的研究**。機轉上，glucocorticoid 抑制 IL-2 與 IFN-γ 訊號，而 IFN-γ 訊號缺陷會使腫瘤對 anti-CTLA-4/PD-1 產生抗性 [10]。

## 4.2 唯一的 RCT：CORTICI [12]

Theiler-Schwetz 2025（Ann Med 📄 [12]）是**第一個、也是目前唯一**比較高劑量（prednisolone 1 mg/kg，7 週 taper）vs 生理替代（hydrocortisone 20 mg/日）的隨機對照試驗：

- 20 位隨機、18 位完成（8 高劑量、10 替代）[12]；
- **主要終點：兩組皆無任何一位腎上腺功能恢復**（"None of the patients in neither group experienced a recovery in adrenal function"）[12]；
- **高劑量有害**：對 HbA1c 有顯著不利治療效應（mean effect 5.16, 95% CI 0.31–10.02, p=0.039）[12]；高劑量組 osteocalcin 4 週內顯著下降（20.3→8.8 ng/mL, p=0.043）[12]；
- MRI 僅 2/18 有典型 hypophysitis 徵象 [12]；
- **結論**：生理性 glucocorticoid 替代是首選；高劑量只保留給壓迫症狀（optic chiasm compression）[12]。

## 4.3 收斂共識

2025 共識 [1]、ESE 指引 [19]、Faje 2014 [9]、Kanie 2021 [14]、Caturegli 2016（警告高劑量在 CTLA-4 型「未必有益」[8]）全部收斂到同一句話：**hypophysitis 的治療主軸是荷爾蒙替代，不是免疫抑制；高劑量類固醇只保留給視神經/視交叉壓迫或難治頭痛等 mass effect。** ESE 進一步定調：adrenal crisis 時 100 mg hydrocortisone IV/IM 後每 6 小時 50 mg [19]；標準替代 hydrocortisone 15–25 mg 分次、避免用 dexamethasone 做替代 [19]。

---

# Part V ── Biomarker 與早期預測

| Biomarker | 證據 | 臨床意涵 |
|---|---|---|
| **baseline anti-pituitary antibody（APA）** | PD-1 型 IAD baseline 陽性 64.7%，specificity 97.5%、PPV 91.7% [13] | 治療前可標記 PD-1 型 IAD 高風險者 [13] |
| **治療中 APA seroconversion** | CTLA-4 型發病前 2–3 週轉陽（3/4）[13] | 序列監測可預警 CTLA-4 型 hypophysitis [13] |
| **susceptible HLA** | IAD：Cw12、DR15、DQ7、DPw9 顯著升高 [13]；美國世代 **DQ0602 39.4% vs 21.5%, P=0.01**（有別於 sporadic lymphocytic 的 DQ8/DR53）[18] | 風險分層候選；提示 HLA-restricted 抗原呈現機轉 [18] |
| **anti-corticotroph / anti-POMC 抗體** | 10% PD-1/PD-L1 型 [14]；對應腫瘤異位 ACTH [14] | 辨識 paraneoplastic 亞群 [14] |
| **ACTH 縱向波動** | 發病前 1.72 倍升高、peak 到發病 70 天 [17] | 潛在最早的預警訊號 [17] |
| **eosinophilia / 低鈉** | 一旦出現常代表 AI 已在發生 [6,17] | 支持性、非最早 [17] |

**深層意義**：biomarker 研究的方向已從「找一個泛用標記」轉向「**依機轉分型設計標記**」——因為 CTLA-4 型與 PD-1 型的免疫時序不同，同一標記要用在不同時間點 [13]。ESE 指引亦持保留：APA、21-OH 抗體、HLA 目前**皆不建議常規使用**，因非 irAE 專一 [19]。

---

# Part VI ── 長期恢復、rechallenge 與癌症預後

## 6.1 恢復率（分軸）

- **ACTH 軸幾乎永久缺乏**：van der Leij 0%（27/27）[4]、Min 0% [11]、Patel 100% 不恢復（中位 3.5 年）[16]、Quandt 0 恢復 [18]、Angelousi 1.5% [2]、Ohta 9.4% [6]；
- **TSH/性腺軸較可恢復**（尤其 CTLA-4 型）：van der Leij TSH 92%、LH/FSH 70%，未替代者 TSH 平均 14 天恢復、LH/FSH 104 天 [4]；Quandt 的中樞甲低甚至部分自癒 [18]。
- **臨床推論**：ACTH 軸不必嘗試停藥複測；TSH/性腺軸在 3 個月後可考慮 taper 複評 [4,18]。

## 6.2 是否停藥／rechallenge

一致訊號：**內分泌 irAE（不同於部分器官毒性）在荷爾蒙穩定替代後，通常不需永久停用 ICI**。

- 2025 共識：E-irAE 通常不是停藥指徵，穩定後可續 [1]；
- Ohta：26.6% 安全 restart、31.3% 達客觀反應 [6]；Percik：IAD 不需中斷或延遲免疫治療、腫瘤反應可維持優異（4 位 CR）[15]；Min：停或不停 ipilimumab 都不改變 hypophysitis 結局 [11]；Faje 2014：IH 不必然排除續用 [9]；
- ESE R1.1：**受控的內分泌病不是 ICI 禁忌**，只有嚴重 TED 或視交叉/視神經壓迫的 hypophysitis 才需 MDT 討論中斷 [19]。

## 6.3 hypophysitis 與較佳存活——但當心方法學陷阱

- Faje 2014：IH 中位存活 19.4 vs 8.8 個月（P=.05）[9]；Faje 2018：**所有 hypophysitis 病人 OS 較佳（28.2 vs 9.5 個月, P=.0003），即使高劑量組仍優於無 hypophysitis 組（P=.02）**[10]；Kobayashi：垂體 irAE 經適當替代後與較佳 OS 相關 [13]。
- **方法學警語**（本回顧強調）：這類分析必須用 landmark／time-dependent 模型處理 immortal-time bias、guarantee-time bias、treatment-duration bias——「活得較久所以更有機會發生 irAE」不可被誤讀為「irAE 造成較好存活」。這也是為何 Faje 2018 的「同 irAE、不同劑量」設計特別有價值——它在控制了「有無 irAE」後，仍看到高劑量類固醇的獨立傷害 [10]。

---

# Part VII ── 專章反思：「這兩個章節背後的思維」

使用者要求，除了證據等級差異外，思考分類（Part I）與兩大典範（Part II）兩章背後的思維，並延伸到未來臨床照顧。綜整如下。

## 7.1 證據等級之外，這兩章共享一個「典範轉移」

過去十年 ICI 垂體毒性的研究，其實在完成一次 Kuhn 式的**典範轉移**：

- **舊典範**：一個病（hypophysitis）、一個表現（低 cortisol）、一套處理（類固醇）。
- **新典範**：**病灶定位（垂體 vs 腎上腺，ACTH 為軸）× 機轉分型（CTLA-4 直接補體傷害 vs PD-1 paraneoplastic corticotroph 傷害）× 時間相（發炎期 → 萎縮期）** 三維交織的一張地圖。

分類章（Part I）與機轉章（Part II）不是兩件事，而是**同一個典範轉移的兩面**：定義之所以要重畫，正是因為機轉研究發現了兩種不同的病；而機轉之所以重要，正是因為它讓定義從「描述症候」升級為「標定因果」。

## 7.2 為何「證據等級」不是唯一的評估軸

- 2025 共識與 ESE 指引在形式上是 **expert consensus / GRADE 多為 very-low**，CORTICI 雖是 RCT 但 n=18、單中心 [12]，其餘多為回溯世代與案例系統回顧。若只用證據等級評分，這整個領域會被低估。
- 但這些證據的**一致性（consistency）與機轉合理性（mechanistic coherence）**極高：從小鼠補體沉積 [7]、屍檢病理 [8]、抗體時序 [13]、HLA [18]、到 RCT 的「零恢復」[12]，指向同一個結論。**當多個獨立、方法互異的證據線收斂時，其臨床可信度超過單一 RCT 的分數。** 這正是本主題需要用「證據三角測量」而非「證據金字塔單一排名」來讀的原因。
- 真正的**證據缺口**因此不在「要不要相信兩型不同」，而在幾個具體處：(1) routine vs symptom-triggered cortisol screening 的比較試驗；(2) 早期中樞 AI 動態測試的最佳策略；(3) MRI 最佳時機；(4) 高劑量類固醇在特定亞群是否有益（ESE 明列為待答 [19]）；(5) validated biomarker 與 ACTH 波動的預測效能 [17]。

## 7.3 由此推導的未來臨床照顧藍圖

1. **把「機轉分型」納入床邊決策**：開 anti-CTLA-4 或 combination 者，預期**早發、多軸、MRI 可能腫大**，前 3 個月密切監測、並在 3 個月後重評 TSH/性腺軸是否恢復 [4,9,19]；開 anti-PD-1/PD-L1 者，預期**晚發（可達一年以上甚至停藥後）、isolated ACTH deficiency、MRI 常正常**，監測要拉長、且**不能因 MRI 正常或 ACTH 不低就排除** [5,6,16]。
2. **診斷主軸生化化、去影像化**：以早晨 cortisol + ACTH 為核心，正常 MRI 不排除診斷 [2]；ACTH 正常不排除 AI（考慮 HMW-ACTH）[5]；近期發病者不倚賴 cosyntropin rule-out [1]。
3. **治療主軸替代化、去免疫抑制化**：生理替代為預設，高劑量類固醇僅保留 mass effect [10,11,12,19]；疑似 adrenal crisis 不等結果先給類固醇 [1,19]；先治 AI 再補甲狀腺素（levothyroxine 於 hydrocortisone 後約 3 天再加）[1,12,19]。
4. **把 ACTH 波動與 biomarker 變成「主動預警」**：對高風險者（ipilimumab、combination、女性、baseline APA 陽性）建立 ACTH/cortisol 縱向監測，利用發病前 ACTH 升高的 ~70 天窗口 [13,15,17]。
5. **系統層面**：oncology–endocrinology 聯合門診、標準化 order set、EMR 自動偵測（低鈉/低血壓/新發疲倦/重複類固醇暴露）、急診與住院教育、ICI 停藥後長期監測與責任歸屬、以及對病人與照顧者的 sick-day rules、hydrocortisone 急救包與 steroid emergency card 教育 [6,12,19]。

---

# 未解決的研究缺口（收斂版）

1. 缺乏統一診斷標準造成 incidence 異質——2025 共識是第一步，但 IAD 是否獨立命名仍未收斂 [1,4,15]。
2. 缺乏 routine vs symptom-triggered cortisol screening 的前瞻比較。
3. 早期中樞 AI 的動態測試最佳策略未定（cosyntropin 偽陰性問題）[1,5]。
4. MRI 最佳時機與是否 routine follow-up 未定；ESE 與 ESMO 分歧 [2]。
5. 高劑量類固醇在特定亞群（如嚴重 mass effect）是否有益，需更大 RCT——CORTICI 僅 n=18 [12,19]。
6. ACTH 軸恢復的 predictors 仍不清楚；缺 validated biomarker [17,19]。
7. ICI rechallenge 多為回溯資料 [6]。
8. HMW-ACTH 的功能性 bioassay、anti-corticotroph 抗原的定量 ELISA 尚未建立 [5,13,14]。
9. 新型 combination（如 nivolumab + relatlimab, LAG-3）的垂體毒性仍待累積——CORTICI 已納入 relatlimab 病例 [5,12]。
10. hypophysitis 與存活關聯需 landmark/time-dependent 分析以排除 immortal-time bias [10]。

---

## 結語

ICI 相關垂體毒性研究已從「一個病、一個表現、一套處理」走向「**病灶定位 × 機轉分型 × 時間相**」的三維地圖。這份回顧要回答的，正是使用者原始大綱結尾那四層問題：**它是哪一種垂體毒性（Part I 定義、Part II 機轉）、如何可靠診斷（Part III，尤其 ACTH 正常不排除 AI）、如何避免致命 adrenal crisis（Part III/IV，先治後驗），以及替代後如何維持或重啟抗癌治療（Part VI，穩定後多可續用）。** 兩個核心章節背後的共同思維，是一次尚未完成、但方向明確的典範轉移——而臨床照顧的下一步，就是把這張機轉地圖真正搬到床邊。

---

*語料：19 篇全文（📄）+ 1 篇次級轉述（📌）。所有數字皆逐字取自本地 `原始PDF/*.md`，可 grep 驗回。引用對照見 `_citations.md`；未落地文獻見 `MISSING_FULLTEXT.md`；方法紀錄見 `撰寫方法論.md`。*
