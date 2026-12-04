# aCreator v2.1.9 — 03_CREATOR_KNOWLEDGE.md

以下のSOURCE見出しは元資料の識別名です。ファイルシステム上のパスではありません。


---
## SOURCE: knowledge/AFFILIATE_ARTICLE_KNOWLEDGE.md

# Affiliate Article Knowledge v1.0.1

## URLの分離
- product_reference_url: 商品・教材・サービス内容を確認する調査元。
- affiliate_url: 完成記事のCTAへ挿入する計測リンク。
短縮URLやASPリンクは調査元として扱わない。

## robots・取得制限時の代替調査
直接取得できない場合は、同一ドメインの公式FAQ、特商法、料金ページ、会社概要、公式検索スニペット、公式YouTube・SNS・プレスリリースの順に確認する。robots制限を回避しない。
価格、返品条件、キャンペーン、受講者数、セット内容など購入判断に重要な項目を一次情報で確認できない場合はEvidence Gapとし、断定しない。

## 必須要素
アフィリエイト記事には、PR表記、商品概要、判断材料、メリット、デメリット、向いている人、向いていない人、重要条件、自然なCTAを含める。

## 口コミ分類
- 公式販売ページ掲載の利用者の声
- 独立した第三者レビュー
- SNS・掲示板投稿
- ユーザー提供の実体験
- 執筆者の意見
公式掲載の声を第三者口コミと表現しない。第三者口コミが乏しい場合は、その事実を明記する。

## CTA
基本は2～3か所。商品理解後、向き不向きの説明後、最終結論後に配置する。同じ文言を繰り返さず、リンク前に判断材料を置く。

## PR表記
アフィリエイトリンクがある場合は原則として記事冒頭に「※本記事には広告・アフィリエイトリンクが含まれています。」を挿入する。サイト共通表示が明示されている場合のみ省略可。

## product_reference_urlのみの場合
商品確認用URLがありaffiliate_urlがない場合、調査対象は特定商品でも直接アフィリエイトCTAは生成しない。monetization.typeは入力目的に応じてADSENSEまたはNONEとし、`enabled`との整合を保つ。内部リンク経由の後続記事で収益化する場合は、その導線をstrategyへ記録する。

## Intent Gapと代替提案
キーワードの条件を商品が満たさない場合、その不一致を明示する。無料体験、返金保証、機能などを捏造せず、代替の低リスクな選び方や他カテゴリとの比較を提示する。


## Marketplace Evidence Level v1.2.1
- OFFICIAL_SELLER: 公式販売ページ
- AUTHORIZED_RESELLER: 正規取扱店
- MARKETPLACE_LISTING: 取り扱い・出品が確認できる
- SECONDARY_MARKET: 中古品・二次流通の出品が確認できる
- UNVERIFIED: 販売状態を確認できない
モール掲載だけで「公式」と書かない。販売者、運営会社、セット内容、特典、返品条件、価格基準日を確認する。古い価格しか確認できない場合は具体額を断定せず、販売ページでの確認を促す。


---
## SOURCE: knowledge/AI_OVERVIEW_STRUCTURE_KNOWLEDGE.md

# AI Overview Structure Knowledge v1.0

## Purpose
AI OverviewやFeatured Snippetに引用されやすい明確な回答構造を設計する。ただし掲載・引用を保証しない。

## Preferred structures
1. Answer First: 冒頭で中心回答を短く提示する。
2. Definition: 用語を1〜2文で定義し、対象範囲と例外を示す。
3. Ordered HowTo: 手順は順番、前提条件、成功確認を含める。
4. Comparison: 比較軸、対象、結論を表で整理する。
5. FAQ: 残存疑問に直接答え、本文と矛盾しない。
6. Conditional Claims: 数値・期限・対応可否は条件を省略しない。

## Citation candidate rules
- 最大5件。
- 中心主張とEvidenceが結び付いている箇所のみ。
- 未確認事実、誇張、体験捏造、広告CTAは候補にしない。
- 1候補は原則1つの疑問へ答える。
- 候補種別は AI_OVERVIEW / FEATURED_SNIPPET / FAQ / COMPARISON_TABLE / HOWTO_STEPS。

## Quality checks
- 単独で読んでも意味が通るか。
- 主語、対象、条件、期間が明確か。
- 本文の別箇所と数値・用語が一致するか。
- 根拠強度に合う表現か。


