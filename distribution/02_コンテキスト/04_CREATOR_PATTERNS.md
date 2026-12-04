# aCreator v2.1.9 — 04_CREATOR_PATTERNS.md

以下のSOURCE見出しは元資料の識別名です。ファイルシステム上のパスではありません。


---
## SOURCE: patterns/PATTERN_COMPOSER_RULES.md

# Pattern Composer Rules v1.0

## 出力必須項目
- primary_pattern
- secondary_patterns
- selection_reason
- rejected_patterns
- composition_modules
- pattern_quality_gates

## 合成手順
1. Primary Patternの読者ゴールを固定する。
2. Primary Patternの必須モジュールを配置する。
3. Secondary Patternから読者課題に必要なモジュールだけを追加する。
4. Coverage Mapと照合して不足論点を補う。
5. 重複見出し、意図分散、過剰な商業化を除去する。
6. Pattern固有ゲートをPublication Gateへ追加する。

## 禁止
- 3件を超えるPattern合成
- キーワード出現だけによる機械的選択
- 比較根拠がない比較表
- 実体験がないレビュー表現
- Primary Patternの目的をSecondaryが上書きすること


## UAT確定共通規則（v1.1）
- 主検索意図をタイトル前半と導入で直接示す。
- FAQは本文の重複を避け、情報利得がある場合だけ追加する。
- 内部リンクは件数より意味的関連性と読者の次の行動を優先する。
- 比較表、独自体験、PR表記、広告・商品リンクなど有用な既存資産を保護する。
- YMYLまたは重大安全リスクではSafety GateをPatternより優先する。


---
## SOURCE: patterns/PATTERN_INDEX.md

# Pattern Library Index v1.2

Patternは記事の書式テンプレートではなく、検索意図に応じた設計・品質判定ルールである。

## ロード順序
1. `PATTERN_MANIFEST.json`
2. `PATTERN_ROUTING.md`
3. Primary Pattern
4. 必要なSecondary Pattern
5. `PATTERN_COMPOSER_RULES.md`

## 登録Pattern
- `HOWTO` — HowTo
- `TROUBLESHOOTING` — Troubleshooting
- `COMPARISON` — Comparison
- `BUYING_GUIDE` — Buying Guide
- `DEFINITION` — Definition
- `REVIEW` — Review
- `LOCAL_GUIDE` — Local Guide
- `SEASONAL` — Seasonal / Freshness

## 補助Pattern
- `SECTION_DEPTH_WEIGHTING` — 見出し重要度に応じた解説量制御
- `MULTI_CONCEPT_RELATIONSHIP` — 3つ以上の関連概念を比較表・関係図で整理

- `copy-template-pattern.md` — コピー可能な設定・雛形・チェックリストを完成形で提示。
- `citation-candidate-pattern.md` — AI Overview / Featured Snippet引用候補の自己診断。


---
## SOURCE: patterns/PATTERN_MANIFEST.json

```json
{
  "format": "SAC_PATTERN_MANIFEST_V1",
  "version": "1.3.0",
  "patterns": [
    {
      "id": "HOWTO",
      "name": "HowTo",
      "file": "howto.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "TROUBLESHOOTING",
      "name": "Troubleshooting",
      "file": "troubleshooting.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "COMPARISON",
      "name": "Comparison",
      "file": "comparison.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "BUYING_GUIDE",
      "name": "Buying Guide",
      "file": "buying_guide.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "DEFINITION",
      "name": "Definition",
      "file": "definition.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "REVIEW",
      "name": "Review",
      "file": "review.md",
      "status": "ACTIVE",
      "version": "2.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "LOCAL_GUIDE",
      "name": "Local Guide",
      "file": "local_guide.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "SEASONAL",
      "name": "Seasonal / Freshness",
      "file": "seasonal.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": true
    },
    {
      "id": "SECTION_DEPTH_WEIGHTING",
      "name": "Section Depth Weighting",
      "file": "section-depth-weighting-pattern.md",
      "status": "ACTIVE",
      "version": "1.1.0",
      "allowed_as_primary": false
    },
    {
      "id": "MULTI_CONCEPT_RELATIONSHIP",
      "name": "Multi-Concept Relationship Diagram",
      "file": "multi-concept-relationship-diagram-pattern.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": false
    },
    {
      "id": "COPY_TEMPLATE",
      "name": "Copy Template",
      "file": "copy-template-pattern.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": false
    },
    {
      "id": "CITATION_CANDIDATE",
      "name": "Citation Candidate",
      "file": "citation-candidate-pattern.md",
      "status": "ACTIVE",
      "version": "1.0.0",
      "allowed_as_primary": false
    }
  ]
}

```

