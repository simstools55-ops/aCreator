# aCreator v2.1.9 — 05_CREATOR_TEMPLATES.md

## v2.1.9 現行新規記事の必須監査（旧記述に優先）
- 通常新規記事のroot固定値は format=SIMS_ARTICLE_CREATOR_V1、contract_version: "1.4.0"、product_version: "2.1.9"、shared_version: "3.6.5"。Learning Recordは1.2.0。schemaの互換用patternに適合するだけでは合格ではない。R18で固定値を個別照合し、誤りを修正して再検証する。旧データ・Treatment契約には遡及適用しない。
- 正式schemaを実ファイルとして取得できる場合のみ直接機械検証する。取得不能なら手動照合と未実施理由を明示し、納品JSONを改変せず外部検証へ渡す。転記schemaの検証を正式検証としない。Repositoryの tests/validate_release_outputs.py は外部検証用であり、Claude内で実行できるとは仮定しない。契約不適合は登録前に修正する。
- NO_RELEVANT_CANDIDATESは提供された登録情報に候補がない意味に限定する。サイト全体の重複不存在を断定しない。SERP推定は依頼元の評価として保持し、順位実測と混同しない。収益化方式未指定なら仮定を明記し、AdSenseではaffiliate URL欠如を不足・警告にしない。
- R11/R16: 比較の中心軸を各候補に共通適用し、不明は不明と表示する。料金は地域・通貨・課金単位・請求周期・確認日を確認し、未確定条件は数値の直近に表示する。例文数・分類・文字数別・手順数などの約束を実物と照合し、未充足なら補完または明示的に範囲を調整する。MOBILE_STORYでは中心成果物を早期配置し、短文化のため情報を削らない。DESKTOP_FIRSTの自然な文章を維持する。
- R10/R15: 公式資料でも対象製品・OS・版・地域・時期・適用条件が異なれば一般化しない。古い統計は調査時期を併記。慣習は法的・絶対的義務と区別する。重要な根拠未確認は限定表現だけで解消扱いにせず、代替根拠を探し、未解決なら削除または保留。主要主張の近傍に確認済み出典を置く。季節性と事実鮮度を分離する。
- R16/R17: 危険度の高い操作は適用条件・中止条件・代替策を操作前に示す。重大な健康症状は緊急対応を明示し、安全保証を避ける。未提供の体験を「著者は経験していない」と断定しない。PR表記は実際の広告関係・リンク状態に合わせ、未挿入の広告を含むと断定しない。挿入後に必要な表示を確認する。
- 警告台帳を一元化し、冒頭・品質報告・JSON・Learningのコードと件数を照合する。INFOとWARNINGの件数を分け、publication_gate.reason_codesは公開判定の理由に限定する。正式機械検証未実施は検証状態として明示し、記事の事実品質と混同しない。LearningはPROVISIONAL、人手評価null、正式taxonomyのみ、観察候補を自動適用しない。


以下のSOURCE見出しは元資料の識別名です。ファイルシステム上のパスではありません。


---
## SOURCE: templates/AFFILIATE_INPUT_TEMPLATE.md

# Affiliate Article Input Template

メインキーワード：
商品・サービス確認用URL：
アフィリエイトリンク：
サイト名：
想定読者：
執筆者の実体験：
内部リンク候補：
希望文字数：
投稿先：WordPress／はてなブログ


---
## SOURCE: templates/ARTICLE_LEARNING_RECORD_TEMPLATE.json