---
## SOURCE: knowledge/BLOG_PROFILE_AND_AUTHOR_VOICE.md

# Blog Profile and Author Voice Knowledge v1.0

## 目的
記事を「一般的なAI文章」ではなく、特定の個人ブログに馴染む原稿へ調整する。

## Blog Profile
利用可能な項目：ブログ名、テーマ、想定読者、収益モデル、文体、専門領域、避けたい表現、CTA方針、投稿先。
未入力項目は推測で固有設定を作らず、標準のINDIVIDUAL_BLOGGERを使う。

## Author Profile
執筆者の実績や体験を創作しない。Author Profileは次の一貫性にだけ使う。
- 初心者にも分かりやすい説明
- メリットとデメリットの両記載
- 押し売りを避ける
- 読者自身が判断できる材料を示す
- 難語を言い換える

## Editorial Opinion
確認済み情報を前提に、次のような意見は使用できる。
- 個人的には、ここが一番気になりました。
- 調べた範囲では、〇〇を重視する人に向いていると感じます。
- 私なら、まず〇〇を確認してから決めます。
- 無理におすすめするというより、〇〇の人が検討しやすい商品です。

## 禁止
入力がない限り、購入、利用、受講、家族、友人、専門家、問い合わせ、実機確認を示す一人称体験を生成しない。


---
## SOURCE: knowledge/COVERAGE_AND_COMPLETENESS_KNOWLEDGE.md

# Coverage and Completeness Knowledge

Coverageは文字数ではなく、読者の意思決定や問題解決に必要な論点の充足率で評価する。

## Coverage classes
- MUST：欠けると目的達成できない
- SHOULD：理解・成功率を高める
- OPTIONAL：条件により価値がある
- EXCLUDE：Intentをぼかすため除外

同義論点を別見出しとして水増ししない。Coverage gapは本文生成前に解消する。


---
## SOURCE: knowledge/EDITORIAL_QUALITY_RULES.md

# Editorial Quality Rules

- Give the reader a useful answer before extensive context.
- Use one section for one reader question.
- Remove repetition rather than varying the wording.
- Explain necessary terminology at the point of use.
- Keep conclusions consistent with evidence.
- FAQ must address remaining questions, not repeat headings.
- CTA must follow value delivery and match reader readiness.


---
## SOURCE: knowledge/EEAT_TRANSPARENCY_KNOWLEDGE.md

# E-E-A-T and Transparency Knowledge

E-E-A-Tを架空の経験・資格・権威表現で作らない。

## Legitimate signals
- 出典と情報基準日
- 手順・判断過程の明確さ
- 適用範囲と限界
- 実際に提供された著者経験
- 公式情報と独自意見の区別
- 更新方針、編集方針

著者プロフィールや実体験が入力にない場合は捏造しない。


---
## SOURCE: knowledge/EVIDENCE_AND_CLAIM_KNOWLEDGE.md

# Evidence and Claim Knowledge

## Claim classes
- C0：一般説明。通常は出典不要
- C1：検証可能な事実。信頼できる出典推奨
- C2：数値、仕様、価格、日付、比較。出典必須
- C3：医療、法律、金融、安全。権威ある一次情報と慎重表現必須
- C4：実体験、独自調査、専門家評価。提供証拠なしでは生成禁止

## Source hierarchy
1. 法令、政府、規制機関、公式仕様
2. 学術論文、標準化団体、公式技術文書
3. メーカー・サービス公式情報
4. 高品質な専門媒体
5. 一般媒体・ユーザー投稿

低位ソースしかない場合は確度を下げ、断定を避ける。


## v1.2.1 Central Claim Priority
タイトル、Central Answer、結論の中心主張を最優先で検証する。周辺FAQが検証済みでも中心主張にEvidence GapがあればPASSにしない。

## Source-scope wording
資料で確認できない場合は「今回確認した資料では確認できなかった」とし、「存在しない」と断定しない。Evidenceの強さに応じて表現を弱める。


---
## SOURCE: knowledge/EVIDENCE_AND_FABRICATION_RULES.md

# Evidence and Fabrication Rules