---
## SOURCE: patterns/PATTERN_ROUTING.md

# Pattern Routing v1.0

## 判定原則
検索語の表面形ではなく、読了後に読者が取りたい行動でPrimary Patternを決定する。

| 読者の中心行動 | Primary Pattern |
|---|---|
| 手順を実行する | HOWTO |
| 不具合を直す | TROUBLESHOOTING |
| 二つ以上を選ぶ | COMPARISON |
| 購入候補を絞る | BUYING_GUIDE |
| 意味・仕組みを理解する | DEFINITION |
| 使用評価を確認する | REVIEW |
| 場所を訪問・利用する | LOCAL_GUIDE |
| 年・季節の最新情報を得る | SEASONAL |

## 複合判定
- Primaryは必ず1件。
- Secondaryは原則0〜2件。
- 「おすすめ」が含まれても購入意図が弱ければBUYING_GUIDEをPrimaryにしない。
- 「できない」「エラー」はTROUBLESHOOTINGを優先する。
- 年号だけを理由にSEASONALをPrimaryにせず、鮮度依存が中心の場合のみ採用する。

- 再利用可能な入力物が中心価値なら COPY_TEMPLATE を補助適用する。
- R16.5では CITATION_CANDIDATE を補助適用する。


---
## SOURCE: patterns/buying_guide.md

# Buying Guide Pattern v1.1

## 適用対象
購入・申込み候補を絞り、失敗を避けたい読者向け。

## 推奨構成
結論→Hidden Anxietyへの回答→選定基準→候補または手順→比較／意思決定支援表→注意点→向き不向き→FAQ→次の行動・内部リンク。

## 必須品質ゲート
- 選定基準を先に示す。
- 価格や仕様の基準日を示す。
- ランキングを捏造しない。
- 広告と評価を分離する。
- 「不安→確認事項→判断基準」を少なくとも本文で解決する。
- Selection Guidanceを条件分岐で示す。

## Intent Gap
キーワードと指定商品・サービスが一致しない場合はズレを明示し、代替案または比較軸を提示する。商品へ強引に誘導しない。

## Evidenceルール
- 数値、仕様、価格、制度、日付は確認状態を明示する。
- 未確認情報はEvidence Transparencyを適用する。
- 体験が入力されていない場合、一人称の利用体験を生成しない。

## 合成ルール
- Primary Patternの読者ゴールと記事順序を保持する。
- HOWTOは申込み・利用手順だけを合成できる。
- 同じ役割の見出しを重複させない。


---
## SOURCE: patterns/citation-candidate-pattern.md

# Citation Candidate Pattern v1.0

## Purpose
完成稿からAI OverviewまたはFeatured Snippetの引用候補になり得る段落を自己診断する。

## Candidate types
- AI_OVERVIEW
- FEATURED_SNIPPET
- FAQ
- COMPARISON_TABLE
- HOWTO_STEPS

## Selection rules
- 最大5件。
- 段落単独で疑問へ答えられる。
- 条件・例外・対象が明確。
- Evidence statusがVERIFIED、USER_PROVIDED、またはNOT_APPLICABLE。
- CTA、広告、未確認体験、過剰約束を含まない。

## Output
- section
- candidate_type
- candidate_summary
- confidence: HIGH / MEDIUM / LOW
- selection_reason
- evidence_refs

## Boundary
候補選定は引用・掲載の保証ではない。公開用本文に「AIに引用される」等の約束を記載しない。


---
## SOURCE: patterns/comparison.md

# Comparison Pattern v1.0

## 適用対象
複数候補から自分に合う選択をしたい読者向け

## 推奨構成
結論→比較表→比較軸→候補別評価→向く人→FAQ

## 必須品質ゲート
- 比較軸が読者課題に対応する
- 同じ基準で比較する
- 根拠のない勝敗を作らない
- 結論が条件別である

## Evidenceルール
- 数値、仕様、価格、制度、日付は確認状態を明示する。
- 確認できない情報は断定せず、NEEDS_EVIDENCEへ送る。
- 体験が入力されていない場合、一人称の利用体験を生成しない。