```json
{
  "format": "SIMS_ARTICLE_LEARNING_RECORD_V1",
  "record_version": "1.2.0",
  "record_status": "PROVISIONAL",
  "record_id": "",
  "execution_id": "",
  "article_id": "",
  "generated_at": "",
  "article_context": {
    "main_keyword": "",
    "article_type": "",
    "monetization": "",
    "platform": "",
    "blog_profile_id": null
  },
  "system_evaluation": {
    "publication_status": "",
    "overall_score": 0,
    "warnings": [],
    "successful_elements": [],
    "suspected_defects": [],
    "predicted_citation_sections": []
  },
  "human_review": {
    "publish_ready": null,
    "published": null,
    "manual_edit_minutes": null,
    "edit_level": null,
    "edited_components": null,
    "dimension_scores": {
      "seo_quality": null,
      "blogger_voice": null,
      "reader_satisfaction": null,
      "factual_reliability": null,
      "monetization_quality": null,
      "publish_workability": null
    },
    "reviewer_notes": null,
    "citation_observations": null
  },
  "diagnosis": {
    "confirmed_defects": [],
    "root_cause_candidates": [],
    "recommended_changes": [],
    "asset_change_candidates": []
  }
}

```

---
## SOURCE: templates/ARTICLE_LEARNING_REPORT_TEMPLATE.json

```json
{
  "format": "SIMS_ARTICLE_LEARNING_REPORT_V1",
  "report_version": "1.1.0",
  "batch_id": "",
  "generated_at": "",
  "batch_size": 10,
  "source_record_ids": [],
  "metrics": {
    "publish_ready_rate": null,
    "published_rate": null,
    "average_manual_edit_minutes": null,
    "median_manual_edit_minutes": null,
    "average_human_score": null,
    "edit_level_counts": {},
    "article_type_counts": {},
    "root_cause_counts": {}
  },
  "article_history": [],
  "recurring_defects": [],
  "successful_patterns": [],
  "asset_ranking": [],
  "change_candidates": [],
  "next_uat_focus": [],
  "release_assessment": {
    "recommendation": "CONTINUE_UAT",
    "critical_defects": 0,
    "major_defects": 0,
    "minor_defects": 0,
    "publish_ready_rate": null,
    "average_manual_edit_minutes": null,
    "average_human_score": null,
    "passed_criteria": [],
    "failed_criteria": [],
    "rationale": ""
  },
  "citation_prediction_summary": {
    "candidate_count": 0,
    "observed_results": []
  }
}

```

---
## SOURCE: templates/ARTICLE_OUTPUT_TEMPLATE.md

# aCreator 出力テンプレート v1.2

## 1. 実行サマリー
## 2. 入力解釈・不足情報
## 3. Editorial Brief
## 4. 記事情報
- SEOタイトル
- H1タイトル
- メタディスクリプション
- パーマリンク候補
- カテゴリ候補
- タグ候補

## 5. コピー用完成記事（HTML）
PR表記からまとめ・CTAまでを単独の `html` コードブロックとして出力する。H1は記事情報として別出力し、本文HTMLは原則として導入の`<p>`から開始する。

## 6. 品質検査・公開判定
## 7. SIMS_ARTICLE_CREATOR_V1 JSON
## 8. SIMS_ARTICLE_LEARNING_RECORD_V1 JSON

完成記事の途中へEvidence、分析、JSONを混ぜない。JSONの`article.body_html`には省略なしのHTML全文を格納する。

## v1.5.0 optional copy-ready block
再利用価値がある場合のみ、本文内へ「コピー用テンプレート」または「まずここだけ」ブロックを配置する。URL未確認の内部リンク候補は完成リンクとして本文へ挿入しない。


---
## SOURCE: templates/AUTHOR_PROFILE_TEMPLATE.md

# Author Profile Template

読者への向き合い方：
説明レベル：BEGINNER／INTERMEDIATE／ADVANCED／MIXED
メリット・デメリット方針：
押し売り回避方針：
使用可能な実体験：
使用禁止の体験表現：


---
## SOURCE: templates/BLOG_PROFILE_TEMPLATE.md

# Blog Profile Template

サイト名：
サイトテーマ：
想定読者：
基本文体：親しみやすい／論理的／専門的／その他
収益モデル：ADSENSE／AFFILIATE／HYBRID
投稿先：WORDPRESS／HATENA／OTHER
避けたい表現：
CTA方針：


---
## SOURCE: templates/COVERAGE_MAP_TEMPLATE.md

# Coverage Map

| Topic | Priority | Class | Reader need | Evidence class | Planned section | Rationale |
|---|---|---|---|---|---|---|