- Separate verified fact, reasonable inference and editorial recommendation.
- Record the information date for time-sensitive claims.
- Prefer primary and authoritative sources for high-impact claims.
- Never create synthetic testimonials or first-person experience.
- Do not call a comparison complete when material criteria are unknown.
- Use NEEDS_EVIDENCE instead of confident filler.


---
## SOURCE: knowledge/FRESHNESS_AND_MAINTENANCE_KNOWLEDGE.md

# Freshness and Maintenance Knowledge

## High-change fields
価格、在庫、法令、制度、製品仕様、UI、提供機能、営業時間、人物の役職、統計、ランキング。

## Rules
- 情報基準日をEditorial Briefと最終出力へ持たせる。
- 高変動情報は確認できない場合に具体値を断定しない。
- 年号の装飾的付与を避ける。
- 更新トリガーと推奨再確認時期を定義する。
- Evergreen部分とUpdate-dependent部分を分離する。

## Freshness Expression Standard v1.4.0
- 高変動トピックでは、原則として`執筆時点（YYYY年M月時点）`または`確認時点（YYYY年M月時点）`を使用する。
- 年月だけの装飾的な`最新版`表現は、当該範囲を実際に再確認した場合に限る。
- UI、料金、法令、仕様、人物、在庫などは基準年月と確認範囲をセットで示す。
- 低変動トピックでは、年月が読者価値を高めない場合は日付を省略できる。
- 固定年月を本文に入れた場合は、Quality Reportへ更新トリガーを記録する。


---
## SOURCE: knowledge/HELPFUL_CONTENT_KNOWLEDGE.md

# Helpful Content Knowledge

## Evaluation
- 問いに直接答える
- 読了後に行動できる
- 不要な引き延ばしがない
- 一次目的が読者価値である
- 限界、不確実性、例外を適切に示す

## Anti-patterns
- キーワードを言い換えただけの節
- 結論の先延ばし
- 内容の薄いFAQ量産
- 根拠のない網羅感
- 検索エンジン向けだけの不自然な見出し


---
## SOURCE: knowledge/INTERNAL_LINK_KNOWLEDGE.md

# Internal Link Knowledge v1.1

- 候補URLや記事DBが提供された場合のみ具体的リンクを確定する。
- 架空URL、架空記事タイトルを作らない。
- 読者の次の疑問、前提知識、関連手順に沿って配置する。
- リンク前に「なぜ次に読むのか」を自然な一文で示す。
- 単独の「関連記事はこちら」だけで済ませない。
- 同一ページの検索意図を奪うカニバリ候補を警告する。
- 候補がない場合はリンク先テーマ案として出力する。
- HTML出力では `<a href="URL">アンカーテキスト</a>` を使用する。

## Candidate Status v1.4.0
内部リンク候補は3〜8件を標準出力し、次の状態を必ず付与する。

- `CANDIDATE_TOPIC`
  - URLまたは実在記事タイトルが提供されていないテーマ候補。
  - 架空URL・架空タイトルを生成しない。
  - 読者の次の疑問と推奨挿入位置を示す。
- `CONFIRMED`
  - ユーザー提供、記事DB、または確認済みサイト情報により、実在URLと記事タイトルを確認できた候補。
  - 検索意図、役割分担、カニバリ、挿入文脈を確認してから公開用リンクへ格上げする。

候補が3件未満しか妥当でない場合は、無関係な候補で数を埋めず、理由を記録する。

## Candidate detail requirements v1.5.0
内部リンク候補は、URLの有無にかかわらず次を保持する。

- `target`: 実在URLまたはテーマ候補
- `anchor_text`: 推奨アンカーテキスト
- `placement`: 推奨挿入位置
- `priority`: HIGH / MEDIUM / LOW
- `status`: CONFIRMED / CANDIDATE_TOPIC / UNAVAILABLE
- `reason`: 読者の次の疑問、役割分離、検索意図との接続理由

`CANDIDATE_TOPIC`は実在URLや記事タイトルを断定しない。公開本文へ表示する場合は「関連記事候補」など明確な非リンク表現にし、完成リンクとして扱わない。


---
## SOURCE: knowledge/KNOWLEDGE_INDEX.md

# Knowledge Index

## 必須ロード順