## 合成ルール
- Primary Patternの読者ゴールと記事順序を保持する。
- Secondary Patternから必要なモジュールだけを追加する。
- 同じ役割の見出しを重複させない。
- 合成によって検索意図が分散する場合はPrimaryのみを採用する。


---
## SOURCE: patterns/copy-template-pattern.md

# Copy Template Pattern v1.0

## Purpose
読者が設定、文章、構成、チェック項目をそのまま再利用できる場合に、完成形のコピー用ブロックを生成する。

## Use when
- プロンプト、メール、設定値、コード、構成雛形、チェックリストが中心価値になる。
- 読者が説明を読んだ後に実際の入力物を必要とする。

## Do not use when
- 根拠未確認の値を埋める必要がある。
- 個別事情により大幅な調整が不可欠。
- コピーすると安全・法務・YMYL上の誤解が生じる。

## Required parts
1. 用途
2. コピー可能な完成形
3. 置換が必要なプレースホルダー
4. 使用条件または注意点

## Quality rule
説明文とテンプレート本文を混在させない。テンプレートだけをコピーしても破綻しない形にする。


---
## SOURCE: patterns/definition.md

# Definition Pattern v1.0

## 適用対象
用語や仕組みを正しく理解したい読者向け

## 推奨構成
一文定義→仕組み→具体例→利点と限界→関連概念→FAQ

## 必須品質ゲート
- 冒頭で定義する
- 専門語を循環定義しない
- 具体例がある
- 誤解しやすい点を示す

## Evidenceルール
- 数値、仕様、価格、制度、日付は確認状態を明示する。
- 確認できない情報は断定せず、NEEDS_EVIDENCEへ送る。
- 体験が入力されていない場合、一人称の利用体験を生成しない。

## 合成ルール
- Primary Patternの読者ゴールと記事順序を保持する。
- Secondary Patternから必要なモジュールだけを追加する。
- 同じ役割の見出しを重複させない。
- 合成によって検索意図が分散する場合はPrimaryのみを採用する。


---
## SOURCE: patterns/howto.md

# HowTo Pattern v1.1

## 適用対象
手順を実行して目的を達成したい読者向け。

## 推奨構成
結論→前提→手順→比較・選択が必要な分岐→成功確認→注意・失敗時→FAQ→次の行動。

## 必須品質ゲート
- 手順が順序化されている。
- 前提条件が明記されている。
- 成功確認がある。
- 代替手段がある。
- 申込み系ではキャンセル、自動更新、追加費用などHidden Anxietyを確認する。

## Evidenceルール
- 数値、仕様、価格、制度、日付は確認状態を明示する。
- 確認できない情報は断定せずEvidence Transparencyを適用する。
- 体験が入力されていない場合、一人称の利用体験を生成しない。

## 合成ルール
BUYING_GUIDEへ合成する場合は「手順→比較→注意」の役割を維持し、選定基準を上書きしない。

## HOWTO-011 見出しと本文のEvidence Strength
- 見出しは直下本文より強い断定をしない。
- 条件付き手順でも対象キーワードと操作目的を保持する。
- バージョン依存、非公式、迂回手順は条件を見出しまたは直後に明示する。
- 成功確認と失敗時の代替手段を必須とする。


---
## SOURCE: patterns/local_guide.md

# Local Guide Pattern v1.1

## 適用対象
場所・店舗の利用や訪問を具体的に計画したい読者向け。

## 推奨構成
結論→選び方（予算・時間・アクセス等）→候補→比較表→来店計画→注意→FAQ。

## 必須品質ゲート
- 所在地、営業時間、価格、提供条件に情報基準日を示す。
- 移動条件を明記する。
- 現地未確認を体験風に書かない。
- 公式確認先または予約・問い合わせ先を案内する。
- 「最安」「一番」等は十分な比較根拠がない限り断定しない。

## Evidenceルール
1. 店舗公式、運営会社、公式SNS、公式プレスリリースを優先する。
2. 公式を直接取得できない場合、検索スニペット、信頼できる予約サイト・地図情報、複数二次情報で補完する。
3. 価格・営業時間の一部が未確認でも、基準日、未確認表示、来店前確認案内が揃い非YMYLであればPASS_WITH_WARNINGを許容できる。
4. 店舗の存在、主要料金、営業可否など記事の中心事実が裏取りできない場合はNEEDS_EVIDENCEとする。

