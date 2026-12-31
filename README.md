# GRE 与 TOEFL 备考资料

[GRE](#gre)　·　[TOEFL iBT](#toefl-ibt)　·　[机构网页](#机构网页)　·　[来源与校验](#来源与校验)

资料更新至 **2026-12-31**。本轮检索范围为 **2024-12-31 至 2026-12-31**，按资料版本、文章日期或机构标注筛选，保留此前收录的历年练习。未找到 ETS 公开发布且能核实具体考试日期的近两年实考整卷。机经和考后回忆来自第三方，题目与答案未经 ETS 确认。

| 备考目标 | GRE | TOEFL iBT |
| --- | --- | --- |
| 本轮新增 | [158 个题目来源](gre/kmf/year-end-index.md) · [67 道自测](gre/kmf/year-end.md) · [12 份词汇资料](gre/print-2026/README.md#词汇与易混词) | [12 月 30 日四科回忆](toefl/by-date/2026-12-30.md) · [173 组口语与写作](toefl/responses/README.md) · [四科练习](toefl/fazeel/README.md) · [专项练习与录音](toefl/print-2026/README.md#prepdrills-四科专项) |
| 上次更新 | [机经改写 65 题](gre/kmf/december.md) · [数学入门 12 题](gre/gratis/README.md) · [分科与补充卷 5 份](gre/print-2026/README.md#collegedunia-第二套与补充卷) | [20 份月报](toefl/by-date/monthly.md) · [两场回忆](toefl/by-date/october-2025.md) · [30 套模拟卷和 150 段录音](toefl/print-2026/README.md#concord-四科模拟卷) |
| 做官方练习 | [Test 1 和 3](#gre-官方练习) | [7 套练习和答案](#toefl-官方练习) |
| 查考后回忆 | [25 份机经 PDF](#gre-2025-年机经) · [按年找题](#gre-历年回忆题) | [按 246 个日期找题](toefl/by-date/README.md) · [19 份季报](#toefl-历年季报) |
| 离线自测 | [语文分套自测](gre/verbal/README.md) · [数学解法](gre/kmf/math-review.md) | [邮件写作](toefl/by-date/email.md) · [独立口语](toefl/by-date/talk.md) · [97 份回顾](#toefl-历年回忆题) |
| 分科练习 | [填空、阅读、数学与写作](#gre-专项练习) | [听说读写](#toefl-专项练习) · [音视频](#toefl-音视频) |

**按题练习**　GRE 新索引含 148 道有机经标注的题和 10 道机构标注的新题，其中 30 道在已有社区题库匹配到题干。托福可从[公寓报修邮件](toefl/by-date/2026-12-30.md#邮件)开始，写完对照[同类范例](toefl/responses/email.md#w031)。离线模考需先下载 HTML，再用浏览器打开。

**本机新增下载**　[GRE 12 份](gre/print-2026/files.csv)与[托福 3 份](toefl/print-2026/files.csv)共 382 页，另有 [37 段托福录音](toefl/print-2026/prep-skills.csv)。转载受限或许可待确认的原件、网页摘录与题图留在相应的 `local/` 目录。GitHub 收录原站链接、校验值、开放许可资料与整理后的练习。

**从原站下载**　在仓库根目录按需运行，需 Python 3.9 或更高版本。[下载脚本](fetch_practice.py)核对大小与 SHA256，跳过已下载的同版文件，保留内容不同的已有文件。请遵守原站的使用条件。

```bash
# 本轮的 GRE 词汇 12 份 PDF
python3 fetch_practice.py gre-vocab
# 本轮的 TOEFL 组句、补词、学术词汇 3 份 PDF 和听力、面试 37 段 MP3
python3 fetch_practice.py toefl-skills
# GRE 下载 Collegedunia 8 份 PDF
python3 fetch_practice.py gre
# TOEFL 下载 Concord 第 1、2 套，可选 1 至 30，每套含 PDF 与 5 段 MP3
python3 fetch_practice.py toefl 1 2
```

[ETS 托福考试蓝图](toefl/print-2026/README.md#ets-考试蓝图与规格) · [托福分数对照和 24 所院校的项目链接](toefl/score-data/README.md)。Git 跟踪的 121 份 PDF 共 3,505 页。

## GRE

[官方练习](#gre-官方练习) · [2025 年机经](#gre-2025-年机经) · [历年回忆题](#gre-历年回忆题) · [专项练习](#gre-专项练习)

### GRE 官方练习

**2026–27 考试与成绩**　[ETS 考生手册](gre/ETS-2026/bulletin.pdf)（19 页）含报名与考试日要求。[成绩解读](gre/ETS-2026/score-guide.pdf)（2 页）列出各专业方向的平均分。[百分位表](gre/ETS-2026/percentiles.pdf#page=2)（2 页）可按语文、数学和写作分数查百分位，统计样本来自 2022 年 7 月至 2025 年 6 月。

**按申请方向查分布**　[ETS 成绩解读页](https://www.ets.org/gre/score-users/scores/interpret-scores.html)的 [51 个专业大类](gre/ETS-2026/fields.pdf)和[约 300 个细分专业](gre/ETS-2026/majors.pdf)分别列出语文、数学与写作的分数分布。以[计算机科学](gre/ETS-2026/majors.pdf#page=7)为例，先找 Computer Science 行，再看各科的样本数、平均分和标准差。样本按考生填报的意向专业分组，不能用来推断院校录取线。

[专业代码](gre/ETS-2026/major-codes.pdf) · [信度与测量标准误](gre/ETS-2026/reliability.pdf) · [专项考试分数表](gre/ETS-2026/subject-tests.pdf) · [2025 年考生报告](gre/ETS-2025/snapshot.pdf)（统计期为 2020 年 7 月至 2025 年 6 月）· [2026–27 考试便利申请说明及表格](gre/ETS-2026/accommodations.pdf)

先看 [短版题型样例](gre/ETS-2023/shorter-sample.pdf)，再分科练习。以下是 [ETS 公开的 2023 版纸笔和大字版材料](https://www.ets.org/gre/test-takers/general-test/prepare/test-prep-accessible-formats.html)。题量和计时按卷内说明，机考练习可用 [POWERPREP](https://www.ets.org/gre/test-takers/general-test/prepare/powerprep.html)。

| 大字版 | 写作 | 语文 | 数学 | 核对答案 |
| --- | --- | --- | --- | --- |
| Test 1 | [试题](gre/ETS-2023/test-1-writing.pdf) | [试题](gre/ETS-2023/test-1-verbal.pdf) | [试题](gre/ETS-2023/test-1-quant.pdf) · [题图](gre/ETS-2023/test-1-figures.pdf) | [答案](gre/ETS-2023/test-1-answers.pdf) · [范文](gre/ETS-2023/test-1-writing-responses.pdf) · [计分](gre/ETS-2023/test-1-evaluating-performance.pdf) |
| Test 3 | [试题](gre/ETS-2023/test-3-writing.pdf) | [试题](gre/ETS-2023/test-3-verbal.pdf) | [试题](gre/ETS-2023/test-3-quant.pdf) · [题图](gre/ETS-2023/test-3-figures.pdf) | [答案](gre/ETS-2023/test-3-answers.pdf) · [范文](gre/ETS-2023/test-3-writing-responses.pdf) · [计分](gre/ETS-2023/test-3-evaluating-performance.pdf) |

[纸笔练习册第三版](gre/ETS-2023/paper-practice.pdf) 从 [第 9 页](gre/ETS-2023/paper-practice.pdf#page=9) 开始练习，[第 56 页](gre/ETS-2023/paper-practice.pdf#page=56) 有写作范文，[第 61 页](gre/ETS-2023/paper-practice.pdf#page=61) 有答案。与大字版 Test 3 有重题，两版不重复计套。

### GRE 2025 年机经

[agcccompiler/GRE](https://github.com/agcccompiler/GRE) 收录的 25 份 PDF 共 1,433 页，部分署名逐鹿留学。各卷末页为参考答案。日期和套号沿用上传者标记，题目可能重复。1 月 24 日原件有 Poppler 图形状态警告，抽查可读。

| 月份 | 试卷 PDF |
| --- | --- |
| 1 月 · 14 份 | [01 日](gre/recalls-2025/2025-01-01.pdf) · [02 日](gre/recalls-2025/2025-01-02.pdf) · [03 日](gre/recalls-2025/2025-01-03.pdf) · [05 日](gre/recalls-2025/2025-01-05.pdf) · [06 日](gre/recalls-2025/2025-01-06.pdf) · [07 日](gre/recalls-2025/2025-01-07.pdf) · [09 日](gre/recalls-2025/2025-01-09.pdf) · [11 日](gre/recalls-2025/2025-01-11.pdf) · [14 日](gre/recalls-2025/2025-01-14.pdf) · [15 日](gre/recalls-2025/2025-01-15.pdf) · [16 日](gre/recalls-2025/2025-01-16.pdf) · [22 日](gre/recalls-2025/2025-01-22.pdf) · [23 日](gre/recalls-2025/2025-01-23.pdf) · [24 日](gre/recalls-2025/2025-01-24.pdf) |
| 2 月 · 5 份 | [第 03 套](gre/recalls-2025/2025-02-set-03.pdf) · [第 04 套](gre/recalls-2025/2025-02-set-04.pdf) · [第 05 套](gre/recalls-2025/2025-02-set-05.pdf) · [第 06 套](gre/recalls-2025/2025-02-set-06.pdf) · [第 07 套](gre/recalls-2025/2025-02-set-07.pdf) |
| 3 月 · 5 份 | [第 01 套](gre/recalls-2025/2025-03-set-01.pdf) · [第 02 套](gre/recalls-2025/2025-03-set-02.pdf) · [第 03 套](gre/recalls-2025/2025-03-set-03.pdf) · [第 04 套](gre/recalls-2025/2025-03-set-04.pdf) · [第 05 套](gre/recalls-2025/2025-03-set-05.pdf) |
| 4 月 · 1 份 | [第 01 套](gre/recalls-2025/2025-04-set-01.pdf) |

### GRE 历年回忆题

**2025 至 2026 年新增题目索引**　[按题型查 158 条来源](gre/kmf/year-end-index.md)含语文 37 题、数学 121 题。[语境填空 36 题](gre/kmf/year-end.md#语境填空)、[短阅读 1 题](gre/kmf/year-end.md#短阅读)和[数学 30 题](gre/kmf/year-end.md#代数)按考点另编，附解法。[来源表](gre/kmf/year-end-sources.csv)分列月份、机构参考答案、社区题库匹配和 38 张题图。

**机经改写 65 题**　[句子等价 24 题](gre/kmf/december.md#句子等价) · [双空 8 题与三空 5 题](gre/kmf/december.md#多空填空) · [数量比较 28 题](gre/kmf/december.md#数量比较)。逐题附中文解法。[来源表](gre/kmf/december-sources.csv)分列原页参考答案与自测答案，保留 2025 年 1 月至 2026 年 12 月的考满分标注。原页摘录存于本机 `gre/kmf/local/december.md`。

**机经分科练习 33 题**　[填空与逻辑 5 题](gre/kmf/review.md#填空与逻辑) · [整数与代数 8 题](gre/kmf/review.md#整数与代数) · [统计与图表 8 题](gre/kmf/review.md#统计与图表) · [计数与概率 4 题](gre/kmf/review.md#计数与概率) · [几何 8 题](gre/kmf/review.md#几何)。按考满分 2025 年 1 月至 2026 年 12 月的标注选题，改写练习附中文解法。[逐题来源](gre/kmf/review-sources.csv)保留题号、月份、标签和原站参考答案。网页摘录与 11 张题图仅存本机 `gre/kmf/local/review/`。

**语文与数学混合练习**　[语文 4 题](gre/kmf/mixed.md#语文)含三空填空、句子等价和两道短阅读。[数学 22 题](gre/kmf/mixed.md#整数与代数)可按[集合与概率](gre/kmf/mixed.md#集合与概率)、[数据分析](gre/kmf/mixed.md#数据分析)和[几何](gre/kmf/mixed.md#几何)选练。每题有中文解法。[考满分的题号、月份和原站答案](gre/kmf/mixed-sources.csv)覆盖 2025 年 1 月至 2026 年 12 月。改写题请按练习页答案核对，原页摘录和 4 张题图仅存本机 `gre/kmf/local/mixed/`。

**数学机经加练**　[24 题与中文解法](gre/kmf/quant-extra.md)取材于考满分 2025 年 1 月至 2026 年 12 月的标注，分为[整数与代数](gre/kmf/quant-extra.md#整数与代数)、[比较与统计](gre/kmf/quant-extra.md#比较与统计)、[计数与概率](gre/kmf/quant-extra.md#计数与概率)和[几何](gre/kmf/quant-extra.md#平面与立体几何)。练习按考点改写，数值与问法有变化。[来源表](gre/kmf/quant-extra-sources.csv)中的答案对应原页。原题摘录与 3 张题图仅存本机 `gre/kmf/local/quant-extra/`。

**2025 至 2026 年单空填空**　[53 道五选一](gre/kmf/single.md)按最近标注月份排列，附中文线索和可展开的答案。[逐题来源](gre/kmf/single-sources.csv)列出机经月份、参考词和原页。练习重新编写了题干与干扰项，选项字母与原站不同。其中 36 道来源题可在已有社区题库中找到相近题干，另 17 道在这两库未匹配，原页摘录存放在本机 `gre/kmf/local/single.md`。

**2025 至 2026 年阅读与逻辑**　[36 组 65 题](gre/kmf/rc.md)按最近一次机经月份排序，附中文思考题、原题链接和可展开的参考答案。[逐题来源表](gre/kmf/rc-sources.csv)保留所有区间内月份。题号 101239 的答案有疑点，已单独说明。题干与选项摘录仅保存在本机 `gre/kmf/local/rc.md`。

**双空与三空**　[14 道双空](gre/kmf/blanks.md#双空) · [27 道三空](gre/kmf/blanks.md#三空) · [月份、参考词组和来源](gre/kmf/blanks-sources.csv)。按考满分 2025 至 2026 年机经标注整理，英文题干重新编写，展开答案可看中文解题提示。

**2025 至 2026 年句子等价**　[38 道六选二练习](gre/kmf/equivalence.md)分四组，可展开查看配对和中文解析。英文题干按考满分回忆题的考点改写。[来源表](gre/kmf/equivalence-sources.csv)列出每题的机经月份、参考词对和原题链接。

**2025 至 2026 年数学**　[31 题与解法](gre/kmf/practice.md)包括 29 道比较题和 2 道改为填数的练习。可按[代数](gre/kmf/practice.md#代数与不等式)、[数列](gre/kmf/practice.md#整数与数列)、[统计与概率](gre/kmf/practice.md#统计与概率)、[几何与应用](gre/kmf/practice.md#几何与应用)选题。[来源表](gre/kmf/practice-sources.csv)列出考满分的机经和新题标注，同题可有多个月份。

**按套查语文**　[TestDaily 回顾与自测](gre/verbal/README.md) 收录 2022 年的 26 篇解析及 2023 至 2025 年发布的 65 篇改革后分套回顾。可练习 56 道去重后的首题词义提示，或按[套号和题号查 450 条选项配对](gre/verbal/pairs.csv)。[来源表](gre/verbal/sources.csv) 区分场次与文章发布日期。

**数学解题**　[8 道带 2026 年标注的题](gre/kmf/math-review.md) 涵盖统计、代数、几何与图表，每题附解法和来源。另列 [2021 年 12 月汇编中的 13 题](gre/kmf/math-review.md#2021-年-12-月边界资料)，具体日期待确认。

**考满分分科题库**　以下 85 道题按题干和选项去重。每道题保留原网页、来源月份及可展开的参考答案。月份是机构记录，同一道题可能跨年出现。

[填空与等价 40 题](gre/kmf/completion.md) · [阅读与逻辑 27 题](gre/kmf/reading.md) · [数学 18 题](gre/kmf/quant.md) · [来源与月份 CSV](gre/kmf/sources.csv)

<details>
<summary>2022 年 · 42 道有该年标注的题</summary>

**填空**　[01](gre/kmf/completion.md#completion-01) · [02](gre/kmf/completion.md#completion-02) · [04](gre/kmf/completion.md#completion-04) · [07](gre/kmf/completion.md#completion-07) · [09](gre/kmf/completion.md#completion-09) · [10](gre/kmf/completion.md#completion-10) · [11](gre/kmf/completion.md#completion-11) · [14](gre/kmf/completion.md#completion-14) · [17](gre/kmf/completion.md#completion-17) · [19](gre/kmf/completion.md#completion-19) · [23](gre/kmf/completion.md#completion-23) · [25](gre/kmf/completion.md#completion-25) · [26](gre/kmf/completion.md#completion-26) · [27](gre/kmf/completion.md#completion-27) · [28](gre/kmf/completion.md#completion-28) · [29](gre/kmf/completion.md#completion-29) · [30](gre/kmf/completion.md#completion-30) · [32](gre/kmf/completion.md#completion-32) · [33](gre/kmf/completion.md#completion-33) · [34](gre/kmf/completion.md#completion-34)

**阅读**　[01](gre/kmf/reading.md#reading-01) · [04](gre/kmf/reading.md#reading-04) · [06](gre/kmf/reading.md#reading-06) · [07](gre/kmf/reading.md#reading-07) · [09](gre/kmf/reading.md#reading-09) · [10](gre/kmf/reading.md#reading-10) · [11](gre/kmf/reading.md#reading-11) · [14](gre/kmf/reading.md#reading-14) · [16](gre/kmf/reading.md#reading-16) · [17](gre/kmf/reading.md#reading-17) · [19](gre/kmf/reading.md#reading-19) · [22](gre/kmf/reading.md#reading-22) · [24](gre/kmf/reading.md#reading-24) · [27](gre/kmf/reading.md#reading-27)

**数学**　[01](gre/kmf/quant.md#quant-01) · [04](gre/kmf/quant.md#quant-04) · [05](gre/kmf/quant.md#quant-05) · [09](gre/kmf/quant.md#quant-09) · [10](gre/kmf/quant.md#quant-10) · [12](gre/kmf/quant.md#quant-12) · [14](gre/kmf/quant.md#quant-14) · [17](gre/kmf/quant.md#quant-17)

</details>

<details>
<summary>2023 年 · 39 道有该年标注的题</summary>

**填空**　[03](gre/kmf/completion.md#completion-03) · [04](gre/kmf/completion.md#completion-04) · [06](gre/kmf/completion.md#completion-06) · [07](gre/kmf/completion.md#completion-07) · [09](gre/kmf/completion.md#completion-09) · [10](gre/kmf/completion.md#completion-10) · [14](gre/kmf/completion.md#completion-14) · [17](gre/kmf/completion.md#completion-17) · [20](gre/kmf/completion.md#completion-20) · [22](gre/kmf/completion.md#completion-22) · [23](gre/kmf/completion.md#completion-23) · [28](gre/kmf/completion.md#completion-28) · [29](gre/kmf/completion.md#completion-29) · [34](gre/kmf/completion.md#completion-34) · [36](gre/kmf/completion.md#completion-36) · [38](gre/kmf/completion.md#completion-38)

**阅读**　[01](gre/kmf/reading.md#reading-01) · [04](gre/kmf/reading.md#reading-04) · [07](gre/kmf/reading.md#reading-07) · [10](gre/kmf/reading.md#reading-10) · [11](gre/kmf/reading.md#reading-11) · [12](gre/kmf/reading.md#reading-12) · [14](gre/kmf/reading.md#reading-14) · [16](gre/kmf/reading.md#reading-16) · [19](gre/kmf/reading.md#reading-19) · [22](gre/kmf/reading.md#reading-22) · [24](gre/kmf/reading.md#reading-24) · [26](gre/kmf/reading.md#reading-26) · [27](gre/kmf/reading.md#reading-27)

**数学**　[01](gre/kmf/quant.md#quant-01) · [03](gre/kmf/quant.md#quant-03) · [04](gre/kmf/quant.md#quant-04) · [07](gre/kmf/quant.md#quant-07) · [08](gre/kmf/quant.md#quant-08) · [12](gre/kmf/quant.md#quant-12) · [13](gre/kmf/quant.md#quant-13) · [14](gre/kmf/quant.md#quant-14) · [15](gre/kmf/quant.md#quant-15) · [17](gre/kmf/quant.md#quant-17)

</details>

<details>
<summary>2024 年 · 54 道有该年标注的题</summary>

**填空**　[03](gre/kmf/completion.md#completion-03) · [04](gre/kmf/completion.md#completion-04) · [05](gre/kmf/completion.md#completion-05) · [07](gre/kmf/completion.md#completion-07) · [08](gre/kmf/completion.md#completion-08) · [09](gre/kmf/completion.md#completion-09) · [10](gre/kmf/completion.md#completion-10) · [11](gre/kmf/completion.md#completion-11) · [12](gre/kmf/completion.md#completion-12) · [14](gre/kmf/completion.md#completion-14) · [16](gre/kmf/completion.md#completion-16) · [17](gre/kmf/completion.md#completion-17) · [18](gre/kmf/completion.md#completion-18) · [19](gre/kmf/completion.md#completion-19) · [20](gre/kmf/completion.md#completion-20) · [21](gre/kmf/completion.md#completion-21) · [22](gre/kmf/completion.md#completion-22) · [23](gre/kmf/completion.md#completion-23) · [24](gre/kmf/completion.md#completion-24) · [26](gre/kmf/completion.md#completion-26) · [29](gre/kmf/completion.md#completion-29) · [30](gre/kmf/completion.md#completion-30) · [32](gre/kmf/completion.md#completion-32) · [33](gre/kmf/completion.md#completion-33) · [34](gre/kmf/completion.md#completion-34) · [36](gre/kmf/completion.md#completion-36) · [37](gre/kmf/completion.md#completion-37) · [40](gre/kmf/completion.md#completion-40)

**阅读**　[01](gre/kmf/reading.md#reading-01) · [02](gre/kmf/reading.md#reading-02) · [07](gre/kmf/reading.md#reading-07) · [09](gre/kmf/reading.md#reading-09) · [10](gre/kmf/reading.md#reading-10) · [11](gre/kmf/reading.md#reading-11) · [12](gre/kmf/reading.md#reading-12) · [14](gre/kmf/reading.md#reading-14) · [15](gre/kmf/reading.md#reading-15) · [16](gre/kmf/reading.md#reading-16) · [17](gre/kmf/reading.md#reading-17) · [18](gre/kmf/reading.md#reading-18) · [20](gre/kmf/reading.md#reading-20) · [22](gre/kmf/reading.md#reading-22) · [26](gre/kmf/reading.md#reading-26) · [27](gre/kmf/reading.md#reading-27)

**数学**　[01](gre/kmf/quant.md#quant-01) · [03](gre/kmf/quant.md#quant-03) · [05](gre/kmf/quant.md#quant-05) · [08](gre/kmf/quant.md#quant-08) · [09](gre/kmf/quant.md#quant-09) · [10](gre/kmf/quant.md#quant-10) · [12](gre/kmf/quant.md#quant-12) · [13](gre/kmf/quant.md#quant-13) · [14](gre/kmf/quant.md#quant-14) · [15](gre/kmf/quant.md#quant-15)

</details>

<details>
<summary>2025 年 · 64 道有该年标注的题</summary>

**填空**　[03](gre/kmf/completion.md#completion-03) · [04](gre/kmf/completion.md#completion-04) · [05](gre/kmf/completion.md#completion-05) · [06](gre/kmf/completion.md#completion-06) · [07](gre/kmf/completion.md#completion-07) · [08](gre/kmf/completion.md#completion-08) · [09](gre/kmf/completion.md#completion-09) · [10](gre/kmf/completion.md#completion-10) · [11](gre/kmf/completion.md#completion-11) · [13](gre/kmf/completion.md#completion-13) · [14](gre/kmf/completion.md#completion-14) · [15](gre/kmf/completion.md#completion-15) · [16](gre/kmf/completion.md#completion-16) · [17](gre/kmf/completion.md#completion-17) · [18](gre/kmf/completion.md#completion-18) · [19](gre/kmf/completion.md#completion-19) · [20](gre/kmf/completion.md#completion-20) · [21](gre/kmf/completion.md#completion-21) · [22](gre/kmf/completion.md#completion-22) · [23](gre/kmf/completion.md#completion-23) · [24](gre/kmf/completion.md#completion-24) · [25](gre/kmf/completion.md#completion-25) · [26](gre/kmf/completion.md#completion-26) · [29](gre/kmf/completion.md#completion-29) · [30](gre/kmf/completion.md#completion-30) · [31](gre/kmf/completion.md#completion-31) · [32](gre/kmf/completion.md#completion-32) · [34](gre/kmf/completion.md#completion-34) · [35](gre/kmf/completion.md#completion-35) · [36](gre/kmf/completion.md#completion-36) · [37](gre/kmf/completion.md#completion-37) · [38](gre/kmf/completion.md#completion-38) · [39](gre/kmf/completion.md#completion-39) · [40](gre/kmf/completion.md#completion-40)

**阅读**　[01](gre/kmf/reading.md#reading-01) · [02](gre/kmf/reading.md#reading-02) · [03](gre/kmf/reading.md#reading-03) · [04](gre/kmf/reading.md#reading-04) · [09](gre/kmf/reading.md#reading-09) · [10](gre/kmf/reading.md#reading-10) · [11](gre/kmf/reading.md#reading-11) · [14](gre/kmf/reading.md#reading-14) · [15](gre/kmf/reading.md#reading-15) · [16](gre/kmf/reading.md#reading-16) · [17](gre/kmf/reading.md#reading-17) · [19](gre/kmf/reading.md#reading-19) · [20](gre/kmf/reading.md#reading-20) · [22](gre/kmf/reading.md#reading-22) · [23](gre/kmf/reading.md#reading-23) · [26](gre/kmf/reading.md#reading-26) · [27](gre/kmf/reading.md#reading-27)

**数学**　[01](gre/kmf/quant.md#quant-01) · [02](gre/kmf/quant.md#quant-02) · [03](gre/kmf/quant.md#quant-03) · [05](gre/kmf/quant.md#quant-05) · [07](gre/kmf/quant.md#quant-07) · [08](gre/kmf/quant.md#quant-08) · [09](gre/kmf/quant.md#quant-09) · [10](gre/kmf/quant.md#quant-10) · [11](gre/kmf/quant.md#quant-11) · [12](gre/kmf/quant.md#quant-12) · [13](gre/kmf/quant.md#quant-13) · [14](gre/kmf/quant.md#quant-14) · [15](gre/kmf/quant.md#quant-15)

</details>

<details>
<summary>2026 年 · 71 道有该年标注的题</summary>

**填空**　[12](gre/kmf/completion.md#completion-12) · [13](gre/kmf/completion.md#completion-13) · [14](gre/kmf/completion.md#completion-14) · [15](gre/kmf/completion.md#completion-15) · [16](gre/kmf/completion.md#completion-16) · [17](gre/kmf/completion.md#completion-17) · [18](gre/kmf/completion.md#completion-18) · [19](gre/kmf/completion.md#completion-19) · [20](gre/kmf/completion.md#completion-20) · [21](gre/kmf/completion.md#completion-21) · [22](gre/kmf/completion.md#completion-22) · [23](gre/kmf/completion.md#completion-23) · [24](gre/kmf/completion.md#completion-24) · [25](gre/kmf/completion.md#completion-25) · [26](gre/kmf/completion.md#completion-26) · [27](gre/kmf/completion.md#completion-27) · [28](gre/kmf/completion.md#completion-28) · [29](gre/kmf/completion.md#completion-29) · [30](gre/kmf/completion.md#completion-30) · [31](gre/kmf/completion.md#completion-31) · [32](gre/kmf/completion.md#completion-32) · [33](gre/kmf/completion.md#completion-33) · [34](gre/kmf/completion.md#completion-34) · [35](gre/kmf/completion.md#completion-35) · [36](gre/kmf/completion.md#completion-36) · [37](gre/kmf/completion.md#completion-37) · [38](gre/kmf/completion.md#completion-38) · [39](gre/kmf/completion.md#completion-39) · [40](gre/kmf/completion.md#completion-40)

**阅读**　[04](gre/kmf/reading.md#reading-04) · [05](gre/kmf/reading.md#reading-05) · [06](gre/kmf/reading.md#reading-06) · [07](gre/kmf/reading.md#reading-07) · [08](gre/kmf/reading.md#reading-08) · [09](gre/kmf/reading.md#reading-09) · [10](gre/kmf/reading.md#reading-10) · [11](gre/kmf/reading.md#reading-11) · [12](gre/kmf/reading.md#reading-12) · [13](gre/kmf/reading.md#reading-13) · [14](gre/kmf/reading.md#reading-14) · [15](gre/kmf/reading.md#reading-15) · [16](gre/kmf/reading.md#reading-16) · [17](gre/kmf/reading.md#reading-17) · [18](gre/kmf/reading.md#reading-18) · [19](gre/kmf/reading.md#reading-19) · [20](gre/kmf/reading.md#reading-20) · [21](gre/kmf/reading.md#reading-21) · [22](gre/kmf/reading.md#reading-22) · [23](gre/kmf/reading.md#reading-23) · [24](gre/kmf/reading.md#reading-24) · [25](gre/kmf/reading.md#reading-25) · [26](gre/kmf/reading.md#reading-26) · [27](gre/kmf/reading.md#reading-27)

**数学**　[01](gre/kmf/quant.md#quant-01) · [02](gre/kmf/quant.md#quant-02) · [03](gre/kmf/quant.md#quant-03) · [04](gre/kmf/quant.md#quant-04) · [05](gre/kmf/quant.md#quant-05) · [06](gre/kmf/quant.md#quant-06) · [07](gre/kmf/quant.md#quant-07) · [08](gre/kmf/quant.md#quant-08) · [09](gre/kmf/quant.md#quant-09) · [10](gre/kmf/quant.md#quant-10) · [11](gre/kmf/quant.md#quant-11) · [12](gre/kmf/quant.md#quant-12) · [13](gre/kmf/quant.md#quant-13) · [14](gre/kmf/quant.md#quant-14) · [15](gre/kmf/quant.md#quant-15) · [16](gre/kmf/quant.md#quant-16) · [17](gre/kmf/quant.md#quant-17) · [18](gre/kmf/quant.md#quant-18)

</details>

数学题图已嵌入题目，也可单独查看。[01](gre/kmf/figures/quant-01.png) · [06](gre/kmf/figures/quant-06.png) · [07](gre/kmf/figures/quant-07.png) · [11](gre/kmf/figures/quant-11.png) · [12](gre/kmf/figures/quant-12.png) · [13](gre/kmf/figures/quant-13.png) · [17](gre/kmf/figures/quant-17.png) · [18](gre/kmf/figures/quant-18.png)

<details>
<summary>考满分机构例题与解析 · 90 张原图</summary>

点击日期查看原文。时间对应文章所述范围，截图用于查看示例，部分只展示题目或解析的一部分。

| 来源时间 | 填空 | 阅读 | 数学 | 写作 |
| --- | --- | --- | --- | --- |
| [2022-04](https://course.kmf.com/article/634/36/1) | [题图](gre/kmf/samples/2022-04-tc-question.png) · [解析图](gre/kmf/samples/2022-04-tc-notes.png) | [题图](gre/kmf/samples/2022-04-rc-question.png) · [解析图](gre/kmf/samples/2022-04-rc-notes.png) | [题图](gre/kmf/samples/2022-04-qr-question.png) · [解析图](gre/kmf/samples/2022-04-qr-notes.png) | [题图](gre/kmf/samples/2022-04-aw-question.png) · [解析图](gre/kmf/samples/2022-04-aw-notes.png) |
| [2023](https://course.kmf.com/article/792/55/0) | [题图](gre/kmf/samples/2023-tc-question.webp) · [解析图](gre/kmf/samples/2023-tc-notes.webp) | [题图](gre/kmf/samples/2023-rc-question.webp) · [解析图](gre/kmf/samples/2023-rc-notes.webp) | [题图](gre/kmf/samples/2023-qr-question.webp) · [解析图](gre/kmf/samples/2023-qr-notes.webp) | [题图](gre/kmf/samples/2023-aw-question.webp) · [解析图](gre/kmf/samples/2023-aw-notes.webp) |
| [2024-01](https://course.kmf.com/article/793/55/0) | [题图](gre/kmf/samples/2024-01-tc-question.webp) · [解析图](gre/kmf/samples/2024-01-tc-notes.webp) | [题图](gre/kmf/samples/2024-01-rc-question.webp) · [解析图](gre/kmf/samples/2024-01-rc-notes.webp) | [题图](gre/kmf/samples/2024-01-qr-question.webp) · [解析图](gre/kmf/samples/2024-01-qr-notes.webp) | [题图](gre/kmf/samples/2024-01-aw-question.webp) · [解析图](gre/kmf/samples/2024-01-aw-notes.webp) |
| [2024-02](https://course.kmf.com/article/794/55/0) | [题图](gre/kmf/samples/2024-02-tc-question.webp) · [解析图](gre/kmf/samples/2024-02-tc-notes.webp) | [题图](gre/kmf/samples/2024-02-rc-question.webp) · [解析图](gre/kmf/samples/2024-02-rc-notes.webp) | [题图](gre/kmf/samples/2024-02-qr-question.webp) · [解析图](gre/kmf/samples/2024-02-qr-notes.webp) | — |
| [2024-04](https://course.kmf.com/article/796/55/0) | [题图](gre/kmf/samples/2024-04-tc-question.webp) · [解析图](gre/kmf/samples/2024-04-tc-notes.webp) | [题图](gre/kmf/samples/2024-04-rc-question.webp) · [解析图](gre/kmf/samples/2024-04-rc-notes.webp) | [题图](gre/kmf/samples/2024-04-qr-question.webp) · [解析图](gre/kmf/samples/2024-04-qr-notes.webp) | [题图](gre/kmf/samples/2024-04-aw-question.webp) · [解析图](gre/kmf/samples/2024-04-aw-notes.webp) |
| [2024 年 1 至 5 月](https://course.kmf.com/article/791/55/0) | [题图](gre/kmf/samples/2024-01-05-tc-question.webp) · [解析图](gre/kmf/samples/2024-01-05-tc-notes.webp) | [题图](gre/kmf/samples/2024-01-05-rc-question.webp) · [解析图](gre/kmf/samples/2024-01-05-rc-notes.webp) | [题图](gre/kmf/samples/2024-01-05-qr-question.webp) · [解析图](gre/kmf/samples/2024-01-05-qr-notes.webp) | [题图](gre/kmf/samples/2024-01-05-aw-question.webp) · [解析图](gre/kmf/samples/2024-01-05-aw-notes.webp) |
| [2024-06](https://course.kmf.com/article/962/55/0) | [题图](gre/kmf/samples/2024-06-tc-question.webp) · [解析图](gre/kmf/samples/2024-06-tc-notes.webp) | [题图](gre/kmf/samples/2024-06-rc-question.webp) · [解析图](gre/kmf/samples/2024-06-rc-notes.webp) | [题图](gre/kmf/samples/2024-06-qr-question.webp) · [解析图](gre/kmf/samples/2024-06-qr-notes.webp) | — |
| [2024-08](https://course.kmf.com/article/982/55/0) | [题图](gre/kmf/samples/2024-08-tc-question.webp) · [解析图](gre/kmf/samples/2024-08-tc-notes.webp) | [题图](gre/kmf/samples/2024-08-rc-question.webp) · [解析图](gre/kmf/samples/2024-08-rc-notes.webp) | [题图](gre/kmf/samples/2024-08-qr-question.webp) · [解析图](gre/kmf/samples/2024-08-qr-notes.webp) | [题图](gre/kmf/samples/2024-08-aw-question.webp) |
| [2024-09](https://course.kmf.com/article/1001/55/0) | [题图](gre/kmf/samples/2024-09-tc-question.webp) · [解析图](gre/kmf/samples/2024-09-tc-notes.webp) | [题图](gre/kmf/samples/2024-09-rc-question.webp) · [解析图](gre/kmf/samples/2024-09-rc-notes.webp) | [题图](gre/kmf/samples/2024-09-qr-question.webp) · [解析图](gre/kmf/samples/2024-09-qr-notes.webp) | [题图](gre/kmf/samples/2024-09-aw-question.webp) · [解析图](gre/kmf/samples/2024-09-aw-notes.webp) |
| [2025-01](https://course.kmf.com/article/1029/55/0) | [题图](gre/kmf/samples/2025-01-tc-question.webp) · [解析图](gre/kmf/samples/2025-01-tc-notes.webp) | [题图](gre/kmf/samples/2025-01-rc-question.webp) · [解析图](gre/kmf/samples/2025-01-rc-notes.webp) | [题图](gre/kmf/samples/2025-01-qr-question.webp) · [解析图](gre/kmf/samples/2025-01-qr-notes.webp) | [题图](gre/kmf/samples/2025-01-aw-question.webp) · [解析图](gre/kmf/samples/2025-01-aw-notes.webp) |
| [2025-03](https://gre.kmf.com/article/detail/1039/28/0) | [题图](gre/kmf/samples/2025-03-tc-question.webp) · [解析图](gre/kmf/samples/2025-03-tc-notes.webp) | [题图](gre/kmf/samples/2025-03-rc-question.webp) · [解析图](gre/kmf/samples/2025-03-rc-notes.webp) | [题图](gre/kmf/samples/2025-03-qr-question.webp) · [解析图](gre/kmf/samples/2025-03-qr-notes.webp) | [题图](gre/kmf/samples/2025-03-aw-question.webp) · [解析图](gre/kmf/samples/2025-03-aw-notes.webp) |
| [2025-08](https://course.kmf.com/article/1060/36/1) | [题图](gre/kmf/samples/2025-08-tc-question.webp) · [解析图](gre/kmf/samples/2025-08-tc-notes.webp) | [题图](gre/kmf/samples/2025-08-rc-question.webp) · [解析图](gre/kmf/samples/2025-08-rc-notes.webp) | [题图](gre/kmf/samples/2025-08-qr-question.webp) | [题图](gre/kmf/samples/2025-08-aw-question.webp) · [解析图](gre/kmf/samples/2025-08-aw-notes.webp) |

</details>

### GRE 专项练习

**2026 年词汇**　[Test Ninjas 10 册主题词表与 WordMnemonic 两本图解词汇](gre/print-2026/README.md#词汇与易混词)共 283 页，可按主题查词、辨别易混词或做 20 题小测。

**数学入门与分科卷**　[Quant Gratis 12 题](gre/gratis/README.md)附英语和西班牙语解析。[Collegedunia 第二套和三份补充卷](gre/print-2026/README.md#collegedunia-第二套与补充卷)共 76 页。数学第二套的第 20、21 题重复且答案有误，第 25 题前后答案不一致，索引附复算。

**词义与语境**　Study Suite 2026 年 12 月版的 [138 道自测](gre/study-suite/practice.md)包括熟词新义 40 题、易混词 60 题、逻辑信号 24 题、阅读语气 8 题和写作论点 6 题。[词根与词群](gre/study-suite/reference.md)可与[分组词表](gre/study-suite/words.csv)搭配复习。639 个词按拼写与 GRE Recall 对照，519 个重合。筛选末列空白可先学其余 120 个词。[原始词表](gre/study-suite/gre_words.json) · [MIT 许可](gre/study-suite/LICENSE)

**Collegedunia 2025 分科卷**　[数学 25 题、语文 12 题及语文解析](gre/print-2026/README.md#collegedunia-2025-分科练习)。两份语文 PDF 是同组题。卷首采用旧版计时，部分内容与已有 ETS 练习重合。

**GRE Pilot 双语自测**　[语文 12 题](gre/pilot/README.md#语文) · [数学 16 题](gre/pilot/README.md#数学) · [Issue 4 题与构思](gre/pilot/README.md#issue) · [24 张词汇卡](gre/pilot/README.md#词汇卡)。2026 年 11 月版，适合按题型入门，客观题可展开看中英文解析。[原始数据与来源](gre/pilot/README.md)

**Study Suite 计时模考**　下载 [GRE Mock Test](gre/study-suite/mock.html) 后用浏览器打开。先在 Essay 写 30 分钟，再到 Sections 做语文和数学各两节。每科首节 12 题，答对至少 8 题时第二节抽取较难的 15 题。到 Mistakes 复习错题。数学由程序生成，语文和写作复用下方已有的 Study Suite 题库，抽题可能重复。计时页改编自 [Apurba94 2026 年 12 月版](https://github.com/Apurba94/gre-mock-test/tree/e4a4bc7fcd15847d2934f37caa11546f5f17e5d7)，成绩保存在本机浏览器，原始答对数仅供自测。[MIT 许可](gre/study-suite/LICENSE)

**GRE Quant Trainer**　[按 48 个考点选题](gre/trainer/README.md) · [下载离线练习页](gre/trainer/practice.html)。2026 年 10 月版覆盖算术、代数、几何和数据分析，405 个模板可生成不同数值或条件的模拟题。打开 HTML 后选 **Strategies** 看例题与策略，选 **Section test** 做 12 题和 15 题两节计时练习。进度保存在浏览器。[上游许可](gre/trainer/LICENSE)

**Guha 2026 年 12 月模拟题**　[语文 100 题](gre/guha/verbal.md) · [数学 100 题](gre/guha/quant.md) · [Issue 5 题与提纲](gre/guha/issue.md)。另有[物理专项 469 题](gre/guha/README.md#physics-subject-test)，按九个主题分册。均可展开核对答案或思路。[题库来源与许可](gre/guha/README.md)

**分级自测**　下载 [GRE Study 自测页](gre/study/quiz.html)，用浏览器打开即可离线练习。填空 104 题、句子等价 105 题、阅读与逻辑 140 题、数学 140 题各分 5 级，另有词汇 342 题分 10 级。选择题型和难度后可跳题，核对答案后可重练本组错题。英文题目附韩文解析，作答记录保存在本机浏览器。

[Jun Hur 的原始题库](https://github.com/hurjun/gre/tree/b7bb239e7e8f85b193785356e95f13413d807301/backend/app/seed/data)含 832 条客观题记录。自测版合并了第 3、4 级各出现一次的同题干填空，保留 831 题。除数量比较外，选项已重新排列。另附 [3 篇 Issue 与 3 篇旧版 Argument 练习及范文](gre/study/writing.md) · [原始 JSON](gre/study/data) · [MIT 许可](gre/study/LICENSE)。题目、难度和答案由社区提供。

**计时模考**　下载 [GRE Practice Centre 离线版](gre/centre/practice.html)，用浏览器打开。选 Start test 做三套固定卷之一，或选 Practise 练习 80 道数学和 67 道语文专项题。每卷先写 Issue，再做语文和数学各两个部分。三卷共用基础难度的第二部分，随机卷从已有题目抽取。成绩保存在本机浏览器，写作需自行评阅。

原题库来自 [Prangon Sarwar 的 2026 年 12 月版](https://github.com/prans-code/gre-practice-centre/tree/60952229ca5418102872c60867578437a4a0c1c1)，保留 [MIT 许可](gre/centre/LICENSE)。离线版去除了账户、云同步与外部字体。估分仅供练习。

**ETS 数学复习**　[数学复习与样题页码](gre/print-2026/README.md#ets-数学复习与样题) · [本机 PDF 校验表](gre/print-2026/files.csv)

**纸面练习**　[Quant Daily 数学 30 题](gre/print-2026/quant-daily.pdf)按六个专题分组，[第 15 页起有解法](gre/print-2026/quant-daily.pdf#page=15)。[可打印资料](gre/print-2026/README.md)另列 MiM-Essay、TestPrepCake 和 Test Ninjas 的四套综合卷、各科练习、PrepDrills 数学公式及 ETS 数学复习册、语文和数学样题、解题策略、计算器与成绩使用指南等。另有 [Examundo 中英数学 38 题](gre/print-2026/README.md#examundo-中英数学)，含中文解法与术语表。连同 Collegedunia 分科卷，共 42 份 PDF 仅存本机，见[原站直链及校验清单](gre/print-2026/files.csv)。

**离线练习**　[填空 45 题](gre/study-suite/tc.md) · [句子等价 45 题](gre/study-suite/se.md) · [阅读 12 篇 27 题](gre/study-suite/gre_reading.md) · [逻辑 24 题](gre/study-suite/arguments.md) · [数学公式 52 张](gre/study-suite/formulas.md) · [Issue 40 题及同题三篇范文](gre/study-suite/issue.md)。取自 [Apurba94 的 2026 年 12 月版](https://github.com/Apurba94/gre-toefl-study-suite/tree/a7f72aea037982fba5d1e94cfa53fa771696e0e1/web/content)，保留 [MIT 许可](gre/study-suite/LICENSE)和原始数据。语文题已重新排列选项，可逐题展开查看参考答案及英文解析。

**词汇**　[按字母排序的 3,291 个词条](gre/recall-vocab/vocabulary.csv)含音标、双语释义和例句，下载后可在表格中隐藏释义列自测。[原始 JSON](gre/recall-vocab/words.json)来自 [GRE Recall](https://github.com/JiaL12/gre-recall) 2026 年版本，保留[上游许可](gre/recall-vocab/LICENSE)。词条编号对应原始数据，释义与例句未经逐条审订。

[Issue 写作 159 条](gre/issue/README.md) · [原始 JSONL](gre/issue/issue-pool.jsonl) · [2023 年写作 PDF](gre/issue/issue-2023.pdf) · [ETS 官方题池](https://www.ets.org/gre/test-takers/general-test/prepare/content/analytical-writing/issue.html)

写作题来自 [Zack-evo](https://github.com/Zack-evo/gre-issue-practice) 与 [wdsheng999](https://github.com/wdsheng999/gre_preparation)，两个版本可能重叠。

[往月题库](gre/community/past.html) 有 4,030 条记录，包括填空 1,699、数学 1,317、阅读 1,014，按来源题号去重后为 3,236 个题号。[高频题库](gre/community/frequent.html) 有 1,187 条记录，其中 289 条无单题出处。两库来自 [wenzikang1](https://github.com/wenzikang1/gre-exercise-web)。下载 HTML 后用浏览器打开，进度保存在当前浏览器。

[按年月查题 CSV](gre/community/by-date.csv) 收录两库中 1,879 条有年份的题号，2024 年 931 条，2025 年 948 条。复制题组名到对应练习页搜索，再查组内题号。题组月份和实考日期可能不同。

**补充阅读**　[xiaozhima1122/GREreading](https://github.com/xiaozhima1122/GREreading) 的高宇琪阅读分册。PDF 修改于 2023 年 3 月，原题年份待确认。按 Passage 编号选读，未计入近五年实考场次。

[001–010](gre/reading-collection/part-01.pdf) · [011–020](gre/reading-collection/part-02.pdf) · [021–030](gre/reading-collection/part-03.pdf) · [031–040](gre/reading-collection/part-04.pdf) · [041–050](gre/reading-collection/part-05.pdf) · [051–060](gre/reading-collection/part-06.pdf) · [061–070](gre/reading-collection/part-07.pdf) · [071–080](gre/reading-collection/part-08.pdf) · [081–090](gre/reading-collection/part-09.pdf) · [091–100](gre/reading-collection/part-10.pdf) · [101–110](gre/reading-collection/part-11.pdf)

[机构网页 19 条](gre/online.md) · [资料和校验值](gre/downloads.csv) · [GitHub 文件来源](gre/sources.csv)

## TOEFL iBT

[官方练习](#toefl-官方练习) · [社区模拟题](#toefl-社区模拟题) · [历年季报](#toefl-历年季报) · [按日期查回忆题](toefl/by-date/README.md) · [离线回顾](#toefl-历年回忆题) · [专项练习](#toefl-专项练习) · [按题号选音视频](#toefl-音视频)

### TOEFL 官方练习

**ETS 托福技术手册**　[按题型找 12 类示例和评分表](toefl/print-2026/README.md#ets-技术手册)。2025 年 10 月版第 13 至 27 页展示读、听、写、说任务。2026 年版第 22 至 23 页列出各科题量，第 43 页是考试蓝图。两版原件仅存本机，下载链接见[校验表](toefl/print-2026/files.csv)。

[ETS 2026 考试蓝图与规格](toefl/print-2026/README.md#ets-考试蓝图与规格)按页列出四科题型、计时和能力要求。原件仅存本机，索引含 ETS 下载地址。

[ETS 新版考试概览](toefl/ETS-2026/overview.pdf)（2026 年版，28 页）含[阅读](toefl/ETS-2026/overview.pdf#page=5)、[听力](toefl/ETS-2026/overview.pdf#page=8)、[写作](toefl/ETS-2026/overview.pdf#page=13)和[口语](toefl/ETS-2026/overview.pdf#page=17)样题，第 21 页起介绍计分及评分标准。报名、证件和成绩寄送见 [2026–27 考生手册](toefl/ETS-2026/bulletin.pdf)（17 页）。

**新版评分与题型**　[教师问答](toefl/ETS-2026/teacher-faq.pdf)介绍考试流程和题型变化。[评分指南](toefl/ETS-2026/scoring-guide.pdf)第 4 页说明各题型怎样计分，第 6 页介绍成绩单。要查新旧分数和 CEFR 等级，可看 [2026 年 4 月研究报告的表 6 和表 7](toefl/ETS-2026/scale.pdf#page=14)，与 IELTS 的比较见[附表 B1](toefl/ETS-2026/scale.pdf#page=24)。

[ETS 官方备考页](https://www.ets.org/toefl/teachers-advisors-agents/ibt/teaching/preparing-students.html) 提供 2 套学生卷和 5 套教师卷。适用于 2026 年 1 月 21 日起的考试，内容已为纸面练习改编。2026 年 12 月 29 日核对了该页的 17 份 PDF，含这 7 份练习卷，SHA256 均与本库文件一致。

| 试卷 PDF | 配套音视频 | 阅读答案页 | 听力答案页 | 写作答案页 |
| --- | --- | --- | --- | --- |
| [学生卷 1](toefl/ETS-2026/full-length-1.pdf) | [43 段](#student1) | [13](toefl/ETS-2026/full-length-1.pdf#page=13) · [14](toefl/ETS-2026/full-length-1.pdf#page=14) | [25](toefl/ETS-2026/full-length-1.pdf#page=25) · [26](toefl/ETS-2026/full-length-1.pdf#page=26) | [32](toefl/ETS-2026/full-length-1.pdf#page=32) |
| [学生卷 2](toefl/ETS-2026/full-length-2.pdf) | [43 段](#student2) | [13](toefl/ETS-2026/full-length-2.pdf#page=13) · [14](toefl/ETS-2026/full-length-2.pdf#page=14) | [26](toefl/ETS-2026/full-length-2.pdf#page=26) · [27](toefl/ETS-2026/full-length-2.pdf#page=27) | [33](toefl/ETS-2026/full-length-2.pdf#page=33) |
| [教师卷 1](toefl/ETS-2026/teachers-resources-1.pdf) | [36 段](#teacher1) | [12](toefl/ETS-2026/teachers-resources-1.pdf#page=12) · [13](toefl/ETS-2026/teachers-resources-1.pdf#page=13) | [24](toefl/ETS-2026/teachers-resources-1.pdf#page=24) · [25](toefl/ETS-2026/teachers-resources-1.pdf#page=25) | [31](toefl/ETS-2026/teachers-resources-1.pdf#page=31) |
| [教师卷 2](toefl/ETS-2026/teachers-resources-2.pdf) | [36 段](#teacher2) | [13](toefl/ETS-2026/teachers-resources-2.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-2.pdf#page=14) | [26](toefl/ETS-2026/teachers-resources-2.pdf#page=26) · [27](toefl/ETS-2026/teachers-resources-2.pdf#page=27) | [33](toefl/ETS-2026/teachers-resources-2.pdf#page=33) |
| [教师卷 3](toefl/ETS-2026/teachers-resources-3.pdf) | [43 段](#teacher3) | [13](toefl/ETS-2026/teachers-resources-3.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-3.pdf#page=14) | [29](toefl/ETS-2026/teachers-resources-3.pdf#page=29) · [30](toefl/ETS-2026/teachers-resources-3.pdf#page=30) | [36](toefl/ETS-2026/teachers-resources-3.pdf#page=36) |
| [教师卷 4](toefl/ETS-2026/teachers-resources-4.pdf) | [43 段](#teacher4) | [13](toefl/ETS-2026/teachers-resources-4.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-4.pdf#page=14) | [29](toefl/ETS-2026/teachers-resources-4.pdf#page=29) · [30](toefl/ETS-2026/teachers-resources-4.pdf#page=30) | [36](toefl/ETS-2026/teachers-resources-4.pdf#page=36) |
| [教师卷 5](toefl/ETS-2026/teachers-resources-5.pdf) | [43 段](#teacher5) | [13](toefl/ETS-2026/teachers-resources-5.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-5.pdf#page=14) | [28](toefl/ETS-2026/teachers-resources-5.pdf#page=28) · [29](toefl/ETS-2026/teachers-resources-5.pdf#page=29) | [35](toefl/ETS-2026/teachers-resources-5.pdf#page=35) |

点击段数跳转到对应音视频。页码按 PDF 阅读器计，部分预览器会忽略页码。写作答案只覆盖客观题。主观题请看 [写作评分标准](toefl/ETS-2026/writing-rubrics.pdf) 和 [口语评分标准](toefl/ETS-2026/speaking-rubrics.pdf)。

原卷来自 [thomasguo42](https://github.com/thomasguo42/TOEFL)，媒体来自 [aayushapache-oss](https://github.com/aayushapache-oss/toefl)，评分标准来自 [TST Prep](https://github.com/TSTPrep/toefl-2026)。

### TOEFL 社区模拟题

**Fazeel 2026 年 9 月练习**　[四科练习与 8 道组句加练](toefl/fazeel/README.md)。阅读、听力各有三个模块，完成第一阶段后可选基础或进阶。听说用文字稿，题目下方可展开答案或范例。

**Concord Homework**　[30 套模拟卷与逐套录音](toefl/print-2026/README.md#concord-四科模拟卷)按学术阅读和面试话题选卷。每套提供听力第一模块、第二模块两种难度、口语题与回答示范。[150 段 MP3 清单](toefl/print-2026/concord-audio.csv)附时长和下载地址。

**Study Suite 四科题库**　[计时版与使用说明](toefl/study-suite/README.md) · [下载单文件练习页](toefl/study-suite/mock.html)。2026 年 12 月版按题型抽练，听力与复述可用本机英语合成语音，点 Transcript 查看文字稿。完整题库另有 [阅读 24 篇 59 题](toefl/study-suite/reading.md)、[听力 46 题](toefl/study-suite/listening.md)、[组句 25 题、邮件和讨论各 8 题](toefl/study-suite/writing.md)及[复述 30 句、面试 32 问与口语表达](toefl/study-suite/speaking.md)。

**TOEFL Prep Studio 四科练习**　阅读和听力做完第一阶段后，可自选基础或进阶。每套另含组句 3 题、邮件和讨论各 1 题、复述 7 句和面试 4 问。题量与正式考试有差异，听力和复述提供文字稿。选择题可展开查看英文解析。

| 练习 | 阅读主题举例 | 面试 | 学术讨论 |
| --- | --- | --- | --- |
| [第 1 套](toefl/studio/set-1.md) | 候鸟导航、古罗马混凝土 | [实习要求](toefl/studio/set-1.md#口语) | [城市绿色融资](toefl/studio/set-1.md#写作) |
| [第 2 套](toefl/studio/set-2.md) | 菌根网络、古代天文仪器 | [跨学科通识课](toefl/studio/set-2.md#口语) | [拥堵收费](toefl/studio/set-2.md#写作) |
| [第 3 套](toefl/studio/set-3.md) | 系外行星光谱、鲸类交流 | [公共交通与自动驾驶](toefl/studio/set-3.md#口语) | [研究数据开放](toefl/studio/set-3.md#写作) |
| [专项加练](toefl/studio/drills.md) | 深海生态、算法定价 | [学习工具与考核，含示例](toefl/studio/drills.md#口语) | [交通政策，附两类写作范文](toefl/studio/drills.md#写作) |

计入两个难度分支和专项加练，共有 169 个补词空格、87 道阅读选择题、98 道听力选择题和 19 道组句题。部分主题重复。整理版重新排列了选项和词块，原版数据来自 [Obihang](https://github.com/Obihang/toefl-prep-studio/tree/af793650f0a0ac3d9baf04005370becdc010fe1c) 的[三套练习](toefl/studio/mockExamSetsBank.ts)与[专项题库](toefl/studio/coachCuratedBank.ts)，保留 [MIT 许可](toefl/studio/LICENSE)。

**GoodMocks 四科练习**　[2026 年 10 月版](https://goodmocks.com/toefl/practice-test-pdf)共 32 页，四份 PDF 均注明可打印和分享。听力、口语可请同伴朗读文字稿。

| 练习 | 题量 | 核对页 |
| --- | --- | --- |
| [阅读](toefl/goodmocks/reading.pdf) | 20 题，含 10 个补词空格 | [第 6 页起](toefl/goodmocks/reading.pdf#page=6) |
| [听力](toefl/goodmocks/listening.pdf) | 16 题 | [原文 7](toefl/goodmocks/listening.pdf#page=7) · [答案 9](toefl/goodmocks/listening.pdf#page=9) |
| [口语](toefl/goodmocks/speaking.pdf) | 复述 7 句、面试 4 问 | [原文 4](toefl/goodmocks/speaking.pdf#page=4) · [示例 5](toefl/goodmocks/speaking.pdf#page=5) |
| [写作](toefl/goodmocks/writing.pdf) | 组句 10 题、邮件与讨论各 1 题 | [答案 7](toefl/goodmocks/writing.pdf#page=7) · [范文 8](toefl/goodmocks/writing.pdf#page=8) |

**PrepDrills 四科模拟卷**　[2026 年版原站 PDF](https://prepdrills.com/pdfs/toefl-ibt-practice-test-1-2026.pdf)共 24 页，阅读、听力、写作、口语分别从第 2、8、15、19 页开始。第 21 页起有客观题答案。转载许可未确认，已下载至本机 `toefl/print-2026/local/`，见[文件校验](toefl/print-2026/files.csv)。

**Reach120 可打印练习**　[2026 年 8 月版下载页](https://www.reach120.com/downloads)允许注明来源后分享。以下 12 份 PDF 共 252 页，保留 reach120.com 原件。部分题目在综合练习和专项中重复。

| 用途 | 本地 PDF 与页数 |
| --- | --- |
| 四科体验 | [综合练习 · 22 页](toefl/reach120/test.pdf) · [阅读](toefl/reach120/test.pdf#page=3) · [听力](toefl/reach120/test.pdf#page=8) · [口语](toefl/reach120/test.pdf#page=12) · [写作](toefl/reach120/test.pdf#page=13) · [答案与解析](toefl/reach120/test.pdf#page=16) |
| 阅读与词汇 | [阅读理解 · 11 页](toefl/reach120/reading.pdf) · [单词补全 · 10 页](toefl/reach120/words.pdf) · [词表与剪裁卡片 · 83 页](toefl/reach120/vocabulary.pdf) |
| 听力与口语 | [听力文字稿与题目 · 13 页](toefl/reach120/listening.pdf) · [跟读 100 句 · 16 页](toefl/reach120/repeat.pdf) · [面试 · 8 页](toefl/reach120/interview.pdf) |
| 写作 | [组句 50 题 · 18 页](toefl/reach120/build.pdf) · [邮件 · 27 页](toefl/reach120/email.pdf) · [学术讨论 · 20 页](toefl/reach120/discussion.pdf) · [写作模板 · 11 页](toefl/reach120/templates.pdf) |
| 写作与阅读合练 | [练习包 · 13 页](toefl/reach120/writing-pack.pdf) · [第 10 页起核对](toefl/reach120/writing-pack.pdf#page=10) |

**Suprasidh 四科模拟题**　按口语面试主题选卷。第 1 套是短卷，另 7 套题量较大。读听第二阶段有基础和进阶两组，可自行选做。听力和口语提供文字稿，无配套音频。各卷附[原始题库](https://github.com/suprxsidh/toefl-ibt-2026-practice/tree/924e2f09cdee62f34f7c29fec122ea7f5578c743/data/tests)对应的 JSON，沿用 [MIT 许可](toefl/suprasidh/LICENSE)。

[1 学习方法（短卷）](toefl/suprasidh/test1.md) · [2 睡眠与作息](toefl/suprasidh/test2.md) · [3 工作经历](toefl/suprasidh/test3.md) · [4 饮食健康](toefl/suprasidh/test4.md) · [5 记忆](toefl/suprasidh/test5.md) · [6 阅读习惯](toefl/suprasidh/test6.md) · [7 职业准备](toefl/suprasidh/test7.md) · [8 居住选择](toefl/suprasidh/test8.md)

**Fluova 四科模拟题**

[第 1 套](toefl/fluova/pilot-01.md) · [第 2 套](toefl/fluova/practice-02.md) · [第 3 套](toefl/fluova/practice-03.md) · [第 4 套](toefl/fluova/practice-04.md) · [第 5 套](toefl/fluova/practice-05.md)

[Fluova contributors](https://github.com/emrecpn/fluova) 按 2026 年题型编写，5 套均含四科，独立于上面的 ETS 练习。阅读和听力按第一模块答对的选择题数选第二模块，展开可查答案和英文解析。离线版提供听力和跟读脚本，无配套录音。每套页首附原始 JSON，改编版沿用 [CC BY-SA 4.0](toefl/fluova/LICENSE.md)。

### TOEFL 历年季报

[菁英国际](https://www.elite-center.com.tw/toefl-tpo) 的 19 份季报共 237 页，包含话题、回忆题和考情统计。各期详略不一，2026 年第二、三季度以考情分析为主。旧版题目适合做单项练习。

| 年份 | 第一季度 | 第二季度 | 第三季度 | 第四季度 |
| --- | --- | --- | --- | --- |
| 2022 | [Q1 · 13 页](toefl/elite/2022-Q1.pdf) | [Q2 · 13 页](toefl/elite/2022-Q2.pdf) | [Q3 · 12 页](toefl/elite/2022-Q3.pdf) | [Q4 · 12 页](toefl/elite/2022-Q4.pdf) |
| 2023 | [Q1 · 15 页](toefl/elite/2023-Q1.pdf) | [Q2 · 15 页](toefl/elite/2023-Q2.pdf) | [Q3 · 13 页](toefl/elite/2023-Q3.pdf) | [Q4 · 15 页](toefl/elite/2023-Q4.pdf) |
| 2024 | [Q1 · 15 页](toefl/elite/2024-Q1.pdf) | [Q2 · 16 页](toefl/elite/2024-Q2.pdf) | [Q3 · 14 页](toefl/elite/2024-Q3.pdf) | [Q4 · 17 页](toefl/elite/2024-Q4.pdf) |
| 2025 | [Q1 · 12 页](toefl/elite/2025-Q1.pdf) | [Q2 · 9 页](toefl/elite/2025-Q2.pdf) | [Q3 · 8 页](toefl/elite/2025-Q3.pdf) | [Q4 · 12 页](toefl/elite/2025-Q4.pdf) |
| 2026 | [Q1 · 19 页](toefl/elite/2026-Q1.pdf) | [Q2 · 3 页](toefl/elite/2026-Q2.pdf) | [Q3 · 4 页](toefl/elite/2026-Q3.pdf) | 未找到 |

### TOEFL 历年回忆题

**2026 年 12 月 30 日上午**　[阅读与听力](toefl/by-date/2026-12-30.md#阅读)含冰芯、鲸类、白蚁丘等话题，另编补词和听力短讲。[邮件与讨论](toefl/by-date/2026-12-30.md#邮件)各 5 题，[复述与面试](toefl/by-date/2026-12-30.md#复述)各 4 组，附相近话题的练习链接。

**月度回顾与单日补充**　菁英 Plus 的 [2026 年 10 份月报](toefl/by-date/monthly.md#2026-年)配邮件和学术讨论练习，[2025 年 10 份月报](toefl/by-date/monthly.md#2025-年)配独立口语话题与写作思路。部分话题可能与季报重合，月报不计入单日场次。另补 [2025 年 10 月 18 日口语与写作和 25 日四科回忆](toefl/by-date/october-2025.md)。

**2026 年 2 至 5 月**　[十场口语与写作、九场阅读与听力](toefl/by-date/spring.md)补充原来只收录邮件的十个日期。含 18 道阅读与听力自测题、10 个邮件任务、10 道学术讨论和 10 组面试共 40 问。可从[通勤](toefl/by-date/spring.md#2026-03-21)、[城市韧性](toefl/by-date/spring.md#2026-04-11)或[并行算法](toefl/by-date/spring.md#2026-05-09)开始。3 月 8 日仅收录口语与写作。话题来自[托你的福和国际教育联盟](toefl/by-date/sources.csv)，练习按话题改写，正文摘录仅存本机 `toefl/by-date/local/spring/`。

**2026 年 9 月 23 日**　[四科话题与自测](toefl/by-date/2026-09-23.md)合并国际教育联盟的两篇回顾。可练 8 道读听自测、6 个邮件任务、6 个学术讨论话题和 6 组面试。另有[2025 年 7 月旧版综合口语与 2026 年 9 至 12 月五场读听补充](toefl/by-date/supplement.md)。[来源与日期](toefl/by-date/sources.csv)

**2026 年 12 月 26 日**　[四科回忆与自测](toefl/by-date/2026-12-26.md)对照托你的福与 TestDaily 的回顾，含阅读与听力各 4 道自测、[8 个邮件任务](toefl/by-date/2026-12-26.md#邮件)、[7 个讨论话题](toefl/by-date/2026-12-26.md#学术讨论)、[8 个复述场景](toefl/by-date/2026-12-26.md#复述)和[7 组面试](toefl/by-date/2026-12-26.md#面试)。考古补词的上下午场次待确认。本机另存话题摘录 `toefl/by-date/local/2026-12-26.txt` 和 `toefl/by-date/local/supplement/`。

**2026 年学术讨论**　[6 月至 7 月的 32 题](toefl/by-date/discussion-2026.md)按「托你的福」9 个日期的[回忆记录](toefl/by-date/discussion-2026-sources.csv)改写，每题附两种立场和可展开的构思提示。同日邮件可交叉练习。本机另存话题摘录 `toefl/by-date/local/discussion-2026.txt`。

**2026 年四科回忆**　[八篇回顾与自测](toefl/by-date/topics.md)覆盖 1、2、5、9、10、11、12 月，每篇附两道面试题与一个邮件任务。新增[5 月 24 日](toefl/by-date/topics.md#d-1639618)和[5 月 30 日](toefl/by-date/topics.md#d-1640442)两篇。后者标题与结尾日期冲突，5 月 30 日与 12 月 5 日的实际场次待确认。

**2026 年面试口语**　[20 组 80 问](toefl/by-date/interview.md)按「托你的福」8 月 30 日至 11 月 14 日的七篇考后回忆改写，同类题合并练习。可按日期选题，逐问展开练习。另附[话题与网页校验表](toefl/by-date/interview-sources.csv)。

[12 月 6 日、12 日和 20 日读听回忆](toefl/by-date/december.md)每场选六个话题，附自测问题和核对要点。[旧版独立口语](toefl/by-date/independent.md)覆盖 2025 年 3 月至 2026 年 1 月的 27 个日期，76 条记录合并为 60 个话题，适合练习陈述立场。

[2026 年 12 月 20 日上午场](toefl/recalls/2026/2026-12-20-td.md)有 5 组口语面试、4 个复述场景、4 个邮件主题和 5 个学术讨论话题。读听内容另见上方「托你的福」整理稿。[2025 学术讨论](toefl/by-date/discussion.md)把 25 个日期的回忆合并为 60 个中文练习提示，可按[来源与题号](toefl/by-date/discussion-sources.csv)回查。

[按 246 个日期查找](toefl/by-date/README.md) · [2026 年邮件写作 37 条](toefl/by-date/email.md) · [2024 年 9 月口语 PDF](toefl/by-date/2024-09-speaking.pdf) · [2023 年独立口语 51 条](toefl/by-date/talk.md) · [2021 年 12 月 22 日四科回顾](toefl/by-date/2021-12-22.md)

日期索引整合下列单日回顾和 [389 篇来源网页](toefl/by-date/sources.csv)，同日多篇合并显示。邮件与独立口语均为根据机构回忆改写的中文练习提示，标出相似题。江博教育的 PDF 有 12 条英文口语记录。日期数、网页数和题目数不能相加。

**97 份离线回顾**　其中 96 份从 [新东方](https://toefl.xdf.cn/202301/12753698.html) 的 231 篇网页和 [TestDaily 在去模考发布的 31 篇回顾](https://qumokao.com/article/toefl-105135) 提取正文，另有 1 份按 [TestDaily 12 月 20 日考后回顾](https://www.testdaily.cn/105157/)改写。每份附原文链接，[来源表](toefl/recalls/sources.csv) 保留网页标题及校验值。部分阅读、听力资料只有话题摘要，文中未包含原网页图片。2025 年 6 月 14 日和 2026 年 8 月 19 日两篇的题名与正文日期有冲突，已标注。

<details>
<summary>2026 年 · 15 份</summary>

| 日期或专题 | 来源 | 收录内容 |
| --- | --- | --- |
| [2026-01-07](toefl/recalls/2026/2026-01-07-td.md) | TestDaily | 考情回顾 |
| [2026-07-29](toefl/recalls/2026/2026-07-29-td.md) | TestDaily | 考情回顾 |
| [2026-08-12](toefl/recalls/2026/2026-08-12-td.md) | TestDaily | 考情回顾 |
| [2026-08-19](toefl/recalls/2026/2026-08-19-td.md) | TestDaily | 日期待确认 |
| [2026-08-22](toefl/recalls/2026/2026-08-22-td.md) | TestDaily | 考情回顾 |
| [2026-10-31](toefl/recalls/2026/2026-10-31-td.md) | TestDaily | 考情回顾 |
| [2026-10 月度回顾](toefl/recalls/2026/2026-10-td.md) | TestDaily | 口语与写作 |
| [2026-11-08](toefl/recalls/2026/2026-11-08-td.md) | TestDaily | 考情回顾 |
| [2026-11-22](toefl/recalls/2026/2026-11-22-td.md) | TestDaily | 考情回顾 |
| [2026-11-28](toefl/recalls/2026/2026-11-28-td.md) | TestDaily | 考情回顾 |
| [2026-11 月度回顾](toefl/recalls/2026/2026-11-td.md) | TestDaily | 口语与写作 |
| [2026-12-06](toefl/recalls/2026/2026-12-06-td.md) | TestDaily | 考情回顾 |
| [2026-12-12](toefl/recalls/2026/2026-12-12-td.md) | TestDaily | 考情回顾 |
| [2026-12-20](toefl/recalls/2026/2026-12-20-td.md) | TestDaily | 口语与写作 |
| [2026 年口语与写作专题](toefl/recalls/2026/2026-topics-td.md) | TestDaily | 口语与写作 |

</details>

<details>
<summary>2025 年 · 10 份</summary>

| 日期或专题 | 来源 | 收录内容 |
| --- | --- | --- |
| [2025-04 月度回顾](toefl/recalls/2025/2025-04-td.md) | TestDaily | 口语与写作 |
| [2025-05-17](toefl/recalls/2025/2025-05-17-td.md) | TestDaily | 考情回顾 |
| [2025-05-25](toefl/recalls/2025/2025-05-25-td.md) | TestDaily | 考情回顾 |
| [2025-06-14](toefl/recalls/2025/2025-06-14-td.md) | TestDaily | 日期待确认 |
| [2025-06-21](toefl/recalls/2025/2025-06-21-td.md) | TestDaily | 考情回顾 |
| [2025-09-13](toefl/recalls/2025/2025-09-13-td.md) | TestDaily | 考情回顾 |
| [2025-09-20](toefl/recalls/2025/2025-09-20-td.md) | TestDaily | 考情回顾 |
| [2025-11-08](toefl/recalls/2025/2025-11-08-td.md) | TestDaily | 考情回顾 |
| [2025-11-22](toefl/recalls/2025/2025-11-22-td.md) | TestDaily | 考情回顾 |
| [2025-12-13](toefl/recalls/2025/2025-12-13-td.md) | TestDaily | 考情回顾 |

</details>

<details>
<summary>2024 年 · 13 份</summary>

| 日期或专题 | 来源 | 收录内容 |
| --- | --- | --- |
| [2024-04-27](toefl/recalls/2024/2024-04-27.md) | 新东方 | 阅读、听力、口语 |
| [2024-05-18](toefl/recalls/2024/2024-05-18-td.md) | TestDaily | 考情回顾 |
| [2024-06-12](toefl/recalls/2024/2024-06-12-td.md) | TestDaily | 考情回顾 |
| [2024-07-10](toefl/recalls/2024/2024-07-10-td.md) | TestDaily | 考情回顾 |
| [2024-07-20](toefl/recalls/2024/2024-07-20.md) | 新东方 | 考情 |
| [2024-08-17](toefl/recalls/2024/2024-08-17.md) | 新东方 | 考情 |
| [2024-08-21](toefl/recalls/2024/2024-08-21-td.md) | TestDaily | 考情回顾 |
| [2024-08-26](toefl/recalls/2024/2024-08-26-td.md) | TestDaily | 考情回顾 |
| [2024-09-04](toefl/recalls/2024/2024-09-04-td.md) | TestDaily | 考情回顾 |
| [2024-09-07 至 09-08](toefl/recalls/2024/2024-09-07_08.md) | 新东方 | 考情 |
| [2024-09-08](toefl/recalls/2024/2024-09-08-td.md) | TestDaily | 考情回顾 |
| [2024-09-21](toefl/recalls/2024/2024-09-21.md) | 新东方 | 考情 |
| [2024-09-22](toefl/recalls/2024/2024-09-22.md) | 新东方 | 考情 |

</details>

<details>
<summary>2023 年 · 35 份</summary>

| 日期或专题 | 来源 | 收录内容 |
| --- | --- | --- |
| [2023-01-07](toefl/recalls/2023/2023-01-07.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-01-14](toefl/recalls/2023/2023-01-14.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-02-07](toefl/recalls/2023/2023-02-07.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-02-11](toefl/recalls/2023/2023-02-11.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-02-15](toefl/recalls/2023/2023-02-15.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-02-25](toefl/recalls/2023/2023-02-25.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-02-26](toefl/recalls/2023/2023-02-26.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-03-04](toefl/recalls/2023/2023-03-04.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-03-08](toefl/recalls/2023/2023-03-08.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-03-18](toefl/recalls/2023/2023-03-18.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-03-19](toefl/recalls/2023/2023-03-19.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-03-22](toefl/recalls/2023/2023-03-22.md) | 新东方 | 阅读、口语 |
| [2023-03-25](toefl/recalls/2023/2023-03-25.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-04-01](toefl/recalls/2023/2023-04-01.md) | 新东方 | 阅读、听力、口语 |
| [2023-04-12](toefl/recalls/2023/2023-04-12.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-04-18](toefl/recalls/2023/2023-04-18.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-04-26](toefl/recalls/2023/2023-04-26.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-04-29](toefl/recalls/2023/2023-04-29.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-05-06](toefl/recalls/2023/2023-05-06.md) | 新东方 | 阅读、口语、写作 |
| [2023-05-10](toefl/recalls/2023/2023-05-10.md) | 新东方 | 阅读、口语、写作 |
| [2023-05-13](toefl/recalls/2023/2023-05-13.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-05-20](toefl/recalls/2023/2023-05-20.md) | 新东方 | 阅读、口语、写作 |
| [2023-05-23](toefl/recalls/2023/2023-05-23.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-05-31](toefl/recalls/2023/2023-05-31.md) | 新东方 | 阅读、口语、写作 |
| [2023-06-10](toefl/recalls/2023/2023-06-10.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-06-14](toefl/recalls/2023/2023-06-14.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-06-20](toefl/recalls/2023/2023-06-20.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-06-28](toefl/recalls/2023/2023-06-28.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-07-04](toefl/recalls/2023/2023-07-04.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-07-08](toefl/recalls/2023/2023-07-08.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-07-09](toefl/recalls/2023/2023-07-09.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-07-12](toefl/recalls/2023/2023-07-12.md) | 新东方 | 口语 |
| [2023-07-15](toefl/recalls/2023/2023-07-15.md) | 新东方 | 阅读、听力、口语、写作 |
| [2023-07-22](toefl/recalls/2023/2023-07-22.md) | 新东方 | 阅读、口语、写作 |
| [2023-07-23](toefl/recalls/2023/2023-07-23.md) | 新东方 | 听力 |

</details>

<details>
<summary>2022 年 · 24 份</summary>

| 日期或专题 | 来源 | 收录内容 |
| --- | --- | --- |
| [2022-09-04](toefl/recalls/2022/2022-09-04.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-09-07](toefl/recalls/2022/2022-09-07.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-09-17](toefl/recalls/2022/2022-09-17.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-09-18](toefl/recalls/2022/2022-09-18.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-09-21](toefl/recalls/2022/2022-09-21.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-09-24](toefl/recalls/2022/2022-09-24.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-09-25](toefl/recalls/2022/2022-09-25.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-10-15](toefl/recalls/2022/2022-10-15.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-10-20](toefl/recalls/2022/2022-10-20.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-10-22](toefl/recalls/2022/2022-10-22.md) | 新东方 | 阅读、口语、写作 |
| [2022-10-29](toefl/recalls/2022/2022-10-29.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-10-30](toefl/recalls/2022/2022-10-30.md) | 新东方 | 听力、口语 |
| [2022-11-02](toefl/recalls/2022/2022-11-02.md) | 新东方 | 阅读、口语、写作 |
| [2022-11-05](toefl/recalls/2022/2022-11-05.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-11-16](toefl/recalls/2022/2022-11-16.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-11-19](toefl/recalls/2022/2022-11-19.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-11-20](toefl/recalls/2022/2022-11-20.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-11-27](toefl/recalls/2022/2022-11-27.md) | 新东方 | 阅读、听力、口语 |
| [2022-12-03](toefl/recalls/2022/2022-12-03.md) | 新东方 | 阅读、口语、写作 |
| [2022-12-07](toefl/recalls/2022/2022-12-07.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-12-10](toefl/recalls/2022/2022-12-10.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-12-11](toefl/recalls/2022/2022-12-11.md) | 新东方 | 阅读、口语、写作 |
| [2022-12-17](toefl/recalls/2022/2022-12-17.md) | 新东方 | 阅读、听力、口语、写作 |
| [2022-12-21](toefl/recalls/2022/2022-12-21.md) | 新东方 | 阅读、听力、口语、写作 |

</details>

### TOEFL 专项练习

**口语与写作 173 组**　Ariel Lee 2026 年 12 月版含[邮件 45 封](toefl/responses/README.md#邮件)、[学术讨论 45 篇](toefl/responses/README.md#学术讨论)、[面试 39 组](toefl/responses/README.md#面试)和[复述 44 组](toefl/responses/README.md#复述)。题干相同的面试合并展示不同答法。范例分数为社区评价。

**PrepDrills 四科专项**　[补词 50 篇、组句 30 题与学术词汇 40 词](toefl/print-2026/README.md#prepdrills-四科专项)附练习和答案页码。[听力 54 题与面试 4 问](toefl/print-2026/prep-skills.csv)共 37 段录音。

**复述练习**　[PrepDrills 三组录音](toefl/print-2026/README.md#prepdrills-复述)按日常习惯、效率工作坊和研究图书馆三个场景分级。每组 1 段说明和 7 句练习。可逐句播放，或在本机 `toefl/print-2026/local/prep-audio/` 练习后再看核对稿。[24 段录音校验](toefl/print-2026/prep-audio.csv)

**听力辨意与写作表达**　[Study Suite 163 题](toefl/study-suite/practice.md)含 28 道说话人态度与讲座信号题、135 道搭配与语法等写作练习。另有[376 个学术词](toefl/study-suite/words.csv)、[主题词、词形、辨音与 30 道口语话题](toefl/study-suite/reference.md)。2026 年 12 月版，听力为文字材料。[题库与许可](toefl/study-suite/README.md#词汇与表达)

**阅读补词**　[按 50 组篇名选题](toefl/reading-50/README.md) · [同文与空号校验](toefl/reading-50/index.csv)。2026 年 12 月版有 150 条记录，按带空段落去重为 149 篇，9 篇存在答案长度与空格不符的情况。本机打开 `toefl/reading-50/local/index.html` 可练习，GitHub 提供上游下载链接。实考来源与转载许可待确认。

**2026 版打印资料**　[TST Prep 复述与面试各 5 组、写作 40 题](toefl/print-2026/README.md#tst-prep-口语与写作) · [口语题目与示范等 85 个 MP3](toefl/print-2026/audio.csv) · [LingoLeap 阅读 41 篇 237 题、邮件与面试示范、写作评分与中文指南](toefl/print-2026/README.md#lingoleap-阅读与评分)。6 份 PDF 和录音原件已下载到本机，转载许可待确认。[原站 PDF 与校验](toefl/print-2026/files.csv)

**听力分套练习**　[按套号和讲座话题选题](toefl/listening-36/README.md) · [题号、音频时间和重题位置](toefl/listening-36/questions.csv)。Bella 2026 年 12 月版共 35 套双模块练习，另有第 18 套的第二模块。1,657 条记录按文字稿、题干及原顺序选项去重后为 1,457 组。题文与 71 个音频已下载到本机，打开 `toefl/listening-36/local/index.html` 即可练习。原题年份与转载许可待确认，GitHub 提供[下载说明及文件校验](toefl/listening-36/README.md#文件来源)。

**SentenceLab 组句**　[300 题分级目录](toefl/sentencelab/README.md) · [下载离线自测页](toefl/sentencelab/practice.html)。2026 年 12 月版共 32 个语法专题，按提示排列词块，核对参考句与英文解析。直接阅读可选 [A2 · 45 题](toefl/sentencelab/a2.md)、[B1 · 105 题](toefl/sentencelab/b1.md)、[B2 · 120 题](toefl/sentencelab/b2.md)或 [C1 · 30 题](toefl/sentencelab/c1.md)。[上游许可](toefl/sentencelab/LICENSE)

**2026 年写作练习**　[组句 5 题](toefl/writing-lab/README.md#组句)附答案与语法提示，另有[邮件 4 题](toefl/writing-lab/README.md#邮件)和[学术讨论 4 题](toefl/writing-lab/README.md#学术讨论)。题目为 TOEFL Writing Lab 原创模拟。

**成绩与选校**　[11 档分数对照与院校查询](toefl/score-data/README.md)含 ToeflHub 2026 年 11 月整理的 24 所学校、71 条项目记录。区分最低分、建议分和竞争性分数，申请以项目官网为准。

**听力自测与口语计时**　[phenethol 的 2026 年 11 月版](https://github.com/phenethol/toefl-coach/tree/d015fbf893c824eb7122386c47eb67838eaf3f7d)提供合成语音练习，保留 [MIT 许可](toefl/coach/LICENSE)。下载 HTML 后在浏览器打开，录音已嵌入。两套听力各 30 题，分两个固定阶段，得分仅供自测。

| 练习 | 内容 | 做完再看 |
| --- | --- | --- |
| [听力 1](toefl/coach/listening-1.html) | 18 段录音，含鸟类迁徙与定价策略 | [文字稿与答案](toefl/coach/review-1.md) |
| [听力 2](toefl/coach/listening-2.html) | 16 段录音，含印象派、能源和语言学 | [文字稿与答案](toefl/coach/review-2.md) |
| [口语 1 · MP4](toefl/coach/speaking-section-1.mp4) | 校园导览与休闲活动，6 分 43 秒 | [复述与面试稿](toefl/coach/speaking-section-1.json) |
| [口语 2 · MP4](toefl/coach/speaking-section-2.mp4) | 新生周与理财，6 分 45 秒 | [复述与面试稿](toefl/coach/speaking-section-2.json) |
| [语言学习 · MP4](toefl/coach/languages-interview.mp4) · [环境 · MP4](toefl/coach/environment-interview.mp4) | 两组独立面试，各 4 问 | [语言稿](toefl/coach/languages.txt) · [环境稿](toefl/coach/environment.txt) |

另附[复述加练文字稿](toefl/coach/listen-repeat-drill-1.json)。视频按提示音留出回答时间，可用手机录下自己的回答。

**ETS 新版课堂练习**　四科各有 5 课。下列页码可直接跳到练习或答案，音频压缩包需先解压。

| 项目 | 练习与参考页 | 配套录音 |
| --- | --- | --- |
| [阅读](toefl/ETS-lessons/reading.pdf) | 主旨 [15](toefl/ETS-lessons/reading.pdf#page=15) / [答案 22](toefl/ETS-lessons/reading.pdf#page=22) · 细节 [28](toefl/ETS-lessons/reading.pdf#page=28) / [答案 35](toefl/ETS-lessons/reading.pdf#page=35) | — |
| [听力](toefl/ETS-lessons/listening.pdf) | 宿舍对话 [14](toefl/ETS-lessons/listening.pdf#page=14) / [原文 17](toefl/ETS-lessons/listening.pdf#page=17) · 演讲选题 [24](toefl/ETS-lessons/listening.pdf#page=24) / [原文 27](toefl/ETS-lessons/listening.pdf#page=27) | [7 段 MP3](toefl/ETS-lessons/listening-lesson-plans-audio.zip) |
| [口语](toefl/ETS-lessons/speaking.pdf) | [听后复述 9](toefl/ETS-lessons/speaking.pdf#page=9) · [互评 13](toefl/ETS-lessons/speaking.pdf#page=13) · 学生社团 [24](toefl/ETS-lessons/speaking.pdf#page=24) / [答案 29](toefl/ETS-lessons/speaking.pdf#page=29) | [11 段 MP3](toefl/ETS-lessons/speaking-lesson-plans-audio.zip) |
| [写作](toefl/ETS-lessons/writing.pdf) | 邮件 [14](toefl/ETS-lessons/writing.pdf#page=14) / [示例 15](toefl/ETS-lessons/writing.pdf#page=15) · [学术讨论 18](toefl/ETS-lessons/writing.pdf#page=18) | — |
| [口语作答示例](toefl/ETS-lessons/speaking-performance-levels.pdf) | 面试和复述各三段，Response 1、2、3 分别对应单题 3、4、5 分 | [6 段 MP3](toefl/ETS-lessons/sample-responses-audio-files.zip) |

**2026 版社区题库**　[PMZ-1028](https://github.com/PMZ-1028/toefl-2026) 的题目与答案未经 ETS 确认。即时应答是文字版，句子重组按参考答案拆词后重新打乱。下载 HTML 后在本地打开。

| 题型 | 离线练习 | 原始数据 |
| --- | --- | --- |
| 补全单词 | [146 篇](toefl/PMZ-2026/cloze.html) | [JSON](toefl/PMZ-2026/cloze.json) |
| 句子重组 | [405 题](toefl/PMZ-2026/writing.html) | [JSON](toefl/PMZ-2026/writing.json) |
| 即时应答 | [92 题](toefl/PMZ-2026/listening.html) | [JSON](toefl/PMZ-2026/listening.json) |
| 写邮件 | [77 题](toefl/PMZ-2026/email.html) | [JSON](toefl/PMZ-2026/email.json) |
| 学术讨论 | [63 题](toefl/PMZ-2026/discussion.html) | [JSON](toefl/PMZ-2026/discussion.json) |
| 访谈 | [46 组](toefl/PMZ-2026/interview.html) | [JSON](toefl/PMZ-2026/interview.json) |

[题目解析数据](toefl/PMZ-2026/expl.json) · [词义表](toefl/PMZ-2026/gloss.json)

**社区自编练习**　[Awesome TOEFL](https://github.com/WonderfulClaire/awesome-toefl) · [资源页](toefl/awesome-toefl/08-resources/resources.md) · [原许可](toefl/awesome-toefl/LICENSE)

阅读　[r1](toefl/awesome-toefl/reading/r1.md) · [r2](toefl/awesome-toefl/reading/r2.md) · [r3](toefl/awesome-toefl/reading/r3.md)

听力文本　[l1](toefl/awesome-toefl/listening/l1.md) · [l2](toefl/awesome-toefl/listening/l2.md) · [l3](toefl/awesome-toefl/listening/l3.md)

口语　[interview](toefl/awesome-toefl/speaking/interview.md) · [repeat-sentences](toefl/awesome-toefl/speaking/repeat-sentences.md)

写作　[academic-discussion](toefl/awesome-toefl/writing/academic-discussion.md) · [email](toefl/awesome-toefl/writing/email.md)

**旧版写作**　[2023 年 ETS 写作练习](toefl/practice-2023/ETS-writing.pdf) · [学术讨论模考](toefl/practice-2023/academic-discussion.pdf) · [来源仓库](https://github.com/little612pea/TOEFL-Learning)

[机构网页 77 条](toefl/online.md) · [资料和校验值](toefl/downloads.csv) · [GitHub 文件来源](toefl/sources.csv)

### TOEFL 音视频

[单独打开媒体目录](toefl/ETS-2026/README.md)。每个模块重新编号，按顺序点击说明和题号打开文件。部分说明重复使用，保留原有对应关系。287 段音视频未逐题听校，浏览器无法预览时请下载播放。

### student1

[学生卷 1 PDF](toefl/ETS-2026/full-length-1.pdf)　｜　阅读答案 [13](toefl/ETS-2026/full-length-1.pdf#page=13) · [14](toefl/ETS-2026/full-length-1.pdf#page=14)　听力答案 [25](toefl/ETS-2026/full-length-1.pdf#page=25) · [26](toefl/ETS-2026/full-length-1.pdf#page=26)　写作答案 [32](toefl/ETS-2026/full-length-1.pdf#page=32)

**听力模块 1 · 16 段**

[1](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question1.ogg) · [2](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question2.ogg) · [3](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question3.ogg) · [4](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question4.ogg) · [5](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question5.ogg) · [6](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question6.ogg) · [7](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question7.ogg) · [8](toefl/ETS-2026/media/student1/Listening1_Question_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/student1/Listening1_Conversation_Directions9-10.ogg) · [9-10](toefl/ETS-2026/media/student1/Listening1_Conversation_Questions9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/student1/Listening1_Conversation_Directions11-12.ogg) · [11-12](toefl/ETS-2026/media/student1/Listening1_Conversation_Questions11-12.ogg) · [说明 13-14](toefl/ETS-2026/media/student1/Listening1_Announcements_Directions13-14.ogg) · [13-14](toefl/ETS-2026/media/student1/Listening1_Announcements_Questions13-14.ogg) · [说明 15-18](toefl/ETS-2026/media/student1/Listening1_Academic_Talks_Directions15-18.ogg) · [15-18](toefl/ETS-2026/media/student1/Listening1_Academic_Talks_Questions15-18.ogg)

**听力模块 2 · 14 段**

[1](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question1.ogg) · [2](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question2.ogg) · [3](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question3.ogg) · [4](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question4.ogg) · [5](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question5.ogg) · [6](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question6.ogg) · [7](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question7.ogg) · [8](toefl/ETS-2026/media/student1/Listening2_Question_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/student1/Listening2_Conversation_Directions9-10.ogg) · [9-10](toefl/ETS-2026/media/student1/Listening2_Conversations_Questions9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/student1/Listening2_Announcements_Directions11-12.ogg) · [11-12](toefl/ETS-2026/media/student1/Listening2_Announcements_Questions11-12.ogg) · [说明 13-16](toefl/ETS-2026/media/student1/Listening2_Academic_Talks_Directions13-16.ogg) · [13-16](toefl/ETS-2026/media/student1/Listening2_Academic_Talks_Questions13-16.ogg)

**口语 · 跟读 · 8 段**

[说明](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Directions.ogg) · [1](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Question1.ogg) · [2](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Question2.ogg) · [3](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Question3.ogg) · [4](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Question4.ogg) · [5](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Question5.ogg) · [6](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Question6.ogg) · [7](toefl/ETS-2026/media/student1/Speaking_Listen_Repeat_Question7.ogg)

**口语 · 访谈 · 5 段**

[说明](toefl/ETS-2026/media/student1/Speaking_Interview_Directions.ogg) · [1](toefl/ETS-2026/media/student1/Speaking_Interview_Question1.mp4) · [2](toefl/ETS-2026/media/student1/Speaking_Interview_Question2.mp4) · [3](toefl/ETS-2026/media/student1/Speaking_Interview_Question3.mp4) · [4](toefl/ETS-2026/media/student1/Speaking_Interview_Question4.mp4)

### student2

[学生卷 2 PDF](toefl/ETS-2026/full-length-2.pdf)　｜　阅读答案 [13](toefl/ETS-2026/full-length-2.pdf#page=13) · [14](toefl/ETS-2026/full-length-2.pdf#page=14)　听力答案 [26](toefl/ETS-2026/full-length-2.pdf#page=26) · [27](toefl/ETS-2026/full-length-2.pdf#page=27)　写作答案 [33](toefl/ETS-2026/full-length-2.pdf#page=33)

**听力模块 1 · 16 段**

[1](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question1.ogg) · [2](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question2.ogg) · [3](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question3.ogg) · [4](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question4.ogg) · [5](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question5.ogg) · [6](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question6.ogg) · [7](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question7.ogg) · [8](toefl/ETS-2026/media/student2/Listening1_Question_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/student2/Listening1_Conversations_Directions9-10.ogg) · [9-10](toefl/ETS-2026/media/student2/Listening1_Conversations_Questions9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/student2/Listening1_Conversations_Directions11-12.ogg) · [11-12](toefl/ETS-2026/media/student2/Listening1_Conversations_Questions11-12.ogg) · [说明 13-14](toefl/ETS-2026/media/student2/Listening1_Announcements_Directions13-14.ogg) · [13-14](toefl/ETS-2026/media/student2/Listening1_Announcements_Questions13-14.ogg) · [说明 15-18](toefl/ETS-2026/media/student2/Listening1_Academic_Talks_Directions15-18.ogg) · [15-18](toefl/ETS-2026/media/student2/Listening1_Academic_Talks_Questions15-18.ogg)

**听力模块 2 · 14 段**

[1](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question1.ogg) · [2](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question2.ogg) · [3](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question3.ogg) · [4](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question4.ogg) · [5](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question5.ogg) · [6](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question6.ogg) · [7](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question7.ogg) · [8](toefl/ETS-2026/media/student2/Listening2_Question_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/student2/Listening2_Conversations_Directions9-10.ogg) · [9-10](toefl/ETS-2026/media/student2/Listening2_Conversations_Questions9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/student2/Listening2_Announcements_Directions11-12.ogg) · [11-12](toefl/ETS-2026/media/student2/Listening2_Announcements_Questions11-12.ogg) · [说明 13-16](toefl/ETS-2026/media/student2/Listening2_Academic_Talks_Directions13-16.ogg) · [13-16](toefl/ETS-2026/media/student2/Listening2_Academic_Talks_Questions13-16.ogg)

**口语 · 跟读 · 8 段**

[说明](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Directions.ogg) · [1](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Question1.ogg) · [2](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Question2.ogg) · [3](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Question3.ogg) · [4](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Question4.ogg) · [5](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Question5.ogg) · [6](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Question6.ogg) · [7](toefl/ETS-2026/media/student2/Speaking_Listen_Repeat_Question7.ogg)

**口语 · 访谈 · 5 段**

[说明](toefl/ETS-2026/media/student2/Speaking_Interview_Directions.ogg) · [1](toefl/ETS-2026/media/student2/Speaking_Interview_Question1.mp4) · [2](toefl/ETS-2026/media/student2/Speaking_Interview_Question2.mp4) · [3](toefl/ETS-2026/media/student2/Speaking_Interview_Question3.mp4) · [4](toefl/ETS-2026/media/student2/Speaking_Interview_Question4.mp4)

### teacher1

[教师卷 1 PDF](toefl/ETS-2026/teachers-resources-1.pdf)　｜　阅读答案 [12](toefl/ETS-2026/teachers-resources-1.pdf#page=12) · [13](toefl/ETS-2026/teachers-resources-1.pdf#page=13)　听力答案 [24](toefl/ETS-2026/teachers-resources-1.pdf#page=24) · [25](toefl/ETS-2026/teachers-resources-1.pdf#page=25)　写作答案 [31](toefl/ETS-2026/teachers-resources-1.pdf#page=31)

**听力模块 1 · 12 段**

[1](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question1.mp3) · [2](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question2.mp3) · [3](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question3.mp3) · [4](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question4.mp3) · [5](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question5.mp3) · [6](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question6.mp3) · [7](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question7.mp3) · [8](toefl/ETS-2026/media/teacher1/Listening1_Listen_Response_Question8.mp3) · [9-10](toefl/ETS-2026/media/teacher1/Listening1_Conversation_Questions_9-10.mp3) · [11-12](toefl/ETS-2026/media/teacher1/Listening1_Conversation_Questions_11-12.mp3) · [13-14](toefl/ETS-2026/media/teacher1/Listening1_Announcement_Questions_13-14.mp3) · [15-18](toefl/ETS-2026/media/teacher1/Listening1_Academic_Talk_Questions_15-18.mp3)

**听力模块 2 · 11 段**

[1](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question1.mp3) · [2](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question2.mp3) · [3](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question3.mp3) · [4](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question4.mp3) · [5](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question5.mp3) · [6](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question6.mp3) · [7](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question7.mp3) · [8](toefl/ETS-2026/media/teacher1/Listening2_Listen_Response_Question8.mp3) · [9-10](toefl/ETS-2026/media/teacher1/Listening2_Conversation_Question_9-10.mp3) · [11-12](toefl/ETS-2026/media/teacher1/Listening2_Announcement_Questions_11-12.mp3) · [13-16](toefl/ETS-2026/media/teacher1/Listening2_Academic_Talk_Questions_13-16.mp3)

**口语 · 跟读 · 8 段**

[说明](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Directions.mp3) · [1](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Question1.mp3) · [2](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Question2.mp3) · [3](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Question3.mp3) · [4](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Question4.mp3) · [5](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Question5.mp3) · [6](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Question6.mp3) · [7](toefl/ETS-2026/media/teacher1/Speaking_Listen_Repeat_Question7.mp3)

**口语 · 访谈 · 5 段**

[说明](toefl/ETS-2026/media/teacher1/Speaking_Interview_Directions.mp3) · [1](toefl/ETS-2026/media/teacher1/Speaking_Interview_Question1.mp3) · [2](toefl/ETS-2026/media/teacher1/Speaking_Interview_Question2.mp3) · [3](toefl/ETS-2026/media/teacher1/Speaking_Interview_Question3.mp3) · [4](toefl/ETS-2026/media/teacher1/Speaking_Interview_Question4.mp3)

### teacher2

[教师卷 2 PDF](toefl/ETS-2026/teachers-resources-2.pdf)　｜　阅读答案 [13](toefl/ETS-2026/teachers-resources-2.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-2.pdf#page=14)　听力答案 [26](toefl/ETS-2026/teachers-resources-2.pdf#page=26) · [27](toefl/ETS-2026/teachers-resources-2.pdf#page=27)　写作答案 [33](toefl/ETS-2026/teachers-resources-2.pdf#page=33)

**听力模块 1 · 12 段**

[1](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question1.mp3) · [2](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question2.mp3) · [3](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question3.mp3) · [4](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question4.mp3) · [5](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question5.mp3) · [6](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question6.mp3) · [7](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question7.mp3) · [8](toefl/ETS-2026/media/teacher2/Listening1_Listen_Response_Question8.mp3) · [9-10](toefl/ETS-2026/media/teacher2/Listening1_Conversation_Questions_9-10.mp3) · [11-12](toefl/ETS-2026/media/teacher2/Listening1_Conversation_Questions_11-12.mp3) · [13-14](toefl/ETS-2026/media/teacher2/Listening1_Announcement_Questions_13-14.mp3) · [15-18](toefl/ETS-2026/media/teacher2/Listening1_Academic_Talk_Questions_15-18.mp3)

**听力模块 2 · 11 段**

[1](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question1.mp3) · [2](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question2.mp3) · [3](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question3.mp3) · [4](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question4.mp3) · [5](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question5.mp3) · [6](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question6.mp3) · [7](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question7.mp3) · [8](toefl/ETS-2026/media/teacher2/Listening2_Listen_Response_Question8.mp3) · [9-10](toefl/ETS-2026/media/teacher2/Listening2_Conversation_Questions_9-10.mp3) · [11-12](toefl/ETS-2026/media/teacher2/Listening2_Announcement_Questions_11-12.mp3) · [13-16](toefl/ETS-2026/media/teacher2/Listening2_Academic_Talk_Questions_13-16.mp3)

**口语 · 跟读 · 8 段**

[说明](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Directions.mp3) · [1](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Question1.mp3) · [2](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Question2.mp3) · [3](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Question3.mp3) · [4](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Question4.mp3) · [5](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Question5.mp3) · [6](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Question6.mp3) · [7](toefl/ETS-2026/media/teacher2/Speaking_Listen_Repeat_Question7.mp3)

**口语 · 访谈 · 5 段**

[说明](toefl/ETS-2026/media/teacher2/Speaking_Interview_Directions.mp3) · [1](toefl/ETS-2026/media/teacher2/Speaking_Interview_Question1.mp3) · [2](toefl/ETS-2026/media/teacher2/Speaking_Interview_Question2.mp3) · [3](toefl/ETS-2026/media/teacher2/Speaking_Interview_Question3.mp3) · [4](toefl/ETS-2026/media/teacher2/Speaking_Interview_Question4.mp3)

### teacher3

[教师卷 3 PDF](toefl/ETS-2026/teachers-resources-3.pdf)　｜　阅读答案 [13](toefl/ETS-2026/teachers-resources-3.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-3.pdf#page=14)　听力答案 [29](toefl/ETS-2026/teachers-resources-3.pdf#page=29) · [30](toefl/ETS-2026/teachers-resources-3.pdf#page=30)　写作答案 [36](toefl/ETS-2026/teachers-resources-3.pdf#page=36)

**听力模块 1 · 16 段**

[1](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question1.ogg) · [2](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question2.ogg) · [3](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question3.ogg) · [4](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question4.ogg) · [5](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question5.ogg) · [6](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question6.ogg) · [7](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question7.ogg) · [8](toefl/ETS-2026/media/teacher3/Listening1_Listen_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/teacher3/Listening1_Conversation_Directions_9-10.ogg) · [9-10](toefl/ETS-2026/media/teacher3/Listening1_Conversation_Questions_9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/teacher3/Listening1_Conversation_Directions_11-12.ogg) · [11-12](toefl/ETS-2026/media/teacher3/Listening1_Conversation_Questions_11-12.ogg) · [说明 13-14](toefl/ETS-2026/media/teacher3/Listening1_Announcement_Directions_13-14.ogg) · [13-14](toefl/ETS-2026/media/teacher3/Listening1_Announcement_Questions_13-14.ogg) · [说明 15-18](toefl/ETS-2026/media/teacher3/Listening1_Academic_Talk_Directions_15-18.ogg) · [15-18](toefl/ETS-2026/media/teacher3/Listening1_Academic_Talk_Questions_15-18.ogg)

**听力模块 2 · 14 段**

[1](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question1.ogg) · [2](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question2.ogg) · [3](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question3.ogg) · [4](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question4.ogg) · [5](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question5.ogg) · [6](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question6.ogg) · [7](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question7.ogg) · [8](toefl/ETS-2026/media/teacher3/Listening2_Listen_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/teacher3/Listening2_Conversation_Directions_9-10.ogg) · [9-10](toefl/ETS-2026/media/teacher3/Listening2_Conversation_Questions_9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/teacher3/Listening2_Announcement_Directions_11-12.ogg) · [11-12](toefl/ETS-2026/media/teacher3/Listening2_Announcement_Questions_11-12.ogg) · [说明 13-16](toefl/ETS-2026/media/teacher3/Listening2_Academic_Talk_Directions_13-16.ogg) · [13-16](toefl/ETS-2026/media/teacher3/Listening2_Academic_Talk_Questions_13-16.ogg)

**口语 · 跟读 · 8 段**

[说明](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_Directions.ogg) · [1](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_1.ogg) · [2](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_2.ogg) · [3](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_3.ogg) · [4](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_4.ogg) · [5](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_5.ogg) · [6](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_6.ogg) · [7](toefl/ETS-2026/media/teacher3/Speaking_Listen_Repeat_7.ogg)

**口语 · 访谈 · 5 段**

[说明](toefl/ETS-2026/media/teacher3/Speaking_Interview_Directions.ogg) · [1](toefl/ETS-2026/media/teacher3/Speaking_Interview_1.mp4) · [2](toefl/ETS-2026/media/teacher3/Speaking_Interview_2.mp4) · [3](toefl/ETS-2026/media/teacher3/Speaking_Interview_3.mp4) · [4](toefl/ETS-2026/media/teacher3/Speaking_Interview_4.mp4)

### teacher4

[教师卷 4 PDF](toefl/ETS-2026/teachers-resources-4.pdf)　｜　阅读答案 [13](toefl/ETS-2026/teachers-resources-4.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-4.pdf#page=14)　听力答案 [29](toefl/ETS-2026/teachers-resources-4.pdf#page=29) · [30](toefl/ETS-2026/teachers-resources-4.pdf#page=30)　写作答案 [36](toefl/ETS-2026/teachers-resources-4.pdf#page=36)

**听力模块 1 · 16 段**

[1](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question1.ogg) · [2](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question2.ogg) · [3](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question3.ogg) · [4](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question4.ogg) · [5](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question5.ogg) · [6](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question6.ogg) · [7](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question7.ogg) · [8](toefl/ETS-2026/media/teacher4/Listening1_Listen_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/teacher4/Listening1_Conversation_Directions_9-10.ogg) · [9-10](toefl/ETS-2026/media/teacher4/Listening1_Conversation_Questions_9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/teacher4/Listening1_Conversation_Directions_11-12.ogg) · [11-12](toefl/ETS-2026/media/teacher4/Listening1_Conversation_Questions_11-12.ogg) · [说明 13-14](toefl/ETS-2026/media/teacher4/Listening1_Announcement_Directions_13-14.ogg) · [13-14](toefl/ETS-2026/media/teacher4/Listening1_Announcement_Questions_13-14.ogg) · [说明 15-18](toefl/ETS-2026/media/teacher4/Listening1_Academic_Talk_Directions_15-18.ogg) · [15-18](toefl/ETS-2026/media/teacher4/Listening1_Academic_Talk_Questions_15-18.ogg)

**听力模块 2 · 14 段**

[1](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question1.ogg) · [2](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question2.ogg) · [3](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question3.ogg) · [4](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question4.ogg) · [5](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question5.ogg) · [6](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question6.ogg) · [7](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question7.ogg) · [8](toefl/ETS-2026/media/teacher4/Listening2_Listen_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/teacher4/Listening2_Conversation_Directions_9-10.ogg) · [9-10](toefl/ETS-2026/media/teacher4/Listening2_Conversation_Questions_9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/teacher4/Listening2_Announcement_Directions_11-12.ogg) · [11-12](toefl/ETS-2026/media/teacher4/Listening2_Announcement_Questions_11-12.ogg) · [说明 13-16](toefl/ETS-2026/media/teacher4/Listening2_Academic_Talk_Directions_13-16.ogg) · [13-16](toefl/ETS-2026/media/teacher4/Listening2_Academic_Talk_Questions_13-16.ogg)

**口语 · 跟读 · 8 段**

[说明](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_Directions.ogg) · [1](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_1.ogg) · [2](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_2.ogg) · [3](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_3.ogg) · [4](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_4.ogg) · [5](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_5.ogg) · [6](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_6.ogg) · [7](toefl/ETS-2026/media/teacher4/Speaking_Listen_Repeat_7.ogg)

**口语 · 访谈 · 5 段**

[说明](toefl/ETS-2026/media/teacher4/Speaking_Interview_Directions.ogg) · [1](toefl/ETS-2026/media/teacher4/Speaking_Interview_1.mp4) · [2](toefl/ETS-2026/media/teacher4/Speaking_Interview_2.mp4) · [3](toefl/ETS-2026/media/teacher4/Speaking_Interview_3.mp4) · [4](toefl/ETS-2026/media/teacher4/Speaking_Interview_4.mp4)

### teacher5

[教师卷 5 PDF](toefl/ETS-2026/teachers-resources-5.pdf)　｜　阅读答案 [13](toefl/ETS-2026/teachers-resources-5.pdf#page=13) · [14](toefl/ETS-2026/teachers-resources-5.pdf#page=14)　听力答案 [28](toefl/ETS-2026/teachers-resources-5.pdf#page=28) · [29](toefl/ETS-2026/teachers-resources-5.pdf#page=29)　写作答案 [35](toefl/ETS-2026/teachers-resources-5.pdf#page=35)

**听力模块 1 · 16 段**

[1](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question1.ogg) · [2](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question2.ogg) · [3](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question3.ogg) · [4](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question4.ogg) · [5](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question5.ogg) · [6](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question6.ogg) · [7](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question7.ogg) · [8](toefl/ETS-2026/media/teacher5/Listening1_Listen_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/teacher5/Listening1_Conversation_Directions_9-10.ogg) · [9-10](toefl/ETS-2026/media/teacher5/Listening1_Conversation_Questions_9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/teacher5/Listening1_Conversation_Directions_11-12.ogg) · [11-12](toefl/ETS-2026/media/teacher5/Listening1_Conversation_Questions_11-12.ogg) · [说明 13-14](toefl/ETS-2026/media/teacher5/Listening1_Announcement_Directions_13-14.ogg) · [13-14](toefl/ETS-2026/media/teacher5/Listening1_Announcement_Questions_13-14.ogg) · [说明 15-18](toefl/ETS-2026/media/teacher5/Listening1_Academic_Talk_Directions_15-18.ogg) · [15-18](toefl/ETS-2026/media/teacher5/Listening1_Academic_Talk_Questions_15-18.ogg)

**听力模块 2 · 14 段**

[1](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question1.ogg) · [2](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question2.ogg) · [3](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question3.ogg) · [4](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question4.ogg) · [5](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question5.ogg) · [6](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question6.ogg) · [7](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question7.ogg) · [8](toefl/ETS-2026/media/teacher5/Listening2_Listen_Response_Question8.ogg) · [说明 9-10](toefl/ETS-2026/media/teacher5/Listening2_Conversation_Directions_9-10.ogg) · [9-10](toefl/ETS-2026/media/teacher5/Listening2_Conversation_Questions_9-10.ogg) · [说明 11-12](toefl/ETS-2026/media/teacher5/Listening2_Announcement_Directions_11-12.ogg) · [11-12](toefl/ETS-2026/media/teacher5/Listening2_Announcement_Questions_11-12.ogg) · [说明 13-16](toefl/ETS-2026/media/teacher5/Listening2_Academic_Talk_Directions_13-16.ogg) · [13-16](toefl/ETS-2026/media/teacher5/Listening2_Academic_Talk_Questions_13-16.ogg)

**口语 · 跟读 · 8 段**

[说明](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_Directions.ogg) · [1](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_1.ogg) · [2](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_2.ogg) · [3](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_3.ogg) · [4](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_4.ogg) · [5](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_5.ogg) · [6](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_6.ogg) · [7](toefl/ETS-2026/media/teacher5/Speaking_Listen_Repeat_7.ogg)

**口语 · 访谈 · 5 段**

[说明](toefl/ETS-2026/media/teacher5/Speaking_Interview_Directions.ogg) · [1](toefl/ETS-2026/media/teacher5/Speaking_Interview_1.mp4) · [2](toefl/ETS-2026/media/teacher5/Speaking_Interview_2.mp4) · [3](toefl/ETS-2026/media/teacher5/Speaking_Interview_3.mp4) · [4](toefl/ETS-2026/media/teacher5/Speaking_Interview_4.mp4)

## 机构网页

本节收录 96 个外部入口，部分可能要求登录、扫码或已失效。可离线阅读的内容已在上方单独列出。

<details>
<summary>GRE 机构网页</summary>

#### 2026

- [2026-03 · 考满分 · 考情与机经](https://gre.kmf.com/practise/pre/7818/0/0/0)

#### 2025

- [2025-10 · 考满分 · 考情与机经](https://course.kmf.com/article/1089/36/0)
- [2025-09 · 考满分 · 考情与机经](https://course.kmf.com/article/1090/36/1)
- [2025-08 · 考满分 · 考情与机经](https://course.kmf.com/article/1060/36/1)
- [2025-03 · GRE必考题 · 回忆题第 1、2 套领取说明](https://www.becauseprep.com/news/857)
- [2025-03 · 考满分 · 考情与机经](https://gre.kmf.com/article/detail/1039/28/0)
- [2025-01 · GRE必考题 · 回忆题第 1 套领取说明](https://www.becauseprep.com/news/839)
- [2025-01 · 考满分 · 考情与机经](https://course.kmf.com/article/1029/55/0)

#### 2024

- [2024-09 · 考满分 · 考情与机经](https://course.kmf.com/article/1001/55/0)
- [2024-08 · 考满分 · 考情与机经](https://course.kmf.com/article/982/55/0)
- [2024-06 · 考满分 · 考情与机经](https://course.kmf.com/article/962/55/0)
- [2024-04 · 考满分 · 考情与机经](https://course.kmf.com/article/796/55/0)
- [2024-02 · 考满分 · 考情与机经](https://course.kmf.com/article/794/55/0)
- [2024-01 · GRE必考题 · 考情与机经](https://www.becauseprep.com/news/747)
- [2024-01 · 考满分 · 考情与机经](https://course.kmf.com/article/793/55/0)
- [2024-01 至 05 · 考满分 · 考情与机经](https://course.kmf.com/article/791/55/0)

#### 2023

- [2023 全年 · 考满分 · 考情与机经](https://course.kmf.com/article/792/55/0)
- [2023 · 考满分 · 考情与机经](https://course.kmf.com/article/635/1/1)

#### 2022

- [2022-04 · 考满分 · 考情与机经](https://course.kmf.com/article/634/36/1)


</details>

<details>
<summary>TOEFL 机构网页</summary>

#### 2026

- [2026-07-05 · 环球教育 · 考情](https://nanjing.gedu.org/contents/9758/379776.html)
- [2026-07-04 · 环球教育 · 考情](https://quyouxue.gedu.org/contents/9758/379775.html)
- [2026-06-27 · 环球教育 · 考情](https://gedu.org/contents/9758/379774.html)
- [2026-05-24 · 环球教育 · 考情](https://beijing.gedu.org/contents/9758/379656.html)
- [2026-04-29 · 环球教育 · 考情](https://beijing.gedu.org/contents/9758/379653.html)

#### 2025

- [2025-12-13 · TestDaily · 考情与机经](https://www.testdaily.cn/104620/)
- [2025-05-25 · TestDaily · 考情与机经](https://www.testdaily.cn/104046/)
- [2025-05-17 · TestDaily · 考情与机经](https://www.testdaily.cn/104018/)
- [2025-05-17 · TestDaily · 考情与机经](https://www.testdaily.cn/104131/)

#### 2024

- [2024-09-22 · 新东方 · 考情](https://sat.xdf.cn/202410/13933707.html)
- [2024-09-21 · 新东方 · 考情](https://sat.xdf.cn/202410/13933717.html)
- [2024-09-07 至 09-08 · 新东方 · 考情](https://sat.xdf.cn/202410/13933669.html)
- [2024-08-17 · 新东方 · 考情](https://sat.xdf.cn/202410/13933686.html)
- [2024-07-20 · 新东方 · 考情](https://sat.xdf.cn/202410/13933694.html)
- [2024-07-10 · TestDaily · 考情与机经](https://www.testdaily.cn/99829/)
- [2024-04-27 · 新东方 · 听力](https://toefl.xdf.cn/202405/13708719.html)
- [2024-04-27 · 新东方 · 口语](https://toefl.xdf.cn/202405/13708721.html)
- [2024-04-27 · 新东方 · 阅读](https://toefl.xdf.cn/202405/13708717.html)

#### 2023

- [2023-07-22 · 新东方 · 阅读](https://toefl.xdf.cn/202401/13611349.html)
- [2023-07-22 · 新东方 · 写作](https://toefl.xdf.cn/202401/13611367.html)
- [2023-07-15 · 新东方 · 阅读](https://toefl.xdf.cn/202307/13456655.html)
- [2023-07-15 · 新东方 · 各科](https://toefl.xdf.cn/202307/13456676.html)
- [2023-07-08 · 新东方 · 阅读](https://toefl.xdf.cn/202307/13456574.html)
- [2023-06-28 · 新东方 · 听力](https://toefl.xdf.cn/202307/13419386.html)
- [2023-06-28 · 新东方 · 各科](https://toefl.xdf.cn/202307/13420505.html)
- [2023-06-20 · 新东方 · 写作](https://toefl.xdf.cn/202307/13418997.html)
- [2023-06-14 · 新东方 · 口语](https://toefl.xdf.cn/202306/13356692.html)
- [2023-06-14 · 新东方 · 各科](https://toefl.xdf.cn/202306/13356716.html)
- [2023-06-10 · 新东方 · 各科](https://toefl.xdf.cn/202306/13351743.html)
- [2023-05-31 · 新东方 · 口语](https://toefl.xdf.cn/202306/13327491.html)
- [2023-05-31 · 新东方 · 写作](https://toefl.xdf.cn/202306/13327493.html)
- [2023-05-23 · 新东方 · 听力](https://toefl.xdf.cn/202305/13284408.html)
- [2023-05-23 · 新东方 · 阅读](https://toefl.xdf.cn/202305/13284394.html)
- [2023-05-20 · 新东方 · 写作](https://toefl.xdf.cn/202305/13284030.html)
- [2023-05-13 · 新东方 · 阅读](https://toefl.xdf.cn/202305/13244510.html)
- [2023-04-29 · 新东方 · 口语](https://toefl.xdf.cn/202305/13198868.html)
- [2023-04-29 · 新东方 · 阅读](https://toefl.xdf.cn/202305/13198800.html)
- [2023-04-26 · 新东方 · 口语](https://toefl.xdf.cn/202304/13160718.html)
- [2023-04-26 · 新东方 · 听力](https://toefl.xdf.cn/202304/13160687.html)
- [2023-04-26 · 新东方 · 写作](https://toefl.xdf.cn/202304/13160769.html)
- [2023-04-26 · 新东方 · 各科](https://toefl.xdf.cn/202304/13160927.html)
- [2023-04-12 · 新东方 · 写作](https://toefl.xdf.cn/202304/13127414.html)
- [2023-04-01 · 新东方 · 口语](https://toefl.xdf.cn/202304/13055461.html)
- [2023-03-25 · 新东方 · 各科](https://toefl.xdf.cn/202303/13017628.html)
- [2023-03-22 · 新东方 · 口语](https://toefl.xdf.cn/202303/12999455.html)
- [2023-03-18 · 新东方 · 听力](https://toefl.xdf.cn/202303/12993590.html)
- [2023-03-04 · 新东方 · 听力](https://toefl.xdf.cn/202303/12967062.html)
- [2023-02-25 · 新东方 · 写作](https://toefl.xdf.cn/202302/12919888.html)
- [2023-02-25 · 新东方 · 阅读](https://toefl.xdf.cn/202302/12919246.html)
- [2023-02-11 · 新东方 · 各科](https://toefl.xdf.cn/202302/12879104.html)
- [2023-02-07 · 新东方 · 各科](https://toefl.xdf.cn/202302/12842332.html)
- [2023-01-14 · 新东方 · 各科](https://toefl.xdf.cn/202301/12779998.html)
- [2023 · 新东方 · 全年](https://toefl.xdf.cn/202301/12753698.html)

#### 2022

- [2022-12-21 · 新东方 · 口语](https://toefl.xdf.cn/202212/12700491.html)
- [2022-12-21 · 新东方 · 阅读](https://toefl.xdf.cn/202212/12700425.html)
- [2022-12-21 · 新东方 · 写作](https://toefl.xdf.cn/202212/12700507.html)
- [2022-12-17 · 新东方 · 口语](https://toefl.xdf.cn/202212/12680164.html)
- [2022-12-17 · 新东方 · 听力](https://toefl.xdf.cn/202212/12680162.html)
- [2022-12-17 · 新东方 · 阅读](https://toefl.xdf.cn/202212/12680158.html)
- [2022-12-17 · 新东方 · 写作](https://toefl.xdf.cn/202212/12680167.html)
- [2022-12-11 · 新东方 · 写作](https://toefl.xdf.cn/202212/12664569.html)
- [2022-12-11 · 新东方 · 阅读](https://toefl.xdf.cn/202212/12664555.html)
- [2022-12-10 · 新东方 · 口语](https://toefl.xdf.cn/202212/12664441.html)
- [2022-12-10 · 新东方 · 写作](https://toefl.xdf.cn/202212/12664453.html)
- [2022-12-07 · 新东方 · 口语](https://toefl.xdf.cn/202212/12642739.html)
- [2022-12-07 · 新东方 · 写作](https://toefl.xdf.cn/202212/12642745.html)
- [2022-12-07 · 新东方 · 各科](https://toefl.xdf.cn/202212/12642752.html)
- [2022-12-03 · 新东方 · 口语](https://toefl.xdf.cn/202212/12638055.html)
- [2022-12-03 · 新东方 · 写作](https://toefl.xdf.cn/202212/12638058.html)
- [2022-12-03 · 新东方 · 阅读](https://toefl.xdf.cn/202212/12638053.html)
- [2022-11-27 · 新东方 · 口语](https://toefl.xdf.cn/202211/12598321.html)
- [2022-11-27 · 新东方 · 听力](https://toefl.xdf.cn/202211/12598319.html)
- [2022-11-19 · 新东方 · 口语](https://toefl.xdf.cn/202211/12574818.html)
- [2022-11-16 · 新东方 · 写作](https://toefl.xdf.cn/202211/12572364.html)
- [2022-10-30 · 新东方 · 听力](https://toefl.xdf.cn/202211/12438681.html)
- [2022-10-22 · 新东方 · 口语](https://toefl.xdf.cn/202210/12405371.html)
- [2022-09-17 · 新东方 · 听力](https://toefl.xdf.cn/202209/12257105.html)


</details>

## 来源与校验

[GRE 158 题的原页与月份](gre/kmf/year-end-sources.csv) · [托福 12 月 30 日回顾](https://tuonidefu.com.cn/blogs/512) · [口语与写作 178 份上游记录](toefl/responses/sources.csv) · [托福四科原始题库](toefl/fazeel/sample-test.json) · [听力与面试 37 段录音](toefl/print-2026/prep-skills.csv)

[GRE 65 题来源](gre/kmf/december-sources.csv) · [GRE Quant Gratis 原始题库](gre/gratis/questions.json) · [托福月报来源](toefl/by-date/monthly-sources.csv) · [托福日期来源](toefl/by-date/sources.csv) · [Concord 录音](toefl/print-2026/concord-audio.csv)

[GRE 33 题来源](gre/kmf/review-sources.csv) · [托福十场回忆来源](toefl/by-date/sources.csv) · [GRE 本机 PDF](gre/print-2026/files.csv) · [托福本机 PDF](toefl/print-2026/files.csv) · [复述录音](toefl/print-2026/prep-audio.csv)

2026 年 12 月 29 日逐份核对了 [ETS GRE 无障碍备考页](https://www.ets.org/gre/test-takers/general-test/prepare/test-prep-accessible-formats.html)和 [TOEFL 教师备考页](https://www.ets.org/toefl/teachers-advisors-agents/ibt/teaching/preparing-students.html)的 46 份 PDF。其中 35 份与本库或本机已有文件的 SHA256 相同，其余 11 份 GRE 大字版分册及题图的文件日期均在 2010 年，因超出时间范围未收录。

[GRE 机经 26 题来源](gre/kmf/mixed-sources.csv) · [GRE Pilot 原题库](gre/pilot/questions.json) · [托福补词文件](toefl/reading-50/files.csv) · [托福打印资料](toefl/print-2026/files.csv) · [托福口语录音](toefl/print-2026/audio.csv)

[GRE 数学加练来源](gre/kmf/quant-extra-sources.csv) · [GRE 数学模拟题库与许可](gre/trainer/README.md#来源) · [托福听力下载清单](toefl/listening-36/files.csv) · [托福组句原始题库](toefl/sentencelab/README.md)

[GRE 分目录](gre/README.md) · [TOEFL 分目录](toefl/README.md) · [仓库许可](LICENSE)

[GRE 语文来源](gre/verbal/sources.csv) · [GRE 数学来源](gre/kmf/math-sources.csv) · [TOEFL 日期索引来源](toefl/by-date/sources.csv)

[GRE 单空来源](gre/kmf/single-sources.csv) · [托福 2026 学术讨论来源](toefl/by-date/discussion-2026-sources.csv) · [GRE 下载校验](gre/downloads.csv) · [托福下载校验](toefl/downloads.csv)

[GRE 阅读回忆来源](gre/kmf/rc-sources.csv) · [GRE 多空填空来源](gre/kmf/blanks-sources.csv) · [托福面试来源](toefl/by-date/interview-sources.csv) · [本地 GRE 资料校验](gre/print-2026/files.csv)

两个目录的 downloads.csv 记录本地资料大小、SHA256 和下载地址或出处索引。网页整理稿与原站文件分别校验。新航道宁波的三篇回顾仅核对了网页正文，来源表的原网页哈希留空。此前收录的 25 份 Study Suite 原始数据的固定版本链接与 Git 对象编号见两份 downloads.csv。早期 GitHub 文件另见各目录的 sources.csv。原站及第三方文件保留各自权利说明。Fluova 题目和本库改编练习适用 [CC BY-SA 4.0](toefl/fluova/LICENSE.md)，GRE Recall 词表附[上游 MIT 许可](gre/recall-vocab/LICENSE)。

按卷面版本、机构标注或来源说明判断年份。无法确认年份的补充题库不计入实考场次。[ERICXUCHI 的旧版汇编](https://github.com/ERICXUCHI/GRE-Resource) 和 [RuiWang6188 的历史资料](https://github.com/RuiWang6188/GRE-All-In-One) 缺少区间内实考整卷的可靠依据。另有 GitHub 上的 GRE 1,250 题、阅读 260 篇、数学 170 难题原件创建于 2018 至 2019 年，本次未收录。