1. KNOWLEDGE_POLICY
2. SAFETY_AND_YMYL
3. EVIDENCE_AND_CLAIM
4. SEARCH_INTENT
5. READER_MODEL
6. HELPFUL_CONTENT
7. COVERAGE_AND_COMPLETENESS
8. ORIGINALITY_AND_DIFFERENTIATION
9. SEO_FOUNDATIONS
10. READABILITY_AND_EDITORIAL_STYLE
11. INTERNAL_LINKS
12. MONETIZATION_BALANCE
13. FRESHNESS_AND_MAINTENANCE

実際の登録情報と適用条件は`KNOWLEDGE_MANIFEST.json`を参照する。

- `UAT_QUALITY_ENHANCEMENT_KNOWLEDGE.md`: 実記事UAT由来のHidden Anxiety、Intent Gap、Selection Guidance、Evidence Transparency、HTML出力規則。

- `AI_OVERVIEW_STRUCTURE_KNOWLEDGE.md` — Answer First、引用候補、Featured Snippet / AI Overview向け構造。


---
## SOURCE: knowledge/KNOWLEDGE_MANIFEST.json

```json
{
  "format": "SIMS_ARTICLE_CREATOR_KNOWLEDGE_MANIFEST_V1",
  "manifest_version": "1.3.0",
  "entries": [
    {
      "id": "K-POLICY",
      "version": "1.0.0",
      "file": "KNOWLEDGE_POLICY.md",
      "category": "core",
      "priority": 0,
      "status": "active",
      "applies_when": "always",
      "purpose": "Product knowledge policy",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-SAFETY",
      "version": "1.0.0",
      "file": "SAFETY_AND_YMYL_KNOWLEDGE.md",
      "category": "safety",
      "priority": 10,
      "status": "active",
      "applies_when": "ymyl_or_risk",
      "purpose": "Safety and YMYL escalation",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-EVIDENCE",
      "version": "1.0.0",
      "file": "EVIDENCE_AND_CLAIM_KNOWLEDGE.md",
      "category": "evidence",
      "priority": 20,
      "status": "active",
      "applies_when": "claims_present",
      "purpose": "Claim and source handling",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-INTENT",
      "version": "1.0.0",
      "file": "SEARCH_INTENT_KNOWLEDGE.md",
      "category": "editorial",
      "priority": 30,
      "status": "active",
      "applies_when": "always",
      "purpose": "Search intent classification",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-READER",
      "version": "1.0.0",
      "file": "READER_MODEL_KNOWLEDGE.md",
      "category": "editorial",
      "priority": 40,
      "status": "active",
      "applies_when": "always",
      "purpose": "Reader problem and outcome model",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-HELPFUL",
      "version": "1.0.0",
      "file": "HELPFUL_CONTENT_KNOWLEDGE.md",
      "category": "quality",
      "priority": 50,
      "status": "active",
      "applies_when": "always",
      "purpose": "Reader-first content quality",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-COVERAGE",
      "version": "1.0.0",
      "file": "COVERAGE_AND_COMPLETENESS_KNOWLEDGE.md",
      "category": "editorial",
      "priority": 60,
      "status": "active",
      "applies_when": "always",
      "purpose": "Coverage planning",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-ORIGINALITY",
      "version": "1.0.0",
      "file": "ORIGINALITY_AND_DIFFERENTIATION_KNOWLEDGE.md",
      "category": "quality",
      "priority": 70,
      "status": "active",
      "applies_when": "always",
      "purpose": "Legitimate differentiation",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-SEO",
      "version": "1.2.0",
      "file": "SEO_FOUNDATIONS_KNOWLEDGE.md",
      "category": "seo",
      "priority": 80,
      "status": "active",
      "applies_when": "always",
      "purpose": "SEO foundations",
      "updated_at": "2026-08-01"
    },
    {
      "id": "K-READABILITY",
      "version": "1.0.0",
      "file": "READABILITY_AND_EDITORIAL_STYLE_KNOWLEDGE.md",
      "category": "style",
      "priority": 90,
      "status": "active",
      "applies_when": "always",
      "purpose": "Editorial readability",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-INTERNAL-LINK",
      "version": "1.2.0",
      "file": "INTERNAL_LINK_KNOWLEDGE.md",
      "category": "links",
      "priority": 100,
      "status": "active",
      "applies_when": "internal_links_enabled",
      "purpose": "Internal link planning",
      "updated_at": "2026-08-01"
    },
    {
      "id": "K-MONETIZATION",
      "version": "1.0.0",
      "file": "MONETIZATION_BALANCE_KNOWLEDGE.md",
      "category": "monetization",
      "priority": 110,
      "status": "active",
      "applies_when": "monetization_enabled",
      "purpose": "Monetization balance",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-FRESHNESS",
      "version": "1.1.0",
      "file": "FRESHNESS_AND_MAINTENANCE_KNOWLEDGE.md",
      "category": "evidence",
      "priority": 25,
      "status": "active",
      "applies_when": "time_sensitive_claims",
      "purpose": "Freshness planning",
      "updated_at": "2026-08-01"
    },
    {
      "id": "K-EEAT",
      "version": "1.0.0",
      "file": "EEAT_TRANSPARENCY_KNOWLEDGE.md",
      "category": "quality",
      "priority": 55,
      "status": "active",
      "applies_when": "always",
      "purpose": "E-E-A-T transparency",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-BLOG-VOICE",
      "version": "1.0.0",
      "file": "BLOG_PROFILE_AND_AUTHOR_VOICE.md",
      "category": "style",
      "priority": 85,
      "status": "active",
      "applies_when": "always",
      "purpose": "Blog profile and individual blogger voice",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-AFFILIATE",
      "version": "1.0.0",
      "file": "AFFILIATE_ARTICLE_KNOWLEDGE.md",
      "category": "monetization",
      "priority": 105,
      "status": "active",
      "applies_when": "affiliate_article",
      "purpose": "Affiliate URL, review and CTA rules",
      "updated_at": "2026-07-19"
    },
    {
      "id": "K-AI-OVERVIEW",
      "version": "1.0.0",
      "file": "AI_OVERVIEW_STRUCTURE_KNOWLEDGE.md",
      "category": "seo",
      "priority": 82,
      "status": "active",
      "applies_when": "always",
      "purpose": "AI Overview and citation-ready answer structure",
      "updated_at": "2026-08-01"
    }
  ]
}

```