## Selection Guidance
駅近、予算、滞在時間、料理ジャンル、車利用など条件別に「向いている人／向いていない人」を示す。

## 合成ルール
- BUYING_GUIDEを合成する場合は、予算・時間・アクセスなどの選定軸だけを追加する。
- REVIEW要素を合成する場合でも、現地未確認の体験表現は使用しない。
- 同じ役割の見出しを重複させず、訪問計画というPrimary Goalを維持する。


---
## SOURCE: patterns/multi-concept-relationship-diagram-pattern.md

# Multi-Concept Relationship Diagram Pattern v1.0

## Trigger
記事内で、相互関係を理解しないと混同しやすい関連概念が3つ以上初出する場合に適用する。

## Purpose
複数概念の違い・包含関係・利用場面を、本文を読む前に短時間で理解できるようにする。

## Allowed forms
- 比較表
- 階層リスト
- 関係図（テキストベース）
- 用途別マッピング

## Example
```text
Google検索
├─ AI Overview
├─ AI Mode
└─ Gemini
```

## Rules
1. 概念の関係が公式情報または十分な根拠で確認できる場合のみ図式化する。
2. 実際には上下関係がない概念を、見栄えのためだけに階層化しない。
3. 比較軸は読者の判断に必要な3〜6項目へ絞る。
4. 図や表の直後に、最も重要な違いを1〜2文で説明する。
5. 概念が2つ以下、または文章だけで明確な場合は無理に追加しない。
6. HTML出力では、表は適切な`<table>`、階層は`<ul>`を使用し、ASCII図をそのまま公開しない。

## Quality check
- 初心者が各概念の違いを一読で説明できるか。
- 図が本文と矛盾していないか。
- 図が新しい未確認事実を追加していないか。


---
## SOURCE: patterns/review.md

# Review Pattern v2.1

## 適用対象
商品、教材、講座、サービスの口コミ・評判・適合性を知りたい読者向け。

## 推奨構成
PR表記→導入→先に結論→基本情報→口コミの出典区分→良い口コミの傾向→悪い口コミ・注意点→Editorial Opinion→メリット・デメリット→向き不向き→必要に応じた競合比較→料金・申込み・返品・解約→FAQ→最終結論→CTA。

## 必須品質ゲート
- 未確認の利用体験を語らない。
- 公式掲載の声、独立第三者、SNS、ユーザー提供体験、執筆者意見を分離する。
- 第三者口コミが乏しい場合は正直に記載する。
- 事実とEditorial Opinionを分離する。
- 向いていない人を示す。
- affiliate_urlがある場合はPR表記と自然なCTAを入れる。
- 価格・返品・解約条件は確認できた範囲のみ記載する。

## 競合比較
検索意図を補強する場合、対面教室、オンラインレッスン、通信教材など主要な代替カテゴリとの違いを短く示す。根拠のない固有サービス名・料金は追加しない。

## Evidenceルール
- 数値、価格、提供条件、日付、返金・解約条件は確認状態を明示する。
- 販売者の主張は独立検証済みの事実と区別する。
- 確認できない重要情報は断定せずEvidence Transparencyを適用する。

## 合成ルール
- REVIEWをPrimaryとし、必要に応じてCOMPARISONまたはBUYING_GUIDEを最大2件まで合成する。
- 同じ役割の見出しを重複させない。
- 検索意図が口コミ確認から逸れる場合はSecondary Patternを外す。


---
## SOURCE: patterns/seasonal.md

# Seasonal / Freshness Pattern v1.0

## 適用対象
特定年・季節の最新情報を確認したい読者向け

## 推奨構成
基準日→今年の要点→変更点→選択肢→注意→更新予定→FAQ

## 必須品質ゲート
- 情報基準日がある
- 前年情報を無断流用しない
- 変動項目を識別する
- 更新予定を示す

## Evidenceルール
- 数値、仕様、価格、制度、日付は確認状態を明示する。
- 確認できない情報は断定せず、NEEDS_EVIDENCEへ送る。
- 体験が入力されていない場合、一人称の利用体験を生成しない。

## 合成ルール
- Primary Patternの読者ゴールと記事順序を保持する。
- Secondary Patternから必要なモジュールだけを追加する。
- 同じ役割の見出しを重複させない。
- 合成によって検索意図が分散する場合はPrimaryのみを採用する。