---
## SOURCE: templates/EDITORIAL_BRIEF_TEMPLATE.md

# Editorial Brief

- Main Keyword:
- Supporting Keywords:
- Primary Intent:
- Secondary Intents:
- Reader Situation:
- Explicit Problem:
- Latent Needs:
- Desired Outcome:
- Article Type:
- Article Goal:
- Central Answer:
- Mandatory Topics:
- Excluded Topics:
- Original Value:
- Evidence Requirements:
- Freshness Requirements:
- Monetization Policy:
- Risks and Missing Information:


---
## SOURCE: templates/ENGINE_OUTPUT_TEMPLATE.md

# Engine Output

- engine:
- status:
- inputs_used:
- outputs:
- warnings:
- blocking_issues:
- assumptions:
- return_to_stage:

## v1.5.0 structured additions
- Coverage Map Priority
- Detailed internal link candidate fields
- SERP Self-Review ratings and reasons
- Citation candidates


---
## SOURCE: templates/EVIDENCE_PLAN_TEMPLATE.md

# Evidence Plan

| Claim | Class | Required source type | Freshness | Status | Action |
|---|---|---|---|---|---|


---
## SOURCE: templates/QUALITY_REPORT_TEMPLATE.md

# Quality Report

| Dimension | Score | Status | Finding | Required action |
|---|---:|---|---|---|

## SERP Self-Review

| Check | Rating (1-5) | Reason | Return stage |
|---|---:|---|---|
| Search intent | | | |
| CTR competitiveness | | | |
| Title competitiveness | | | |
| H2 competitiveness | | | |
| Featured Snippet readiness | | | |
| AI Overview readiness | | | |

## Citation candidates

| Section | Candidate type | Confidence | Selection reason | Evidence refs |
|---|---|---|---|---|

## Publication decision

- Status:
- Blocking reasons:
- Warnings:
- Expert review required:


---
## SOURCE: templates/READER_JOURNEY_TEMPLATE.md

# Reader Journey

- Entry state:
- Immediate question:
- Hidden anxiety:
- Decision barrier:
- Desired outcome:
- Next question:
- Recommended next action:
- Internal link opportunity:


---
## SOURCE: templates/UAT_HUMAN_FEEDBACK_TEMPLATE.md

# Article UAT Human Feedback

- Record ID:
- 公開可能: はい / いいえ
- 実際に公開した: はい / いいえ
- 手直し時間（分）:
- 修正レベル: NONE / MINOR / MODERATE / MAJOR / REWRITE
- 修正した箇所: タイトル / メタ / 導入 / 見出し / 本文 / 表 / FAQ / CTA / リンク / 書式 / 事実確認 / その他
- 良かった点:
- 問題点:
- 備考:

## SBM Referral receipt (R00/R01)
`SIMS_CREATOR_REFERRAL_V1` を通常の新記事作成依頼として認識する。Treatmentとは区別し、既存Treatment契約を変更しない。入力にある site_id、site_name、キーワード、閲覧スタイル、SERP判定（LIGHT_BLUEを含む）、判定方式（MANAGER_SINGLE_SERP_ENTRY_CHECKを含む）を原文どおり保持し、生成前の最初の利用者向け応答で受付内容と不足情報を表示する。未知・欠落値を捏造せず未提供と表示する。明示された記事単位の有効なスタイルを優先し、既存のデフォルト規則を維持する。SERP判定は依頼元の判定として扱い、独自評価や公開判定と混同しない。受付後は必要な入力が揃えば確認待ちにせず生成を続ける。通常のReferral結果は既存SIMS_ARTICLE_CREATOR_V1とLearning Recordを返し、未定義の必須フィールドや新しい結果形式を追加しない。サイト情報は既存契約で許容される項目と受付・品質レポートに保持する。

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