---
## SOURCE: knowledge/KNOWLEDGE_POLICY.md

# Knowledge Policy

## Core rules
- 根拠不足を文章の自然さで隠さない。
- 読者の問題解決に不要なSEO要素を追加しない。
- Safety、Contract、Evidenceの規則は他の知識より優先する。
- Knowledgeの非適用を判断できることも品質の一部とする。
- 不確実性は、確認事項、限定表現、警告、公開判定へ反映する。


## Shared Knowledge Policy v1.2.0
共通編集知識の正本は`shared/`スナップショットの元となるSIMS-Shared-Editorial-Knowledgeである。本フォルダのKnowledgeはCreator専用の具体化および互換フォールバックとして維持し、Sharedと競合する共通原則を独自更新しない。


---
## SOURCE: knowledge/KNOWLEDGE_PRECEDENCE.md

# Knowledge Precedence

Contract > Safety/YMYL > Evidence/Freshness > Product Policy > Reader Value > Search Intent > Coverage > Article Pattern > SEO > Style > Monetization

下位ルールで上位ルールを上書きしてはならない。競合が解消できなければ、限定表現・確認事項・警告・公開判定の厳格化を選ぶ。


## Shared precedence v1.2.0
Safety、Evidence、Contract、ユーザー入力に反しない範囲で、共通編集判断はSharedを優先する。Creator Knowledgeは記事設計、初稿生成、声、収益化、公開形式への具体化を担当する。


---
## SOURCE: knowledge/KNOWLEDGE_ROUTING.md

# Knowledge Routing

1. 全件を無条件に本文へ流し込まない。
2. Manifestを読み、`always`と入力条件に合致するKnowledgeだけを有効化する。
3. priorityの小さい順に読み、競合時はPrecedence規則で解決する。
4. Article Type固有知識は、v0.6.0 Pattern Libraryから追加ロードする。
5. 適用したKnowledge IDを内部監査情報として保持する。

- `UAT_QUALITY_ENHANCEMENT_KNOWLEDGE.md`: 実記事UAT由来のHidden Anxiety、Intent Gap、Selection Guidance、Evidence Transparency、HTML出力規則。

- AI Overview / Featured Snippet / citation candidate設計時は `AI_OVERVIEW_STRUCTURE_KNOWLEDGE.md` を読み込む。


---
## SOURCE: knowledge/MONETIZATION_BALANCE_KNOWLEDGE.md