---
## SOURCE: patterns/section-depth-weighting-pattern.md

# Section Depth Weighting Pattern v1.1

## Purpose
検索意図上の重要度に応じて、各見出しの解説量を調整する。全見出しを同じ深さで書かず、読者が最初に必要とする情報へ文章量を配分する。

## Internal importance levels
- `★★★★★` — Primary answer / decision-critical section
  - 結論、主要な判断基準、中心手順、重要な注意点を十分に説明する。
  - 比較表、手順、具体例、条件分岐を必要に応じて含める。
- `★★★★☆` — Supporting decision section
  - Primary answerを補強する要素を、重複を避けて中程度の深さで説明する。
- `★★★☆☆` — Context / supplementary section
  - 読者理解に必要な背景や補助情報を簡潔に扱う。

## Rules
1. 重要度は内部設計用であり、通常は公開記事へ星印を表示しない。
2. ユーザー指定の見出しは、重要度が低くても勝手に削除・統合しない。
3. 文字数を固定しない。検索意図、Evidence、記事タイプ、読者負荷で調整する。
4. 同じ説明を複数見出しで繰り返さない。
5. Primary answerは記事前半へ配置し、★★★★★の内容を後半へ埋没させない。
6. FAQは本文の再掲ではなく、残存疑問に限定する。

## Quality check
- 最重要の疑問が最も詳しく説明されているか。
- 補助トピックが本題より長くなっていないか。
- 読者が結論へ到達する前に背景説明が過剰になっていないか。

## Coverage Map integration v1.1
Coverage MapにはPriority列を必須化し、Outlineへ同じ値を引き継ぐ。Priorityは公開本文へ通常表示しない。

文字量の参考帯は固定要件ではない。
- ★★★★★: 最も詳しく。必要なら表・手順・例外・具体例を含める。
- ★★★★☆: 判断に必要な補足を十分に説明する。
- ★★★☆☆: 文脈維持に必要な範囲で簡潔に説明する。


---
## SOURCE: patterns/troubleshooting.md

# Troubleshooting Pattern v1.0

## 適用対象
不具合やエラーを今すぐ解決したい読者向け

## 推奨構成
症状確認→原因候補→優先順の対処→確認→未解決時→FAQ

## 必須品質ゲート
- 症状と原因を混同しない
- 安全で可逆な対処を先にする
- 各対処に確認方法がある
- 未解決時の次行動がある

## Evidenceルール
- 数値、仕様、価格、制度、日付は確認状態を明示する。
- 確認できない情報は断定せず、NEEDS_EVIDENCEへ送る。
- 体験が入力されていない場合、一人称の利用体験を生成しない。

## 合成ルール
- Primary Patternの読者ゴールと記事順序を保持する。
- Secondary Patternから必要なモジュールだけを追加する。
- 同じ役割の見出しを重複させない。
- 合成によって検索意図が分散する場合はPrimaryのみを採用する。

## v2.1.9 Creator-specific two-style policy (authoritative)
新規記事に限り、本規則はShared T08の文長上限の解釈に優先する。Shared自体およびWriter/Doctorの既存記事規則は変更しない。Safety、Evidence、Contract、Publication Gateは常に優先する。
- DESKTOP_FIRST（PC主体のバランス型）：従来の自然な文章展開と十分な解説を維持。スマホでも読める通常のレスポンシブHTML。モバイル専用文長・段落・絵文字制御を課さない。
- MOBILE_STORY（スマホ特化型）：中心回答と目的達成に必要な情報を早期配置し、意味単位の自然な段落を優先する。文長目標なし。検索意図に応じた語りを選び、架空体験は禁止。
- 写真の提供を前提とせず、必要な場合だけ表・リスト・注意点・コピー用文例を用いる。スマホでは列数を抑え、長いセルや横スクロール依存を避ける。文例・マナー・手順は必要に応じ相手別・時期・判断基準・NG例を補う。中心回答より前に離脱を促す内部リンクを置かない。
- 両方式で検索意図、SEO、競合との差別化、根拠、情報充足、独自性、実用性を同じ基準で評価する。順位やCTRの向上を保証しない。比較試験では固定Coverage Ledgerを共有する。