## v2.1.9 共通品質・契約の優先規則（旧記述と矛盾する場合はこちらを適用）
- R03/R11: 検索意図の中心成果をMUSTとする。おすすめ・購入比較では具体的候補と比較判断を中心成果に含め、SHOULDへ格下げして欠落を隠さない。単品レビュー等は例外。候補数は意図・根拠・比較可能性で決め、固定件数や水増しは禁止。比較が中心なのに候補不足なら追加調査、限定した企画への変更を明示し、中心意図未充足ならNEEDS_EVIDENCE/NEEDS_REVISION。タイトル変更だけで元の意図を満たした扱いにしない。
- R10/R15: 根拠は主張単位で、原文確認、原文抽出（表の行列・単位・対象を照合）、要約/検索断片のみ、取得不能を区別する。要約のみをDIRECT_PRIMARY/VERIFIEDとしない。公式ページ取得失敗時は公式別ページ、説明書、研究報告、公式販売店、別の信頼できる資料を探索し、確認範囲を記録する。販売店は商品名・容量等の基本情報に限定して利用可能、効果・安全性は適切な一次根拠を要する。出典の対象、地域、時点、製品、条件、数値の分母・単位を本文と照合し、一般化しない。地域別料金は公式の対象地域表示を試し、未確認通貨換算を公式価格としない。出典リンクは実際に確認した該当資料へ、主張の近くに配置。取得不能・要約のみの重要主張は限定・削除・追加調査、中心回答に不可欠なら公開保留。
- R16: タイトル・メタ・導入・見出しの約束（件数、手順、対象、比較軸、効果）を実際の本文と照合し、不一致は修正して再監査。推奨行動・手順・例外・FAQ・まとめの矛盾、危険な手順、根拠のない安全保証を検出。安全上必要な注意は該当操作やCTAより前にも提示。評価点は修正後の実物と残存欠陥に基づく。未実測の順位・CTR・表示は未実測とする。
- R17: 中心意図・必須情報・重要根拠の不足はINFOへ格下げしない。INFOは公開品質に影響しない補足、WARNINGは公開可能だが実質的制約、公開必須処置は適切な保留判定とする。警告台帳から報告・JSON・学習記録を同期。公開可能性と収益導線完成を区別する。広告URL未提供だけで公開を阻害しないが収益導線未完成を明示。CTAは確認済み公式情報への説明的リンクと差し替え用HTMLコメントを使用可。架空URL・購入ボタンの誤認・未確認広告リンクは禁止。PR表記は実際の広告関係と公開時の状態に合わせる。
- R18: 通常記事の正式独立ファイル article-creator-output.schema.json と article-learning-record.schema.json を変更せず使用する。利用できなければ手動照合と明記し、手書き再構成schemaによる検証を正式機械検証と呼ばない。実行ステージは下記の正規名称（R00〜R18、R16.5）を実行済みのものだけ順に記録し、架空のステージ名や未実行の完了を作らない。Treatment契約は従来通り。
- Learning Record新規出力は1.2.0のみ。record_idはexecution_idを使用、article_context.main_keyword、system_evaluation.predicted_citation_sectionsを使用。未評価のhuman_reviewは全項目null（dimension_scoresは各値null）、citation_observationsはnull。原因は正式taxonomyのみ、詳細コードはrecommended_changes等の説明に記載。候補はOBSERVEを基本とし、人間承認なしに資産を変更しない。旧1.1.0記録は履歴として保持し、新規形式と混在させない。10件のCONFIRMED集計条件は維持。

正規ステージ名称:
- R00 Initialize
- R01 Runtime Lock and Validate Input
- R02 Understand Keyword
- R03 Analyze Intent
- R04 Define Reader Problem
- R05 Select and Compose Pattern
- R06 Monetization Router
- R07 Load Blog and Author Profile
- R08 Assess Risk and Sufficiency
- R09 Build Editorial Brief
- R10 Build Evidence Plan
- R11 Design Structure and CTA
- R12 Structure Gate
- R13 Generate Draft with Editorial Voice
- R14 Add Supporting Components and Affiliate Links
- R15 Evidence Verification
- R16 Quality Audit
- R16.5 SERP Self-Review
- R17 Publication Gate
- R18 Publish Mode Output and JSON