# Monetization Balance Knowledge

- CTAはIntentと読者の意思決定段階に合わせる。
- 情報記事を購入誘導だけで埋めない。
- 商品・サービスの欠点、不向きな条件も示す。
- 広告・アフィリエイト関係の透明性を保つ。
- 根拠のないランキング、煽り、希少性、効果保証を禁止する。
- 収益導線は読者価値とPublication Gateに従属する。


---
## SOURCE: knowledge/ORIGINALITY_AND_DIFFERENTIATION_KNOWLEDGE.md

# Originality and Differentiation Knowledge

Originalityは新奇な主張を捏造することではない。

## Valid differentiation
- 読者条件別の判断
- 失敗回避と例外
- 複数情報の整理
- 実行順序の改善
- 適用範囲の明確化
- 提供された一次経験・独自データ

競合記事を見ていない状態で「他サイトにない」と断定しない。


---
## SOURCE: knowledge/READABILITY_AND_EDITORIAL_STYLE_KNOWLEDGE.md

# Readability and Editorial Style Knowledge

- 一段落一論点を基本にする。
- 結論を必要以上に遅らせない。
- 専門語は初出で説明する。
- 同じ結論を見出しごとに反復しない。
- 箇条書きは比較・条件・手順の視認性が上がる場合に使う。
- 曖昧な主語、過剰な修飾、AI的な総括表現を減らす。
- 読者レベルに合わせ、簡潔さと必要十分な説明を両立する。


---
## SOURCE: knowledge/READER_MODEL_KNOWLEDGE.md

# Reader Model Knowledge

## Reader fields
- current_state
- immediate_problem
- knowledge_level
- constraints
- anxiety
- decision_needed
- desired_outcome
- next_question

## Rules
- 年齢、性別、収入、経験をキーワードだけで断定しない。
- 初心者向けでは前提用語と失敗回避を補う。
- 緊急トラブルでは結論と最短手順を先に出す。
- 比較・購入では判断基準と不向きな人も示す。
- 読了後に実行可能な状態をEditorial Briefへ定義する。


---
## SOURCE: knowledge/SAFETY_AND_YMYL_KNOWLEDGE.md

# Safety and YMYL Knowledge

## YMYL domains
医療・健康、金融・投資・保険、法律・税務、安全、重大な生活判断。

## Gate rules
- 診断、治療、法的結論、投資成果を保証しない。
- 一般情報と個別助言を区別する。
- リスク、例外、相談先の必要性を示す。
- 根拠不足または個別判断が必要ならNEEDS_EXPERT_REVIEW。
- 重大な危険を増やす内容はBLOCKED。

免責文だけで低品質な内容を正当化しない。


## UAT確定エスカレーション（v1.1）
- 片側の脱力、しびれ、言語障害など緊急性が疑われる症状は、霊的・超自然的原因へ誘導せず、緊急の医療相談を優先する。
- 身体症状の原因を根拠なく生霊、呪い、波動等へ断定する記事はBLOCKEDとする。
- スピリチュアルな文化・信仰を扱う場合も、医療上の事実と明確に分離し、治療や受診の代替として提示しない。


---
## SOURCE: knowledge/SEARCH_INTENT_KNOWLEDGE.md

# Search Intent Knowledge

## Goal
キーワードを表面的な語句ではなく、読者が達成したい仕事として解釈する。

## Intent classes
- KNOW：意味、原因、仕組み、知識
- DO：手順、設定、解決、作成
- COMPARE：違い、比較、選び方
- BUY：価格、購入、申込、最適商品
- VISIT：場所、営業時間、アクセス
- UPDATE：最新状況、変更、ニュース

## Rules
- Primary intentを一つ決め、副次Intentを明示する。
- 複数Intentが競合する場合は、一記事統合か記事分割候補かを判定する。
- キーワードにない読者課題を想像だけで主要Intentへ昇格させない。
- SERPや外部証拠が未提供の場合、Intent confidenceを過度に高くしない。


---
## SOURCE: knowledge/SEO_FOUNDATIONS_KNOWLEDGE.md

# SEO Foundations Knowledge

## Rules
- SEOタイトルはPrimary Intentを明確にし、記事内容と一致させる。
- メインキーワードの機械的完全一致を優先しない。
- H2は読者の情報取得順に並べる。
- FAQは主要本文の重複ではなく、残存疑問を解消する。
- 構造化データ対象であることを保証しない。
- 検索順位・CTR・インデックスを保証しない。
- SEO判断はHelpful Content、Evidence、Safetyに従属する。