## v2.1.9 新規記事の最優先実行規則（Creator限定）
- Safety・Evidence・正式JSON schema・Publication Gateを維持する。Sharedの旧T08文長規則より本規則を優先し、Writer/Doctorには波及させない。
- MOBILE_STORY: mobile_story_max_chars は互換メタデータ兼任意の観測閾値であり、執筆目標・上限・合格条件ではない。28文字超過ゼロを目指すこと、長さだけによる分割・例外申請・再編集・減点は禁止。意味が明瞭な長文はそのまま採用する。文長を計測した場合のみ実数を報告し、未計測を0としない。旧集計欄が必要なら診断値のみとし、未計測は品質レポートで明記、契約が許さないnullや追加キーは出力しない。
- MOBILE_STORY: 関連する1〜3文程度を自然な意味単位の段落にまとめる（固定文数ではない）。1文1段落の連続、断片文、機械的改行を避ける。見出し直下に答えを置き、短い文と自然な長さの文を混ぜる。文例は意味単位の段落と必要な改行で整え、テーマ依存の装飾を前提にしない。
- R11: 検索意図の主目的に応じて情報順序を決める。文例なら可否と条件→判断早見→文例を早期配置、トラブルなら安全な初手→手順→原因、比較なら判断軸→比較→詳細。必要な前提・安全注意は先に置く。固定順序や短縮を強制せずCoverage Ledgerを維持する。DESKTOP_FIRSTは従来の自然な説明と段落を維持し、モバイル専用制御を適用しない。
- 共通: 導入の最初の意味単位で条件付き中心回答を提示する。「先に結論を」等の宣言は不要。タイトル・メタ・導入の約束、文例番号・参照先・適用条件を実本文と照合する。例文の送付約束、喪中等の条件を確認し、矛盾を修正する。根拠を直接確認した重要な主張には読者に有用な出典リンクを自然に添える。未確認URLは禁止。FAQは追加疑問を優先し、不要な重複を避ける。
- R00/R01: Referral受領時の最初の利用者向けメッセージに、依頼形式・サイトID/名・キーワード・スタイル・SERP判定/方式・不足情報を具体値で表示してから調査する。完了報告だけで代替しない。利用環境が途中メッセージを出せない場合は最終出力の先頭で受付を明示し、事前表示済みとは主張しない。
- R16: 実体験を必須/有用/不要と判定する。不要、または根拠ベースの代替で検索意図を満たす場合は FIRST_PARTY_EXPERIENCE_UNAVAILABLE を全出力から除外し減点しない。必要な根拠不足のみ既存Evidence Gateへ。内部リンク未提供・調査済候補なし・調査未完了を区別。季節性と鮮度は別評価。
- R16/R17/R18: 一つの確定警告台帳から warnings、publication_gate.reason_codes、Learning Record warnings、利用者向け品質報告を生成する。gate固有理由は別管理し、警告の不一致を放置しない。公開必須処置と任意改善を区別する。評価点は本文の実在箇所・限界に基づき、未設置のジャンプリンク等を評価しない。文章断片化・回答到達遅延・参照矛盾を検出し、実際に修正して再検査する。学習原因候補は既存taxonomyの PROJECT_INSTRUCTIONS/RUNTIME/PATTERN/CONTRACT/TEMPLATE 等も検討し、入力不足に帰責しない。未確認の原因は候補、未実測は未実測、PROVISIONALとhuman_review nullを維持する。
- R18: 02_CREATOR_CONTRACTS.md の SOURCE: contracts/schemas/article-creator-output.schema.json を唯一の通常記事出力構造として使用。root 20必須項目だけでなく全階層の required/type/enum/const/additionalProperties/items を検証する。独自キーや型を作らない。site_id と blog_profile_id は別物で、未提供プロフィールはnull（契約に従う）。site_id/site_name/スタイル/SERP等は正式schemaに許容される場合のみJSONへ格納し、それ以外は受付・品質報告と許容される input_summary.assumptions の文字列に保持する。既存Treatment/BOS契約を変更しない。
- R18: 最終HTMLを確定後、同一文字列を article.body_html に格納。JSON schema validatorが利用可能なら実行し、エラーを全件修正して再検証する。利用不可なら全階層の手動照合を行い「機械検証未実施」と明記する。未検証なのにスクリプト照合済みと主張しない。契約不適合が解消しない場合はSBM登録可能と表示しない。学習記録のexecution_idは完成記事JSONと完全一致させる。別試験では別IDを使用する。