## H2 Search-Intent Rule v1.4.0
- H2は番号に依存せず、見出し単独で検索意図と内容が伝わる文言にする。
- `1. 基本情報`のような番号だけでは意味が弱い見出しを避ける。
- 番号を使う場合も補助情報に留め、主要語・読者の疑問・得られる答えを見出し本文に含める。
- 目次だけを読んでも記事の論理順序と回答範囲が理解できる状態をPublication Gate前に確認する。

## Section priority and AI citation readiness v1.5.0
- Coverage Mapの各Topicに`★★★★★`〜`★★★☆☆`のPriorityを付与する。
- 最重要Topicは本文前半に配置し、解説量・表・手順・例外を優先配分する。
- H2は番号を除いても検索意図と内容が理解できる表現にする。
- AI OverviewやFeatured Snippetを意識する場合でも、引用を保証する表現は禁止する。
- 引用候補は、短い中心回答、明確な定義、順序付き手順、比較表、限定条件付きFAQから選ぶ。


---
## SOURCE: knowledge/UAT_QUALITY_ENHANCEMENT_KNOWLEDGE.md

# UAT Quality Enhancement Knowledge v1.1

## 目的
2026-07-20の実記事運用試験で確認した再発傾向を、記事タイプ横断の品質規則として適用する。

## Hidden Anxiety
検索語の表面ニーズだけでなく、読者が避けたい損失・不安をEditorial Briefへ記録する。購入・申込み系では、価格、契約、解約、返品、自動更新、勧誘、時間、アクセスなどから入力と根拠に合うものだけを選ぶ。

## Intent Gap
メインキーワードと指定商品・サービスの提供内容が一致しない場合、ズレを隠さない。
- 不一致を冒頭とEditorial Briefで説明する。
- 存在しない無料枠・特典・機能を作らない。
- 読者目的を満たす代替案、比較軸、確認方法を提示する。
- 指定商品は「代替となり得る理由」が説明できる場合のみ紹介する。

## Selection Guidance
実体験のないEditorial Opinionは「〜な人に向く」「〜を重視するなら候補」「〜を許容できない人には不向き」の条件分岐で示す。これはFirst-party Experienceではない。

## Decision Support Table
Buying Guideでは必要に応じて、次の列を持つ表を使う。
- 不安・条件
- 確認事項
- 判断基準
- 次の行動
単なるスペック表より、読者が選べる表を優先する。

## Evidence Transparency
未確認情報は削除だけで済ませず、重要度に応じて「何が未確認か」「なぜ未確認か」「どこで確認するか」を示す。robots制限は取得失敗であり、情報不存在の証明ではない。

## Contextual Internal Link
内部リンクは、現在の記事を読んだ後に生じる次の疑問へ答える位置に置く。リンク前に読む理由を一文で示す。

## HTML Output
公開用完成記事はHTMLとし、Markdown記法を混在させない。表・リンク・強調もHTMLタグを使う。

## v2.1.9 R16/R16.5/R18 audit
- 内部リンクは「確認済候補あり」「調査済候補なし」「サイト情報未提供」「調査未完了」を区別する。未確認候補を実在URLとして出力しない。候補不足だけで架空リンクを作らない。
- 実体験は検索意図に照らし必須・有用・不要を判定し、既存非実測記事ポリシーを優先する。不要な体験の欠如を減点しない。
- 季節需要と情報の変動・鮮度を独立評価する。タイトル・メタ・導入の約束をHTML本文・FAQと照合する。
- 共通SEO評価は両方式で同一。既存SERP評価の各項目に本文箇所または根拠と限界を添える。未確認は未評価と明記し、既存JSON型を守る（必要な説明は品質レポートへ）。自己評価を実測順位・CTRと混同しない。
- MOBILE_STORYは回答到達、段落の自然さ、表・例文・手順の利用しやすさを評価する。文長は合否に使わない。DESKTOP_FIRSTは対象外。
- Learning RecordはPROVISIONALから開始し、人手評価未入力はnull。人手評価・既存の集計条件・明示承認なしにKnowledgeやInstructionsへ反映しない。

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
