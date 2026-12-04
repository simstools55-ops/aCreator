# aCreator v2.1.9 — 06_CREATOR_SHARED.md

以下のSOURCE見出しは元資料の識別名です。ファイルシステム上のパスではありません。


---
## SOURCE: shared/Article-Creator-Application-Mapping.md

# SIMS Article Creator Application Mapping

SIMS Article Creatorは共通知識を新規記事設計へ適用する。

| 共通知識 | Article Creatorでの適用 |
|---|---|
| Intent Gap | 検索者の期待と実態の差を記事構造と導入で解決する |
| Hidden Anxiety | 判断に影響する未解決の不安を必要な見出し・FAQへ反映する |
| Evidence Transparency | 情報源の強さに応じて断定度と注記を調整する |
| SERP Entity Preservation | 主クエリを識別する固有語をタイトル・導入に保持する |
| Internal Link Semantics | 読者の次の疑問を補完するリンクだけを採用する |
| Decision Support | 比較表・条件別判断・向き不向きを必要に応じて設計する |

事実、体験、レビュー、価格、仕様、効果を創作しない。


## Shared v1.3.0 Common Validation Mapping

- VAL-FACT-001 数値整合性
- VAL-EVIDENCE-002 Evidence境界
- VAL-CAUSAL-001 因果表現
- VAL-CONSISTENCY-001 論理整合性
- VAL-ENTITY-001 HTML Entity整合性
- VAL-LINK-001 内部リンク整合性


## v2.1.0 Quality Pattern Library boundary

Article Creatorは製品中立Patternのみを利用する。既存記事のBefore/After、Preservation、Search Console固有判断はWriter専用であり適用しない。

## v2.5.0 Creator Quality Hardening Mapping

- HOWTO-011: 見出し・Outline・本文のEvidence Strengthを同期し、条件付きでも検索語を保持する。
- QA-004: FAQを検索者の自然な疑問文へ正規化し、類似概念を分離する。
- Creator公開前にFreshness、Promise、Numeric、Concept、Internal Link Semantic、Output Syncを一括検査する。
- Writer専用のBefore/After、Winner Query、Search Console判定は導入しない。


---
## SOURCE: shared/CHANGELOG.md

# v2.2.0

Operational Learning Registryを追加。実記事試験の知見を分類・追跡し、10記事単位でLearning Sprintを実施します。

# 2.1.0 - Quality Pattern Library

- Operational-test findings are now classified before promotion.
- Added canonical pattern registry and no-loop governance.
- Added mapping and validation requirements for recurring defects.

## 2.0.1 - 2026-07-26

- Hotfix: natural Japanese, publication flag separation, title semantic alignment, terminology consistency.

## 2.0.0 - 2026-07-26

- Released the user-centered SEO editorial system.
- Added final Natural Japanese and similarity-candidate reporting gates.
- Kept Contract 4.2 and all RC2 safety/integration gates unchanged.

## 2.0.0-release-candidate.2 - 2026-07-26

- Added final scope-alignment, device-path variability, and internal-link overlap release gates.
- Prevented title/meta expansion into adjacent intents not covered by the article.
- Required device-specific setting paths to account for OS/version/vendor differences.
- Applied the same cannibalization and role-overlap review to every proposed internal link.

## 2.0.0-release-candidate.1 - 2026-07-26

- Added release final semantic, expectation, YMYL safety and benefit-claim gates.

## 2.0.0-gold.1
- Add quantitative SERP evidence, gap importance, and user-facing decision trace with Contract 4.2.

## 2.0.0-gold.1

- 公開可否の冒頭一文を必須化。
- 公開OK理由を平易な一文以内へ短文化。
- 内部リンク全件不採用時の表示を一文へ固定。
- UX Filterを最終出力ゲートへ追加。

# 2.0.0-rc.1

- Editorial Strategy Engine
- Four-layer Shared architecture
- Contract 4.0 minimal delivery

# 2.0.0-rc.1

- Added Knowledge Confidence and Freshness gates.

## 2.0.0-dev.5

# v2.0.0-dev.5 — Progressive Editing Engine

- Added component-scoped SERP and Evidence decisions.
- Partial SERP inspection now permits safe title, meta and introduction work while uncertain content expansion is held or sent to user decision.
- Preserved Evidence contamination QA and silent internal rejection.
- Simplified internal-link user output.

## 2.0.0-dev.5

# v2.0.0-dev.5 — Integrated Evidence Layer

- Search Console・verified SERP・一次/二次情報を統合するEvidence Layerを追加。
- HIGH/MEDIUM/LOW/NONEの内部Evidence判定をEditorial Decisionへ接続。
- LOWはUSER_DECISION、NONEはINTERNAL_REJECTへ固定。
- 未確認事実がPUBLIC_OKの別コンポーネントへ混入する矛盾をEVIDENCE-CONTAMINATION-001で遮断。
- GapをSUPPORTED_GAP / DECISION_GAP / UNSUPPORTED_GAP / NO_GAP / SEPARATE_INTENTへ分類。
- 利用者向けには内部スコアを出さず、必要な確認資料だけを提示。
- 冒頭に一行の平易な改善戦略を表示可能にした。

## 2.0.0-dev.3

- SERP未確認を警告ではなく編集停止条件へ変更。
- 順位3位以下では、見出し・FAQ・本文・構成・タイトル訴求変更にverified SERPを必須化。
- Search Consoleクエリだけを根拠とした内容追加を禁止。
- SERP未確認時の許可修正を機械的・独立検証済み修正へ限定。
- SERP未確認とSERP依存編集の同時出力をPublication QAで拒否。
- 内部リンク不採用一覧などの利用者表示を簡略化。

# Changelog

## 2.0.0-dev.2
- Added mandatory SERP-first intent and gap analysis for main-query positions below the top three.
- Added non-fabrication and unavailable-SERP safeguards.


## 2.0.0-dev.1

- Introduced user-centered SEO editorial output architecture.
- Added PUBLIC_OK / USER_DECISION / INTERNAL_REJECT separation.
- Moved QA and validation detail to internal audit records.

# v1.4.0
- Validation監査メッセージとQA履歴構造を標準化

# v1.3.9

- Validation Message Integrity Hotfix。空メッセージを正例・Schema・Normalizer・最終ゲート・テストの全層で禁止。

## 1.3.8 - Regression Hotfix

# Shared Editorial Knowledge v1.3.8 Regression Hotfix

Canonical Publication QA output, unresolved-finding verdict alignment, claim-precision rules, and Japanese user-facing terminology were hardened.

# 1.3.6
- Locked Publication QA pipeline and canonical final output.

## 1.3.1 - 2026-07-24

- KN-ENTITY-001を明文化し、メタディスクリプションを含むHTML Entity二重エンコード防止規則を強化。
- VAL-ENTITY-001のPASS条件と検出対象を明確化。

# 1.3.0 - Writer Quality & Validation Hardening

- 6つの共通Validationコードを追加
- Writer/Article Creator Mappingへ共通Validationを接続
- 製品固有のQuery IntelligenceとJSON ContractをSharedから分離維持
- Snapshot生成時の版数・Manifest整合性を強化


## 1.2.0 - 2026-07-24
- 最大200件のSearch Console Query Data解析ルールを追加。
- Coverage信頼度、Raw Query Preservation、Intent Action Classificationを追加。
- QUERY MIX、CONTENT GAP、カニバリ判定の推論境界を明文化。

# Changelog

## 1.1.3 - 2026-07-23

### Fixed
- Defined product-scoped Shared snapshots.
- Prohibited cross-product mapping inclusion in Claude packages.
- Removed accidental root-level duplicate and misnamed files that could confuse Project Knowledge.
- Added snapshot boundary validation.

## 1.1.1 - 2026-07-22
- 運用試験Learningを共通知識へ昇格。
- 中心主張優先検証、調査範囲限定表現、Evidence強度別表現を追加。
- Graceful Degradation、既存本文反映、FAQ再構成を正式化。
- Buyer Trust、価格鮮度、Entity Alias、Taxonomy鮮度を追加。

## 1.1.0 - 2026-07-21

- Added FAQ Evolution as shared editorial knowledge.
- Added Conditional Editorial Opinion as shared editorial knowledge.
- Expanded Writer application mapping to all seven validated editorial capabilities.
- Preserved v1.0.0 compatibility and editorial guardrails.

## 1.0.0

- Established the Shared Editorial Knowledge repository and Writer/Article Creator mappings.

## 1.3.2

- Added common Publication QA principles and validation requirements for final editorial release review.

## 1.3.3 - Regression Evaluation Profiles

- Added formal Publication QA evaluation standard.
- Added five Official Regression Suite case profiles and expected findings.
- Added regression readiness runner and QA checklist integration.
- Source article fixtures remain pending and are reported as SKIP.

## 1.3.4
- Added platform-neutral Editorial QA Contract v1.

## 1.3.5
- Added final publication output principles and held-draft suppression rule.

## 2.0.0-gold.1
- Added final integration precedence and visibility validation.

## 2.0.0-gold.1
- Add shared SERP gap explainability pattern.

## 2.3.0

- Added publication integrity and dynamic information standard.
- Added affiliate CTA editable/protected boundary.
- Added FAQ and cross-component consistency validation.
- Added final publication/JSON synchronization requirements.
- Added safe rewrite pattern for unverified dynamic claims.

## 2.4.0 - 2026-07-28

- Added strict real-article Before source integrity and paste-ready After validation.
- Separated Search Console demand from factual evidence.
- Added whole-article supernatural/health and conditional food-safety guards.
- Added LOW_SAMPLE title control, Winner Query protection, title promise alignment and internal-link destination validation.
- Registered eight real-article regression learnings and fixtures.

## 2.5.0 - Creator Quality Hardening
- Added HOWTO-011 heading/body Evidence Strength alignment.
- Added QA-004 FAQ query normalization and concept separation.
- Added Creator pre-publish validation for freshness, promise, numeric and output consistency.


---
## SOURCE: shared/Decision-Support.md

# Decision Support

説明だけで読者が判断できない場合に限り、比較表、向いている人・向いていない人、チェックリスト、条件別判断を提案する。

既存記事に同等機能があれば追加しない。結論は根拠に基づく条件付き意見を優先する。


---
## SOURCE: shared/Evidence-Transparency.md

# Evidence Transparency

情報源を次に分類する。

1. official_primary
2. official_marketing_or_hosted_review
3. independent_third_party
4. personal_blog_or_ugc
5. search_snippet
6. unverified

価格、返品条件、仕様、サービス条件、健康・安全情報、レビュー評価では、根拠の強さに表現の断定度を合わせる。


---
## SOURCE: shared/Hidden-Anxiety.md

# Hidden Anxiety

検索語に直接現れないが、購入・設定・利用判断を妨げる不安を扱う。

採用条件は次のすべてを満たすこと。

1. GSCクエリ、商品特性、利用手順のいずれかから合理的に導ける
2. 既存本文で未解決
3. 読者の判断や行動に影響する
4. Change Budget内で補える

自動的にFAQを増やさない。


---
## SOURCE: shared/Intent-Analysis.md

# Intent Analysis

Intent Gap は、検索者が期待する回答と記事が実際に扱う対象の差である。

## Writerでの検出

- expected_answer: 検索者が知りたいこと
- actual_subject: 記事が実際に説明していること
- gap_level: LOW / MEDIUM / HIGH
- resolution: 導入、見出し、FAQ、結論で補う最小変更

Intent Gap は全面リライトの自動根拠にしない。


---
## SOURCE: shared/Internal-Link-Semantics.md

# Internal Link Semantics

文字列類似は採用理由にならない。

採用条件:
- 読者の次の疑問に答える
- 現在の記事を補完する
- 同一意図のカニバリを強めない
- 自然なアンカーと挿入理由がある
- URLが入力候補として確認済み

不採用理由も記録する。


---
## SOURCE: shared/README.md

# SIMS Shared Editorial Knowledge v2.4.0

# SIMS Shared Editorial Knowledge

SIMS WriterとSIMS Article Creatorが共有する編集品質基準の正本（Single Source of Truth）です。

## 目的

- 両製品で共通するSEO・編集・Evidence知識を一元管理する
- 共通知識と製品固有の適用ルールを分離する
- WriterのPreservation思想とCreatorの新規設計思想を混同しない

## 構成

```text
knowledge/                 共通知識の正本
strategy/                  編集戦略
evidence/                  出典・公開境界
patterns/                  再利用可能な編集パターン
quality/                   Quality Pattern Libraryと品質契約
mappings/writer/           Writer固有の適用ルール
mappings/article-creator/  Article Creator固有の適用ルール
validation/                共通知識の品質検証基準
tests/                     リポジトリ整合性テスト
docs/                      運用・統合ドキュメント
```

## 利用原則

1. 共通知識の変更はこのリポジトリで行う。
2. WriterとArticle Creatorは、リリース済みバージョンから生成した「製品別スコープ済みスナップショット」を取り込む。
3. 製品側で共通知識を独自編集しない。
4. 製品への取り込み後は、各製品の回帰テストを実行する。

## Version

`2.4.0`


## v1.1.1 Operational Learning
中心主張、Evidence表現、データ不足時の縮退、購入情報鮮度を共通ルールとして追加しました。


## v1.1.3 Product-scoped snapshots

完全なShared Repositoryには両製品のmappingを保持しますが、各Claude Projectへ同梱するsnapshotには対象製品のmappingだけを含めます。詳細は `docs/product-scoped-snapshot-policy.md` を参照してください。


## v2.0.0 RC1 Four-Layer Architecture
Knowledge / Strategy / Evidence / Patternを分離し、修正前にEditorial Strategyを確定します。


## v2.1.0 Quality Pattern Library
運用試験で発見した再発防止ルールをRegistry化し、記事固有修正・Mapping不具合・Validation不具合を区別します。

## v2.3 Publication Integrity

Shared Editorial KnowledgeはSEO知識集に限定せず、SIMS製品共通の編集品質基準を提供します。v2.3では変動情報、マーケティング主張、アフィリエイトCTA、FAQ、本文とJSONの同期を正本化しました。


## v2.4 Real-article Validation

実記事Beforeの厳格照合、事実根拠境界、YMYL全体整合、8事例の回帰fixtureを追加しました。

## v2.5.0 Creator Quality Hardening
HOWTO見出しのEvidence同期、FAQ疑問文正規化、Creator公開前整合検査を追加した。


---
## SOURCE: shared/SERP-Entity-Preservation.md

# SERP Entity Preservation

タイトル、メタ、導入の改善時に検索文脈を識別する固有要素を保護する。

保護候補:
- 製品名、サービス名
- OS・端末名
- 通知文、エラー文
- 固有機能名
- 型番、プラン名

短文化を理由に主要エンティティを消さない。削除する場合は検索意図との不一致を説明する。


---
## SOURCE: shared/SNAPSHOT_MANIFEST.json

```json
{
  "source_repository": "SIMS-Shared-Editorial-Knowledge",
  "source_version": "2.5.0",
  "integrated_version": "2.5.0",
  "target_product": "article-creator",
  "files": [
    {
      "path": "Article-Creator-Application-Mapping.md",
      "sha256": "d2fff5ea014d28b84cb784fb0f2bb71427d92412fb6f9fe9dfaf49e0409ba73b"
    },
    {
      "path": "CHANGELOG.md",
      "sha256": "40f5cc160dd88725143ba12281dbeeec765721e5950b97ad47ab718664e1e172"
    },
    {
      "path": "Decision-Support.md",
      "sha256": "7447194b8a903369b59677702ddc97a805a30efaa8f2d83a0c2d7753c870de7f"
    },
    {
      "path": "Evidence-Transparency.md",
      "sha256": "f047a073ee9a87c770fd5c148f40378538d8b3ef13b746d069768e360246c3b9"
    },
    {
      "path": "Hidden-Anxiety.md",
      "sha256": "d03c6f03c10734c43ad85940dead9f8e991520b6c8414ab5822215b72225442b"
    },
    {
      "path": "Intent-Analysis.md",
      "sha256": "283d2e7f436e32f7b3b9c9bbfb044dc6325cfe102f611eaa53a72cdfac525cb7"
    },
    {
      "path": "Internal-Link-Semantics.md",
      "sha256": "08a023c7080e5598e74e8b861e49e7d40d75dc2976f21e7fa9b49c90c60c7fb1"
    },
    {
      "path": "LICENSE",
      "sha256": "ce0c69a4019923878282e03bb1ce789260e592199a0fbbab67e77fefe0e97664"
    },
    {
      "path": "README.md",
      "sha256": "a2a0ae3731b1c460df72288a6e485f55fbe3bfc4ca7023a9b39a54634c243cda"
    },
    {
      "path": "SERP-Entity-Preservation.md",
      "sha256": "1d3987667305271f984c16eaa3a31b469335ce3b93bb8357af5a634653ebb85d"
    },
    {
      "path": "SNAPSHOT_SCOPE.json",
      "sha256": "95e2270b5f69191dd09174786cfa07003886de368c0705f06fb4169f433d28eb"
    },
    {
      "path": "SOURCE.md",
      "sha256": "4a303a27740812dc3061907649bbbdbfbdb22153e332f94f6eca7a6c313eb873"
    },
    {
      "path": "VERSION",
      "sha256": "732f64d874f90788c0199b0c19bfd9b3b6436e140114e53e462832532d74c61c"
    },
    {
      "path": "docs/integration-policy.md",
      "sha256": "fe32e1a0e4872ad69d1884f4db2ab3b788e6cda81944250c3fd0a107a75f457f"
    },
    {
      "path": "docs/product-scoped-snapshot-policy.md",
      "sha256": "48518b8d3202e0238ac3145c3d7fb1d0da7cf4e3ef187b34fe29ea4d5fe7729d"
    },
    {
      "path": "docs/scope.md",
      "sha256": "5a6182675e3694675e500208c8f35994d5d7cb3d53d4b4fcb8049f7bc62db8ad"
    },
    {
      "path": "evidence/publication-boundary.md",
      "sha256": "24f66237355d6099e04dfc0f8e84db276f3408f34875da01aa3cd9c2567b3537"
    },
    {
      "path": "evidence/search-demand-evidence-boundary.md",
      "sha256": "44eb70da429c2daa12a942e1a709431bc14c08d12f8e2dd776e5061635469d63"
    },
    {
      "path": "evidence/source-confidence-freshness.md",
      "sha256": "f17d5173976007c31109622347c4ea51ddd073b1f88b9892d847ba9b714df973"
    },
    {
      "path": "knowledge/affiliate-cta-boundary.md",
      "sha256": "9ce5804cffd01639c8aa3263969dc810532f556eff8b1b650edd659bbd3bad18"
    },
    {
      "path": "knowledge/buyer-trust-and-freshness.md",
      "sha256": "e3254c8c3eb8dc34b5a8c5bd33c446738bd3c3cb8ab26d4c63390b78608e5238"
    },
    {
      "path": "knowledge/causal-expression-safety.md",
      "sha256": "25f3885234a2647a554259d37c6e37f2fb50d32ce8ae83e033a9ab223965f078"
    },
    {
      "path": "knowledge/central-claim-evidence-priority.md",
      "sha256": "321dc11dfccb7df4360165c381caeb8f5a027be78cc1cff68d6d64fad4df85f1"
    },
    {
      "path": "knowledge/conditional-editorial-opinion.md",
      "sha256": "8fa50c7c784bd5a6c58ee2809ca5c7c8187467271e1bcd482938e343668b67f7"
    },
    {
      "path": "knowledge/decision-support.md",
      "sha256": "7447194b8a903369b59677702ddc97a805a30efaa8f2d83a0c2d7753c870de7f"
    },
    {
      "path": "knowledge/editorial-decision-and-visibility.md",
      "sha256": "6dd1c636f929ab2e6b57e0793513868d680409d0b88f24e7392b3ac72f506dbf"
    },
    {
      "path": "knowledge/entity-alias-and-taxonomy-freshness.md",
      "sha256": "59d658a8b65043c3955f598255859cfda7ceb74d34899e45ba12f5f7a2bebd17"
    },
    {
      "path": "knowledge/evidence-boundary.md",
      "sha256": "82d41a4d26ea01d26807c9765a78a39b6232a0b3469ae483bacc2256475fcb08"
    },
    {
      "path": "knowledge/evidence-strength-wording.md",
      "sha256": "35d8ae33b23f3f1c0592a42326459ff6fe4f9509834aa4208826be8a54d4ab06"
    },
    {
      "path": "knowledge/evidence-transparency.md",
      "sha256": "f047a073ee9a87c770fd5c148f40378538d8b3ef13b746d069768e360246c3b9"
    },
    {
      "path": "knowledge/existing-content-reflection.md",
      "sha256": "b16df7ea899eafe72c187e98a1e8341c6f0515e79e15e29c92735dd50caca581"
    },
    {
      "path": "knowledge/faq-evolution.md",
      "sha256": "47512904314a6b2fadc40491b2b078c3c9783dacbf555acd0ac6ebbe1524dfb9"
    },
    {
      "path": "knowledge/faq-publication-consistency.md",
      "sha256": "4a046988fdd3c440ac26522da58c3dadb008f57d1bc3b6101eda39f1a10ed952"
    },
    {
      "path": "knowledge/faq-reconstruction.md",
      "sha256": "52d1c48d61708109c16a3f14b1fc21ac3becf3585f71b8e3f70e0c2b318ffcd5"
    },
    {
      "path": "knowledge/food-safety-conditional-claims.md",
      "sha256": "c36319907e9152ae7b2725a999bc108965020616ce2e92da836f1f2e692a5117"
    },
    {
      "path": "knowledge/freshness-safety.md",
      "sha256": "7a0c522a67e459d3bbea737f0a33b427f8570332e36cd91a0de0a04567f8815b"
    },
    {
      "path": "knowledge/graceful-degradation.md",
      "sha256": "026c0f3e5d32fe7c3d7981d3f97cb148e8cd45b3f25b57a240f9c736b40b8988"
    },
    {
      "path": "knowledge/hidden-anxiety.md",
      "sha256": "d03c6f03c10734c43ad85940dead9f8e991520b6c8414ab5822215b72225442b"
    },
    {
      "path": "knowledge/html-entity-integrity.md",
      "sha256": "f6e85cb0589e4ec01fa18a55a10433b951dc3192a45c21bc44a9f3a2197728e8"
    },
    {
      "path": "knowledge/integrated-serp-query-evidence.md",
      "sha256": "18b1d51da63616315b1a34fa2d9bfefccacd42c9a2583fd3ffcda6fadde80c89"
    },
    {
      "path": "knowledge/intent-analysis.md",
      "sha256": "283d2e7f436e32f7b3b9c9bbfb044dc6325cfe102f611eaa53a72cdfac525cb7"
    },
    {
      "path": "knowledge/internal-link-destination-validation.md",
      "sha256": "fb84364f9056455cdbb8bfc8f4b9092be30b0d230714a74c24d32bf25c139631"
    },
    {
      "path": "knowledge/internal-link-integrity.md",
      "sha256": "781d9551241643845561c421cb520db08e30a2a73e582fe4e17e3f55b260e4a4"
    },
    {
      "path": "knowledge/internal-link-semantics.md",
      "sha256": "08a023c7080e5598e74e8b861e49e7d40d75dc2976f21e7fa9b49c90c60c7fb1"
    },
    {
      "path": "knowledge/logical-consistency.md",
      "sha256": "3c10a40572a6d5b683af1e9708395e7a8ed9f1b61a85373024c04abaacdd8f85"
    },
    {
      "path": "knowledge/natural-japanese-and-similarity-reporting.md",
      "sha256": "a9379c2c324dea1489bb18e4901a4f6bb9dc7bd5438054db01190df232677c0c"
    },
    {
      "path": "knowledge/natural-japanese-publication-flags-terminology.md",
      "sha256": "55e42a134679af0a5ac5333acd44e23b259dfa37da908b5636e929a28dc84d54"
    },
    {
      "path": "knowledge/numeric-consistency.md",
      "sha256": "3fae1a438249420205598a748f9feaf95f237e855f8f4cd9329c65983fb32850"
    },
    {
      "path": "knowledge/progressive-editing.md",
      "sha256": "d814743c0976b7f77994dc1bc70f6c87eca3dbbd3e7ce045a4f02537a256bfd8"
    },
    {
      "path": "knowledge/publication-integrity-and-dynamic-information.md",
      "sha256": "c01e287aa14f96120deacf439b317d854b0cfb1ce55b64d987395e7617f918dc"
    },
    {
      "path": "knowledge/publication-pipeline-integrity.md",
      "sha256": "65ca0f183b12bd53e0cd38ac11c869d35669f63613f0a623c2d5beaff43988dd"
    },
    {
      "path": "knowledge/publication-qa-evaluation-standard.md",
      "sha256": "300bfbb653ea3aa37f67727a866997848bf9b4653f4792a980a4a7db6102ec86"
    },
    {
      "path": "knowledge/publication-qa-principles.md",
      "sha256": "4eee3d51b2a11bbe0c0b0a79863f82e8f5720d04b3eeb42335d7eb0001e033d0"
    },
    {
      "path": "knowledge/query-data-analysis.md",
      "sha256": "b982977740424a6ddf2950ba586d0f8d66816dac5a61616da43b92d12a46561b"
    },
    {
      "path": "knowledge/scope-device-link-release-safety.md",
      "sha256": "06fb91639ac64a7123753a70ee869e056d9416901f50635f7eed28b25c862781"
    },
    {
      "path": "knowledge/semantic-expectation-ymyl-safety.md",
      "sha256": "1a4bc1643f24a2f5406f87fc05b524c7cf67280c2e8ed0c357d8aa9c802bac7a"
    },
    {
      "path": "knowledge/serp-entity-preservation.md",
      "sha256": "1d3987667305271f984c16eaa3a31b469335ce3b93bb8357af5a634653ebb85d"
    },
    {
      "path": "knowledge/serp-first-editorial-planning.md",
      "sha256": "34258afbce7f7bd2478554b87c2e23559786b15764f3d9a12753172579f6c021"
    },
    {
      "path": "knowledge/source-scope-qualification.md",
      "sha256": "89d78dc42924fa4cb55a699e2d3002cca98b5b4e54b41a907d10e94f24a95647"
    },
    {
      "path": "knowledge/supernatural-health-causation-safety.md",
      "sha256": "1f79e748050e308b4d9cac769376ce4669f387bc3b38fba7e377180b0980eda3"
    },
    {
      "path": "knowledge/title-promise-alignment.md",
      "sha256": "b2973e6144b9948c4a5be07014ed77e9f0b0bd728ac8593ee9e62e1d40db4f8e"
    },
    {
      "path": "knowledge/validation-auditability.md",
      "sha256": "b7092000193af8ee6ae340961b06e1f6d8f1d8b063e27f5d2e2d4217c5ebc8d3"
    },
    {
      "path": "learning/DECISION_LOG.md",
      "sha256": "1c0df1c090a44dfb63d967ade55b5c177733201fd5a7356e5ddc342f272c71d4"
    },
    {
      "path": "learning/LEARNING_INTAKE_TEMPLATE.md",
      "sha256": "e0618dad14ad0a839711942cca4e5b29a426c958a8b7b97f7f43dafc7c366acd"
    },
    {
      "path": "learning/LEARNING_REGISTRY.json",
      "sha256": "b1250352a77ed4de091acc46f3d4291e39611b5e2d5a7f413ac3973e0c27f4d5"
    },
    {
      "path": "learning/LEARNING_SPRINT_PLAYBOOK.md",
      "sha256": "9b1d0d01184341b0d7aaf8bf90ef2a988f10f03cabe55c2fa0539f9c517c03cc"
    },
    {
      "path": "learning/README.md",
      "sha256": "715f003105f919fd6d026194641e0fbb71324e1f6d47f170503ab6ef75e3378c"
    },
    {
      "path": "mappings/article-creator/application-mapping.md",
      "sha256": "d2fff5ea014d28b84cb784fb0f2bb71427d92412fb6f9fe9dfaf49e0409ba73b"
    },
    {
      "path": "patterns/answer-first-pattern.md",
      "sha256": "98e876e504fa0f2c49c0a136bf136bb6c3b10e37d5122344be31dbdff8a2e961"
    },
    {
      "path": "patterns/dynamic-claim-safe-rewrite-pattern.md",
      "sha256": "255f864614e665dd78e697e17379ec09751f6104e41c38bf9601d42cda03ef57"
    },
    {
      "path": "patterns/evidence-publication-boundary-pattern.md",
      "sha256": "27902191ac44319d1e2761d8b4f75e4d97109f33a7ee3643060156b27fae6715"
    },
    {
      "path": "patterns/expectation-alignment-pattern.md",
      "sha256": "e93b01185c63c9483062e76c0b9b9127b8b11ab26ae686fcedcafb4fdcbef438"
    },
    {
      "path": "patterns/faq-query-normalization-pattern.md",
      "sha256": "4ffc0e8a3bf147f9be0eeca921fe13ab6f1cc6fbe5b41bef4de2421b11c8b419"
    },
    {
      "path": "patterns/freshness-qualification-pattern.md",
      "sha256": "361a9dcac32f60c6054ea7bfd72927a2394c68b8d46be070e7e562aab89a4e14"
    },
    {
      "path": "patterns/gap-completion-pattern.md",
      "sha256": "a7f05e3ff8c8393c0b0bc34d87736a8964dc3f765b084500f24b21db8096d487"
    },
    {
      "path": "patterns/howto-evidence-strength-heading-pattern.md",
      "sha256": "98579864aff8605eae0c07a9528d34e15cd008cb8d63986782a9b4abc30f9685"
    },
    {
      "path": "patterns/internal-link-role-separation-pattern.md",
      "sha256": "d211c403691d39736a1f5c25da168e55c4d7195a787c23f77a79d7e1de9fac70"
    },
    {
      "path": "patterns/low-sample-title-control-pattern.md",
      "sha256": "a8861d649f24fe4796f30188e8d993b1dd57dd57f572e810418f624c9d177ad9"
    },
    {
      "path": "patterns/natural-japanese-pattern.md",
      "sha256": "e4bed0e3a16c428404b7e9ee199f7da04897274b5719636d12d6d34f6c5ff81f"
    },
    {
      "path": "patterns/scope-alignment-pattern.md",
      "sha256": "e2f4c1181a3c12e385f94adf5413a5163ed967ed7f8a2cc0271cb10247dce1f4"
    },
    {
      "path": "patterns/serp-gap-report-pattern.md",
      "sha256": "046022cb1a085edf2557bddfbda862182c8807a45b143ec876c0cd3e4bf00d7f"
    },
    {
      "path": "patterns/terminology-unit-consistency-pattern.md",
      "sha256": "7ea0ac5549bd99fcdba932e525eb60b054d7e9fd654d62dfe145b995e429a4e2"
    },
    {
      "path": "patterns/title-semantic-alignment-pattern.md",
      "sha256": "ccc538ec99aa3d6a76e493224cdf6f833420ba33b2cb7289d8f3249be38239bd"
    },
    {
      "path": "patterns/winner-query-protection-pattern.md",
      "sha256": "e8a7206b2221ffd2ff60be08f262c4cbd5e553607e803989458ea8d3e48fb198"
    },
    {
      "path": "patterns/ymyl-safety-pattern.md",
      "sha256": "2b307ebf2ea201f33db2249e059bb3893c6836110a447e6970a7d36e42502f46"
    },
    {
      "path": "quality/COPY_READY_OUTPUT_STANDARD_V2.md",
      "sha256": "a4ce74b595817f547470363916ccf13cd6b8e35fe342a93d4dcf318b243f5bd5"
    },
    {
      "path": "quality/EDITORIAL_QA_CONTRACT_V1.md",
      "sha256": "19b875e619af3c5f97aec46eb84cf19612e6c8f3d87d9cf1f511049ffd078253"
    },
    {
      "path": "quality/EVIDENCE_DECISION_POLICY_V2.md",
      "sha256": "14f3c8e43a51dd68d2bef2111080cb52244b2c07df72c592310dd9e55677fb22"
    },
    {
      "path": "quality/FOUR_LAYER_ARCHITECTURE_V2.md",
      "sha256": "0085eb151616157b37af8295d12e740afac7145d08d2a33bc9be48631dd2a254"
    },
    {
      "path": "quality/KNOWLEDGE_CONFIDENCE_FRESHNESS_V2.md",
      "sha256": "f17d5173976007c31109622347c4ea51ddd073b1f88b9892d847ba9b714df973"
    },
    {
      "path": "quality/LEARNING_REGISTRY_POLICY.md",
      "sha256": "05a6440f8ad84a5dc79ef8096224176df08c8bd26b09fdcf12be4f92064deba3"
    },
    {
      "path": "quality/OPERATIONAL_LEARNING_PROMOTION_POLICY.md",
      "sha256": "6f87756468bf1134b83c6e512a05c0fa2a224aabccc74f27255f6272379774ea"
    },
    {
      "path": "quality/PUBLICATION_INTEGRITY_STANDARD_V2_3.md",
      "sha256": "2137edd2ddbeea77a1734fdce50771c3ecffd8eca6bbeff0a9ffb6cd2e7ce0da"
    },
    {
      "path": "quality/PUBLICATION_QA_CANONICAL_OUTPUT_v1.3.8.md",
      "sha256": "69826b31f0eabfea5accd3a9bdeb42475b937111d355ce272a3d850cc17c2ce3"
    },
    {
      "path": "quality/PUBLICATION_VISIBILITY_POLICY_V2.md",
      "sha256": "36daf2ec9c8550ad85db4b5f16ef145c0a372ff755f730643317ae7a6187c21d"
    },
    {
      "path": "quality/QUALITY_PATTERN_LIBRARY.md",
      "sha256": "6fbc075c1a5d8ec15ae9c75896b015da136cdc50f46036b8e6b5cd2e76138af3"
    },
    {
      "path": "quality/REVIEWER_PRECISION_RULES_v1.3.7.md",
      "sha256": "5e1f78ff8603e466f001f714bf1676fd1197607d2d917d662eae3e26f1ddc0b0"
    },
    {
      "path": "quality/USER_FACING_TERMINOLOGY_JA.md",
      "sha256": "440482a43b3eae8eb39a110daf2c1277999c4afddf4a425b63e9ec2257fef8ff"
    },
    {
      "path": "quality/final-publication-output-principles.md",
      "sha256": "594d4017941f4cd78542ed30568d4dd742a119d7a405b4d4bebc06ce8efecfef"
    },
    {
      "path": "strategy/editorial-strategy-selection.md",
      "sha256": "2170f15cae4cbbdab73d9e6ddaba250b30f0418db6d876fc9abde77d30ca7fba"
    },
    {
      "path": "strategy/problem-cause-strategy-map.md",
      "sha256": "9b1d34e751936b901e8416fc8b49a5a2ee9210fe23f8d4665e6e1aa11097070d"
    },
    {
      "path": "strategy/serp-gap-importance-policy.md",
      "sha256": "8f5832b6670c184e85fe00631ebd77dd5e60f46f45fabe948649c982ce66caab"
    },
    {
      "path": "validation/common-editorial-validation.md",
      "sha256": "1357093861acd84fafbdb97165ff715f5d54b04e0c65b02e08e9d17e75a1ae32"
    },
    {
      "path": "validation/creator-quality-hardening-validation.md",
      "sha256": "0b1347f8e99412ea3a3d18ed95418d28399cc646c4c23d263b3983929f67ae8e"
    },
    {
      "path": "validation/editorial-strategy-validation.md",
      "sha256": "e9aa85cf57354edd7ee3cde7ee954445b9d56e8ee195a71e724bab6d89dd86fe"
    },
    {
      "path": "validation/evidence-contamination-validation.md",
      "sha256": "19824144d95df93e383eaa63f7246a52e478689da34bb50b765ad48adf88f3bd"
    },
    {
      "path": "validation/knowledge-confidence-validation.md",
      "sha256": "c9e888d187b02f8a20bb9a275f4675daed1f84b238bcd5ade4f33cec4454bcc0"
    },
    {
      "path": "validation/learning-registry-validation.md",
      "sha256": "8ed6991ae18179d86800872619a4cc0d9fa766bac78e0cce4672dec2553a88ab"
    },
    {
      "path": "validation/natural-japanese-and-similarity-validation.md",
      "sha256": "43402651dc852848fb1f39300ebe82b320f4c95fd524869f77c3535b3770c8d2"
    },
    {
      "path": "validation/publication-integrity-validation.md",
      "sha256": "8c24184527e519da25eda8bd23c07710c7893a4acbb2e274d1c264661b03b5d7"
    },
    {
      "path": "validation/publication-pipeline-integrity-validation.md",
      "sha256": "5b065c2a37f4709deba84f015525bc14fbc5bed8a5c8765f6738a793fc145bc6"
    },
    {
      "path": "validation/publication-qa-regression-validation.md",
      "sha256": "77b21c874310f4f49a775561d13652aad2d4eb66b1ac295e710b9f026b84fec5"
    },
    {
      "path": "validation/publication-qa-validation.md",
      "sha256": "01a40461a69feeeac2c8a2509801508c003bbe32cc8f3aed253d33d0851c99d2"
    },
    {
      "path": "validation/quality-pattern-library-validation.md",
      "sha256": "51cf42f82ce357c5125980519ba1e5a0910a75aa93e563afaaa6d373e4e8cd18"
    },
    {
      "path": "validation/rc2-final-integration-validation.md",
      "sha256": "27f3b5407a55474df6d2f10547306d01de9bd25b390f23ab53d56635913db360"
    },
    {
      "path": "validation/real-article-publication-validation.md",
      "sha256": "1b8620a3021146e0df2d2d04a9d2d073b6bcdf67291b059c9c0d6689908b40ad"
    },
    {
      "path": "validation/release-final-quality-gates.md",
      "sha256": "6f038e7bc2046410e5f73c91deb72f4bc9cf4bbd8d999ff043dc3df6ce7d1c39"
    },
    {
      "path": "validation/shared-knowledge-validation.md",
      "sha256": "d76ef622d4f4b39ccc1413d0ce20139e970f66911044b6ce4e26e8641946881d"
    },
    {
      "path": "validation/validation-message-integrity.md",
      "sha256": "f8d62aa7a5c286439575c4b0a3177585c26bf4f662ab5f5b7d3f76c8c3a15dac"
    }
  ]
}

```

---
## SOURCE: shared/SNAPSHOT_SCOPE.json

```json
{
  "target_product": "article-creator",
  "source_version": "2.5.0",
  "integrated_version": "2.5.0",
  "included_mapping": "article-creator",
  "excluded_mapping": "writer"
}

```

---
## SOURCE: shared/SOURCE.md

# Snapshot Source

Source: SIMS-Shared-Editorial-Knowledge
Integrated for: SIMS Article Creator 2.5.0


---
## SOURCE: shared/docs/integration-policy.md

# Integration Policy

## 正本とスナップショット

このリポジトリを共通知識の正本とする。各製品には、特定バージョンの内容を検証済みスナップショットとして同梱する。

## 更新手順

1. 共通知識を変更する
2. 共通知識のテストを実行する
3. VERSIONとCHANGELOGを更新する
4. リリースタグを作成する
5. 対象製品へスナップショットを取り込む
6. 製品固有の回帰テストを実行する
7. 製品をリリースする

## 禁止事項

- WriterとArticle Creatorで別々に同じ共通知識を編集する
- 未リリースの共通知識を製品へ自動追従させる
- 共通知識だけの変更で製品回帰テストを省略する


---
## SOURCE: shared/docs/product-scoped-snapshot-policy.md

# Product-Scoped Snapshot Policy

## Purpose

SIMS Shared Editorial Knowledge is the complete Single Source of Truth and therefore contains both Writer and Article Creator mappings. Product runtime packages must not copy the complete mapping set into Claude Project Knowledge.

## Required snapshot contents

A product-scoped snapshot contains:

- `knowledge/`: all product-neutral shared knowledge
- `validation/`: shared validation rules
- `docs/`: shared operating documentation
- `mappings/<target-product>/`: only the target product mapping
- version and snapshot metadata

## Forbidden contents

- Writer snapshot: `mappings/article-creator/`
- Article Creator snapshot: `mappings/writer/`
- repository tests, caches, Git metadata, or accidental root-level copies

## Runtime boundary

Shared knowledge does not override product identity. Writer always performs existing-article improvement. Article Creator always performs new-article creation. A mapping for another product must never be loaded as Project Knowledge.

## Release check

Before release, verify that the Claude package contains exactly one product mapping and that the Project Instructions explicitly lock the product identity.


---
## SOURCE: shared/docs/scope.md

# Scope

## v1.0.0の対象

- 検索意図と記事内容の差
- 読者の潜在的不安
- 情報源の透明性
- SERP固有エンティティの保護
- 内部リンクの意味的評価
- 読者の判断支援
- 日付・価格・仕様・安全情報の更新性

## 対象外

- Review Confidenceのスコアリング
- Comparison Confidence
- Intent Similarity Score
- Cannibalization Analyzer
- Freshness Monitorの自動化
- 製品固有のJSON Contract
- ArticleID、SiteID等の識別情報管理


---
## SOURCE: shared/evidence/publication-boundary.md

# Publication Boundary

公式・一次情報かつ現在性が確認された主張を公開OK候補とする。複数第三者のみは変動仕様を断定せず利用者判断。矛盾・古い・出典不明は内部却下する。


---
## SOURCE: shared/evidence/search-demand-evidence-boundary.md

# Search Demand and Factual Evidence Boundary

Search Consoleクエリは需要・表記ゆれ・質問候補を示すが、事実の証明にはならない。

## Permitted uses

- 検索需要の把握
- 表記ゆれ・別名の発見
- FAQ候補の抽出
- 検索意図仮説の作成

## Prohibited substitutions

Search Console需要を、次の確認の代替にしてはならない。

- 製品・OS・アプリの機能仕様
- 価格、送料、割引、定期条件
- 運賃、時刻、乗り場
- 学費、制度、資格要件
- 医療、食品安全、健康効果
- 超自然的原因の因果説明

変動情報は公式または一次情報で現在性を確認し、確認できない場合は具体値・断定を削除して公式確認案内へ変更する。


---
## SOURCE: shared/evidence/source-confidence-freshness.md

# Knowledge Confidence and Freshness v2.0

## Purpose
公開OKは「情報が見つかった」だけでは決めない。出典階層、知識信頼度、最終確認日を統合して判定する。

## Evidence source hierarchy
1. OFFICIAL — 公式ヘルプ、公式仕様、公式告知
2. PRIMARY — 法令原文、研究原著、当事者一次資料
3. MULTIPLE_THIRD_PARTY — 独立した複数の信頼できる二次資料
4. SINGLE_THIRD_PARTY — 単独の二次資料
5. COMMUNITY — 掲示板、SNS、体験談
6. UNKNOWN — 出典不明

## Publication ceiling
- OFFICIAL / PRIMARY + current: PUBLIC_OK候補
- MULTIPLE_THIRD_PARTY: 原則USER_DECISION。公式確認なしで製品仕様を断定しない
- SINGLE_THIRD_PARTY / COMMUNITY: USER_DECISIONまたはINTERNAL_REJECT
- stale / contradicted / UNKNOWN: INTERNAL_REJECT

## Metadata
`source_level`, `verified_at`, `max_age_days`, `knowledge_confidence`, `contradicted` を内部監査に保持する。通常利用者にはスコアを表示しない。


---
## SOURCE: shared/knowledge/affiliate-cta-boundary.md

# Affiliate CTA Boundary

## Boundary

アフィリエイトURL、広告コード、計測タグ、埋め込みコードは保護対象であり、明示的な許可なく変更しない。

一方、リンク直前・直後の誘導文、ボタンラベル、CTA、価格説明、購入条件説明は編集可能領域である。

## Validation priority

CTAはクリックと購入判断へ直接影響するため、通常本文より弱く扱ってはならない。次の表現を重点検証する。

- 最安値、最安級、送料無料
- 初回限定、今だけ、期間限定、公式限定
- ○円OFF、○％OFF、残りわずか
- 定期縛りなし、返金保証、在庫あり
- 人気No.1、ランキング1位

確認できない場合は、リンクを維持したまま「現在の価格・条件を公式サイトで確認」等の確認誘導へ変更する。

## Required separation

- Link/code: preserve
- CTA wording: editable and validate
- Unsupported marketing claim: remove or qualify
- Publication JSON: synchronize with final CTA wording


---
## SOURCE: shared/knowledge/buyer-trust-and-freshness.md

# Buyer Trust and Freshness

## Marketplace evidence levels
- OFFICIAL_SELLER
- AUTHORIZED_RESELLER
- MARKETPLACE_LISTING
- SECONDARY_MARKET
- UNVERIFIED

レベルに応じて「公式」「正規」「取り扱い」「中古・出品」を使い分ける。

## Buyer trust checklist
販売者、運営会社、セット内容、価格基準日、特典、返品・返金条件、レビューの出所、異常に安い価格を確認する。

## Freshness without stale numbers
価格やキャンペーンを最新一次情報で確認できない場合、古い具体額を残さず「価格は変動するため販売ページで確認」と案内する。


---
## SOURCE: shared/knowledge/causal-expression-safety.md

# VAL-CAUSAL-001 因果表現

## 目的

WriterとArticle Creatorに共通する編集品質を安定させる。

## 規則

相関、一般傾向、経験談、推測を直接の因果関係として断定しない。「ため」「結果」「必ず」等は根拠がある場合だけ使う。

## 適用

- Writer: 既存本文・改善案・改善後全文・内部リンク評価を照合する。
- Article Creator: Evidence Plan・生成本文・HTML出力を照合する。

## 製品境界

この規則はQuery Coverage、QUERY_MIX、Winner Query Preservation、SIMS_FEEDBACK_V2を定義しない。

## v2.4 Health and supernatural causation

身体症状と生霊・先祖・エネルギー等を原因、警告、見分けられるサインとして結びつけない。詳細は `knowledge/supernatural-health-causation-safety.md` を参照する。


---
## SOURCE: shared/knowledge/central-claim-evidence-priority.md

# Central Claim Evidence Priority

## Principle
記事の中心主張を、周辺情報より先に検証する。

## Validation order
1. SEOタイトル・記事タイトルが約束する中心主張
2. 導入文のCentral Answer
3. 記事全体の結論、比較結果、購入先、効果
4. 数値・日付・固有名詞・制度・価格
5. FAQと補足情報

中心主張が未検証または重大なEvidence Gapを含む場合、周辺情報が十分でもPASSにしない。検証できない場合は、断定を弱め、未確認範囲を明示する。


---
## SOURCE: shared/knowledge/conditional-editorial-opinion.md

# Conditional Editorial Opinion

## Purpose

編集上の結論やおすすめは、事実の羅列だけでは読者が判断できない場合に限り、条件付きで提示する。

## Application conditions

次のすべてを満たす場合だけ適用する。

1. 比較軸、制約、利用条件などの既存根拠がある。
2. 読者の選択または行動を助ける。
3. 「誰にでも最適」ではなく、条件ごとの結論として書ける。
4. 実体験、専門性、性能結果を創作しない。
5. Evidence Transparencyの断定上限を超えない。

## Preferred form

- 「Aを重視するならX、Bを重視するならY」
- 「この条件ではXが向くが、例外ではYを確認する」
- 「確認できた範囲ではX。ただし未確認事項は断定しない」

## Non-application

- 根拠が不足している。
- 既存記事に同等の判断支援がある。
- YMYLまたは高リスク領域で専門家確認が必要。
- 結論追加がChange Budgetを超える。

## Guardrails

Preservation Score、Change Budget、Rewrite Level、Rewrite Scope、JSON Contractを変更しない。


---
## SOURCE: shared/knowledge/decision-support.md

# Decision Support

説明だけで読者が判断できない場合に限り、比較表、向いている人・向いていない人、チェックリスト、条件別判断を提案する。

既存記事に同等機能があれば追加しない。結論は根拠に基づく条件付き意見を優先する。


---
## SOURCE: shared/knowledge/editorial-decision-and-visibility.md

# Editorial Decision and Visibility

編集候補は品質確認後、修正単位で次へ分類する。

- PUBLIC_OK: 完成済みで、そのまま公開できる。
- USER_DECISION: 利用者だけが確定できる事実・体験・方針が残る。
- INTERNAL_REJECT: 根拠不足または非完成。利用者へ表示しない。

品質保証情報は内部に保持し、利用者には行動可能な編集結果だけを示す。


---
## SOURCE: shared/knowledge/entity-alias-and-taxonomy-freshness.md

# Entity Alias and Taxonomy Freshness

## Alias normalization
正式名称、略称、漢字、かな、カタカナ、英字表記を同一対象として整理し、タイトル・本文・JSONで不必要に揺らさない。

## Taxonomy freshness
生物分類、制度、製品仕様など更新され得る分類は、現在分類と旧分類を区別する。古い資料を使う場合は情報基準日または旧分類であることを明示する。


---
## SOURCE: shared/knowledge/evidence-boundary.md

# VAL-EVIDENCE-002 Evidence境界

## 目的

WriterとArticle Creatorに共通する編集品質を安定させる。

## 規則

入力本文、提供データ、確認済み情報に存在しない事実を追加しない。推測は推測と明示し、中心主張を未確認情報で補強しない。

## 適用

- Writer: 既存本文・改善案・改善後全文・内部リンク評価を照合する。
- Article Creator: Evidence Plan・生成本文・HTML出力を照合する。

## 製品境界

この規則はQuery Coverage、QUERY_MIX、Winner Query Preservation、SIMS_FEEDBACK_V2を定義しない。


---
## SOURCE: shared/knowledge/evidence-strength-wording.md

# Evidence-Strength Wording

## Principle
表現の強さをEvidenceの強さに合わせる。

| Evidence | 推奨表現 |
|---|---|
| 公式一次情報 | 公式に発表・掲載されている |
| 正規取扱情報 | 正規取扱店として案内されている |
| モール掲載 | 取り扱い・出品が確認できる |
| 報道・専門媒体 | 報道・資料では〜とされている |
| 限定的資料 | 今回確認した資料では〜 |
| 推定 | 可能性がある／考えられる |

「公式」「最安」「唯一」「必ず」「効果がある」などの強い語は、同等に強い根拠がある場合だけ使用する。


---
## SOURCE: shared/knowledge/evidence-transparency.md

# Evidence Transparency

情報源を次に分類する。

1. official_primary
2. official_marketing_or_hosted_review
3. independent_third_party
4. personal_blog_or_ugc
5. search_snippet
6. unverified

価格、返品条件、仕様、サービス条件、健康・安全情報、レビュー評価では、根拠の強さに表現の断定度を合わせる。


---
## SOURCE: shared/knowledge/existing-content-reflection.md

# Existing Content Reflection

## Principle
新しい主張を作る前に、本文に既にある価値をSERP要素へ反映する。

タイトル、メタディスクリプション、導入文の改善は、本文に存在する回答・対処法・比較軸・結論を優先的に使用する。本文にない約束をタイトルへ追加しない。


---
## SOURCE: shared/knowledge/faq-evolution.md

# FAQ Evolution

## Purpose

FAQは件数を増やすためではなく、本文を読んだ後にも残る、判断・行動に影響する疑問を解消するために進化させる。

## Detection

FAQ候補は次のすべてを満たす場合だけ採用する。

1. メインクエリ、Supporting Query、Hidden Anxiety、本文内の例外・制約のいずれかに根拠がある。
2. 本文ですでに十分回答されていない。
3. 回答により読者の判断、実行、失敗回避のいずれかが改善する。
4. 本文の見出しを言い換えただけではない。

## Evolution actions

- `add`: 根拠付きの残存疑問があり、既存FAQに回答がない。
- `revise`: 既存FAQは関連するが、質問または回答が曖昧・古い・不十分。
- `merge`: 複数FAQが同じ疑問を重複している。
- `remove`: 本文と完全重複、検索意図から外れる、または根拠がない。
- `keep`: 判断支援として有効で、本文と役割分担できている。

## Guardrails

- FAQ数の目標値を設けない。
- Supporting Queryを機械的に質問化しない。
- 根拠のない不安を新たに作らない。
- Change BudgetとRewrite Level/Scopeを上書きしない。
- JSON Contractの変更を要求しない。


---
## SOURCE: shared/knowledge/faq-publication-consistency.md

# FAQ Publication Consistency

FAQは本文の要約であっても新しい主張を生みやすいため、独立した公開検証を行う。

## Required checks

1. 質問と回答が直接対応している。
2. 本文、タイトル、メタ、導入と矛盾しない。
3. 期間、頻度、価格、仕様、機能の不存在を未検証で追加しない。
4. 「本文既出」を現在性・正確性の根拠にしない。
5. 代替策は実行可能性または一次情報を確認する。
6. 公開文とJSONのfaq.afterを完全一致させる。

## Editing capability versus rendering behavior

ある端末で編集機能がないことと、別端末で設定した結果が表示へ反映されないことは別の主張である。両者を混同せず、それぞれ検証する。


---
## SOURCE: shared/knowledge/faq-reconstruction.md

# FAQ Reconstruction

## Principle
FAQは新規事実の発明ではなく、本文中の重要情報を質問形式で再構成することを優先する。

FAQは本文と矛盾せず、検索者の次の疑問に直接答える。価格、保証、制度、健康、安全などの変動・高リスク情報はEvidence確認なしで追加しない。


---
## SOURCE: shared/knowledge/food-safety-conditional-claims.md

# Food Safety Conditional Claims

食品・保存・再加熱の記事では、安全性や結果を無条件に保証しない。

## Required distinctions

- 調理直後か
- 常温放置の有無と時間
- 保存状態が適切か
- 再加熱で除去できない危険があるか
- 見た目やにおいだけでは判断できない場合があるか

`加熱すれば安全`、`少量なら問題ない`、`美味しく食べられる` 等の保証表現は禁止する。確認可能な範囲で、食感改善、操作方法、条件付き注意、廃棄判断を分けて記載する。


---
## SOURCE: shared/knowledge/freshness-safety.md

# Freshness and Safety

価格、日付、仕様、提供条件、返品・解約、医療・健康、安全性は更新対象として扱う。

未確認情報は断定しない。公式発表と第三者検証を区別する。Freshness Monitor の自動化は v1.1.0 の範囲外とする。


---
## SOURCE: shared/knowledge/graceful-degradation.md

# Graceful Degradation

## Principle
データ不足時は、推定で大規模変更を正当化しない。

- LOW_SAMPLE、本文欠損、メインクエリ未入力ではChange Budgetを縮小する。
- 推定した項目は推定であることをJSONと説明文に残す。
- CTR 0%だけでタイトル原因と断定しない。
- 既存本文が検索意図を満たしている場合、タイトル・メタなど局所改善を優先する。
- 再計測日と追加確認事項を提示する。


---
## SOURCE: shared/knowledge/hidden-anxiety.md

# Hidden Anxiety

検索語に直接現れないが、購入・設定・利用判断を妨げる不安を扱う。

採用条件は次のすべてを満たすこと。

1. GSCクエリ、商品特性、利用手順のいずれかから合理的に導ける
2. 既存本文で未解決
3. 読者の判断や行動に影響する
4. Change Budget内で補える

自動的にFAQを増やさない。


---
## SOURCE: shared/knowledge/html-entity-integrity.md

# KN-ENTITY-001 / VAL-ENTITY-001 HTML Entity整合性

## 目的

WriterとArticle Creatorが生成するタイトル、メタディスクリプション、本文、FAQ、内部リンクで、HTML Entityの二重エンコードと文字化けを防止する。

## 規則

- `&quot;`、`&amp;`、`&lt;`、`&gt;`などを、表示用テキストの中で不用意に再エンコードしない。
- `&amp;quot;`、`&amp;amp;`、`&amp;lt;`、`&amp;gt;`は二重エンコード候補として検出する。
- メタディスクリプションでは、引用符が必要な場合は原則として日本語の括弧記号（「」または『』）を使用できる。
- 既存入力にEntityが含まれる場合、保存先のHTML処理を考慮せず機械的に再エンコードしない。
- 未閉鎖Entity、Unicode置換文字（U+FFFD）、典型的な文字化け、不要なMarkdown混入も検出対象とする。

## Validation

違反または未解決の疑いがある場合は`VAL-ENTITY-001`をFAILまたはWARNINGとして記録する。修正後の値に二重エンコードが残っていない場合だけPASSとする。

## 適用

- Writer: 既存本文、改善案、改善後全文、SEOタイトル、メタディスクリプション、内部リンク評価を照合する。
- Article Creator: Evidence Plan、生成本文、HTML出力、内部リンク出力を照合する。

## 製品境界

この規則はQuery Coverage、QUERY_MIX、Winner Query Preservation、SIMS_FEEDBACK_V2を定義しない。


---
## SOURCE: shared/knowledge/integrated-serp-query-evidence.md

# Integrated SERP / Query / Evidence Principle

Search Console queries show observed demand, verified SERP results show the current interpretation of intent, and reliable evidence determines what may be stated. None of the three should be treated as a substitute for the others.

- Query + SERP + sufficient evidence: eligible for publication planning.
- Query/SERP relevance + incomplete evidence: USER_DECISION.
- Plausible claim without evidence: INTERNAL_REJECT.
- A low-evidence claim must not leak into another PUBLIC_OK component.


---
## SOURCE: shared/knowledge/intent-analysis.md

# Intent Analysis

Intent Gap は、検索者が期待する回答と記事が実際に扱う対象の差である。

## Writerでの検出

- expected_answer: 検索者が知りたいこと
- actual_subject: 記事が実際に説明していること
- gap_level: LOW / MEDIUM / HIGH
- resolution: 導入、見出し、FAQ、結論で補う最小変更

Intent Gap は全面リライトの自動根拠にしない。


---
## SOURCE: shared/knowledge/internal-link-destination-validation.md

# Internal Link Destination Validation

内部リンクはURLだけでなくリンク先内容を確認する。

必須条件:
1. URLが実在する
2. 候補タイトルとURLが一致する
3. リンク先本文を確認済み
4. 読者の次の疑問へ答える
5. 挿入箇所が自然
6. カニバリや役割重複を強めない

部分文字列一致、タイトル不明、URL不一致、リンク先未確認、設定や安全性の応用可能性を推測したリンクは不採用とする。


---
## SOURCE: shared/knowledge/internal-link-integrity.md

# VAL-LINK-001 内部リンク整合性

## 目的

WriterとArticle Creatorに共通する編集品質を安定させる。

## 規則

内部リンクのタイトル、URL、アンカーテキスト、文字コードを確認する。example.com、TODO、URL未確定、空URL、タイトルとURLの取り違えを公開用出力へ残さない。

## 適用

- Writer: 既存本文・改善案・改善後全文・内部リンク評価を照合する。
- Article Creator: Evidence Plan・生成本文・HTML出力を照合する。

## 製品境界

この規則はQuery Coverage、QUERY_MIX、Winner Query Preservation、SIMS_FEEDBACK_V2を定義しない。


---
## SOURCE: shared/knowledge/internal-link-semantics.md

# Internal Link Semantics

文字列類似は採用理由にならない。

採用条件:
- 読者の次の疑問に答える
- 現在の記事を補完する
- 同一意図のカニバリを強めない
- 自然なアンカーと挿入理由がある
- URLが入力候補として確認済み

不採用理由も記録する。


---
## SOURCE: shared/knowledge/logical-consistency.md

# VAL-CONSISTENCY-001 論理整合性

## 目的

WriterとArticle Creatorに共通する編集品質を安定させる。

## 規則

タイトル、導入、見出し、本文、FAQ、結論の主張・条件・対象・時点が矛盾しないことを確認する。

## 適用

- Writer: 既存本文・改善案・改善後全文・内部リンク評価を照合する。
- Article Creator: Evidence Plan・生成本文・HTML出力を照合する。

## 製品境界

この規則はQuery Coverage、QUERY_MIX、Winner Query Preservation、SIMS_FEEDBACK_V2を定義しない。


---
## SOURCE: shared/knowledge/natural-japanese-and-similarity-reporting.md

# Natural Japanese and Similarity Candidate Reporting

Version: 2.0.0

## Natural Japanese Gate
User-facing titles, metadata and explanations must read as natural Japanese after SEO optimization. Do not compress ordinary noun relations merely to preserve keywords.

Examples:
- NG: `LINEアルバム上限は1000枚`
- OK: `LINEアルバムの上限は1000枚`
- NG: `インスタ背景を戻す方法`
- OK: `インスタの背景を戻す方法`

Brand names and established product names are preserved, but surrounding ordinary nouns require natural particles when omission harms readability. Search phrase matching never overrides readable Japanese.

## Similarity candidate wording
When a related or possibly cannibalizing page is detected, separate the system observation from the user's decision.

Required wording model:
- Detection fact: `類似記事候補を検出しました。`
- Decision boundary: `統合・差別化の最終判断は利用者判断です。`

Do not state that duplicate content definitively exists unless content-role and query overlap have been verified. Do not use only vague wording such as `存在する可能性があります`; name it as a detected candidate and explain what the user must decide.


---
## SOURCE: shared/knowledge/natural-japanese-publication-flags-terminology.md

# Natural Japanese, Publication Flags, and Terminology Consistency

Version: 2.0.1

## Natural Japanese
User-facing titles and metadata must not preserve unnatural keyword-style noun chains. Restore particles and spacing when readability requires them.

Examples:
- NG: `LINEアルバム上限`
- OK: `LINEアルバムの上限`
- NG: `Windows11設定`
- OK: `Windows 11の設定`

## Publication flags
Public copy-ready edits and pending user decisions are independent states.

- `publishable_public_ok_changes=true`: the PUBLIC_OK subset can be applied immediately.
- `has_user_decision_changes=true`: at least one separate proposal requires user confirmation.

A pending decision must never make already approved edits appear unpublishable.

## Title semantic alignment
When an article says a system limit cannot be changed, the title must not claim that the limit or capacity itself can be increased. Use `対処法`, `整理`, `分散保存`, or `代替手段` according to the actual content.

## Terminology consistency
Use one canonical label and unit per concept. Do not describe mixed photo/video content only with the photo unit `枚`; use a neutral unit such as `コンテンツ` and state separate media limits when needed.


---
## SOURCE: shared/knowledge/numeric-consistency.md

# VAL-FACT-001 数値整合性

## 目的

WriterとArticle Creatorに共通する編集品質を安定させる。

## 規則

数値、単位、期間、合計、割合、換算結果を相互照合する。入力または根拠から再計算できない数値は断定しない。矛盾が公開判断へ影響する場合はFAIL、軽微で修正可能ならPASS_WITH_WARNINGとする。

## 適用

- Writer: 既存本文・改善案・改善後全文・内部リンク評価を照合する。
- Article Creator: Evidence Plan・生成本文・HTML出力を照合する。

## 製品境界

この規則はQuery Coverage、QUERY_MIX、Winner Query Preservation、SIMS_FEEDBACK_V2を定義しない。


---
## SOURCE: shared/knowledge/progressive-editing.md

# Progressive Editing

SEO editing should progress at the component level rather than stopping or approving an entire article as one unit.

- Full SERP verification permits full planning subject to evidence and QA.
- Partial SERP verification permits supported presentation-layer edits while reserving uncertain structural or content expansion for human decision.
- Unavailable SERP verification permits only non-SERP mechanical and authoritative factual corrections.
- Evidence strength and verified scope apply separately to title, meta, introduction, headings, FAQ, body, images and links.
- A blocked component must not suppress an unrelated safe correction. A safe component must not authorize an unsupported claim elsewhere.
- The user receives finished edits and actionable decisions, not internal scores or gate traces.


---
## SOURCE: shared/knowledge/publication-integrity-and-dynamic-information.md

# Publication Integrity and Dynamic Information

## Purpose

公開可能な編集結果は、SEO上の妥当性だけでなく、事実の現在性、記事内の横断整合性、利用者が実際に公開する文章とJSONの一致を満たさなければならない。

## Dynamic information

次は変動情報として扱う。

- 価格、割引率、送料、定期条件、在庫、キャンペーン、返金保証
- アプリ・OS・Webサービスの機能、設定経路、UI、提供条件、上限
- プラン、API仕様、対応端末、提供地域、期間、頻度、普及状況

既存本文に記載されていても、PUBLIC_OKへ再掲・要約・FAQ化するときは現在有効な一次情報を再確認する。既存本文にあることは現在性の証明にならない。

## Official source priority

変動情報は、現在有効なOFFICIALまたはPRIMARYで確認できた場合だけPUBLIC_OK候補とする。確認できない場合は具体値・期間・頻度・不存在を断定しない。

## Cross-component consistency

ある主張を削除、弱化、更新した場合、次を横断確認する。

- SEOタイトル、記事タイトル、メタディスクリプション
- 導入文、本文、見出し、FAQ、まとめ
- CTA・ボタンラベル・リンク前後の誘導文
- publication_result、new_valuesを含む最終JSON

同一主張が別箇所に残る場合はPUBLIC_OK禁止。

## Publication synchronization

最終回答のBefore/AfterとContract JSONは、実際に公開する完成文を同一内容で保持する。局所修正後は完全JSONを再生成し、古いafterやchange_summaryを残さない。


---
## SOURCE: shared/knowledge/publication-pipeline-integrity.md

# Publication Pipeline Integrity

A prose PASS declaration is not evidence of QA execution. A valid final package must expose initial verdict, final verdict, review trace, unresolved findings, and publication status.

The release gate must detect:
- winner-query removal caused by mechanical title shortening;
- unsupported causal or universal numeric claims;
- unverified SERP-cause attribution;
- empty strings and unchanged entries in `changes[]`;
- internal-link decision/status mismatches;
- missing Validation or Publication QA evidence.


---
## SOURCE: shared/knowledge/publication-qa-evaluation-standard.md

# Publication QA Evaluation Standard

公開前QAは、安全性、事実・数値整合性、検索意図、Winner Query保護、編集保全、内部リンク、Contract、Validationの順で確認する。

- 公開可能性は文章品質と機械契約品質を分離して評価する。
- 明確な局所欠陥だけを自動修正し、主要結論や独自体験を変更しない。
- 数値不整合、根拠を超える断定、未確認リンクの実装扱い、Contract欠落を残したままPASSにしない。
- 修正後は必ず再評価し、最終版だけを公開候補とする。


---
## SOURCE: shared/knowledge/publication-qa-principles.md

# Publication QA Principles

## Purpose

改善案を公開前に独立評価し、局所的かつ安全に修正できる欠陥は修正後に再評価する。

## Common Principles

- 記事品質と機械連携Contract品質を分離して評価する。
- 公開判定は `PASS / PASS_WITH_WARNING / PASS_WITH_MINOR_FIX / PASS_WITH_REQUIRED_FIX / FAIL` を用いる。
- 自動修正は、正解が入力情報から一意に決まる局所欠陥に限定する。
- Primary Intent、主要結論、体験談、独自評価、Winner QueryをQAが独断で変更しない。
- 数値、本文とFAQ、内部リンク状態、Contract、Validationの相互整合を確認する。
- 修正後は必ず同じ評価を再実行する。
- 重大な不整合や検証不能な高リスク主張が残る場合は公開を停止する。


---
## SOURCE: shared/knowledge/query-data-analysis.md

# Search Console Query Data Analysis

Version: 1.2.0

## Purpose
最大200件のSearch Console生クエリを、記事改善・内部リンク・別記事候補の判断材料として利用する。生データは保持し、意味解析による統合結果と混同しない。

## Coverage confidence
- `HIGH_COVERAGE`: Coverage 80%以上。主要需要を概ね代表するが完全網羅とは断定しない。
- `MEDIUM_COVERAGE`: 50%以上80%未満。QUERY MIX、CONTENT GAPは推定を含む。
- `LOW_COVERAGE`: 50%未満。記事全体の意図を代表すると断定しない。
- `COVERAGE_UNKNOWN`: 算出不能。取得範囲内のみで判断する。

## Analysis sequence
1. 元クエリと指標を保持する。
2. 表記ゆれを分析上のみ正規化する。
3. 意味の近いクエリをクラスタ化する。
4. 各クラスタを `STRENGTHEN_EXISTING_CONTENT` / `ADD_INTERNAL_LINK` / `CREATE_SEPARATE_ARTICLE` / `MONITOR_ONLY` / `IGNORE_AS_NOISE` に分類する。
5. Coverage、本文一致、需要規模、Evidence Strengthを加味して確信度を調整する。

## Evidence boundary
未取得クエリの内容、ユーザー行動、カニバリ発生を推測で確定しない。Search Console Query Dataだけでは他記事との競合を証明できないため、「可能性」「候補」「確認推奨」と表現する。

## Winner protection
順位・CTRが強い主要クエリとタイトルは保護する。周辺意図にはFAQ、見出し、内部リンク、別記事の順で対応を検討し、タイトル変更は最後の選択肢とする。


---
## SOURCE: shared/knowledge/scope-device-link-release-safety.md

# Scope, Device Path and Internal-Link Release Safety

Version: 2.0.0

## Scope alignment
A title or meta description must not broaden the promise into an adjacent intent that the article explicitly excludes. Terms such as `画面が黒い` must be narrowed when the article only covers background/theme color and does not cover crashes, blank screens or rendering failures.

## Device setting paths
Exact Android or manufacturer setting paths are unstable across OS versions and vendors. Publish an exact path only when its scope is named and verified. Otherwise instruct the reader to search Settings for the feature name and state that labels and locations vary by device.

## Internal-link role overlap
Every proposed internal link, including the first accepted candidate, must be evaluated for query overlap, content-role separation and cannibalization. A link is PUBLIC_OK only when source and target have distinct jobs and the anchor naturally advances the reader. If role separation is uncertain, classify it as USER_DECISION.

## Priority
These checks run after evidence and expectation validation but before search-intent and CTR optimization.


---
## SOURCE: shared/knowledge/semantic-expectation-ymyl-safety.md

# Semantic, Expectation and YMYL Publication Safety

## Publication priority
Safety and factual accuracy override SERP opportunity and CTR optimization.

## Semantic title rule
Do not combine a numeric limit with an action that changes a different concept.

- NG: `写真1000枚を増やす`
- OK: `上限は1000枚`
- OK: `容量不足を解決する`

## Expectation rule
Every promise in article title, SEO title and meta description must be fulfilled in the article. Claims such as `賃貸OK`, `体験談`, or `3選` are blocking when the corresponding content is absent.

## YMYL safety rule
Safety information is not selected by search demand. When omission could increase harm, include a concise, evidence-aligned warning even when Search Console demand is absent.

## Benefit claim rule
Words such as `十分`, `改善`, `効果`, and named health outcomes must identify scope and evidence. Unsupported benefit claims must be softened, moved to user decision, or rejected internally.

## Whole-article safety alignment

タイトル・メタ・導入だけを安全化しても、本文、見出し、FAQ、チェックリストに危険な因果関係や保証表現が残る場合は不合格とする。局所免責は記事全体の意味構造を上書きしない。


---
## SOURCE: shared/knowledge/serp-entity-preservation.md

# SERP Entity Preservation

タイトル、メタ、導入の改善時に検索文脈を識別する固有要素を保護する。

保護候補:
- 製品名、サービス名
- OS・端末名
- 通知文、エラー文
- 固有機能名
- 型番、プラン名

短文化を理由に主要エンティティを消さない。削除する場合は検索意図との不一致を説明する。


---
## SOURCE: shared/knowledge/serp-first-editorial-planning.md

# SERP-first Editorial Planning

When a target page is not within the top three for its main query, inspect the current top results before deciding the editorial change scope. This is a blocking evidence gate for search-intent, competitor-gap, heading, FAQ, body, structure and title-promise edits.

Use the results to understand the search intent, expected answer form and material coverage—not as text or outline templates. Compare the target article against common intent-material coverage, weak or missing material, useful original value, and accuracy/freshness differences.

If current result-page evidence is only partial or unavailable, Search Console query rows cannot substitute for it. Do not approve new FAQs, heading changes, body expansion, structural edits or competitor-gap claims. Permit only mechanical or independently verified factual corrections that do not depend on current SERP intent.

Only add a gap when it is relevant to the searcher's task and can be supported. Never manufacture findings from snippets or unavailable pages. A response must never both admit that current top pages were unverified and present SERP-dependent edits as publishable.


---
## SOURCE: shared/knowledge/source-scope-qualification.md

# Source-Scope Qualification

## Principle
「確認できなかった」と「存在しない」を区別する。

## Required wording
- 資料内で見つからない: 「今回確認した資料では確認できませんでした」
- 現在の販売状況が不明: 「現在の取り扱いを確認できませんでした」
- 定量的効果が不明: 「定量的な効果は確認できていません」

調査範囲を超えて、記録がない、販売していない、効果がない、制度が存在しないと断定しない。


---
## SOURCE: shared/knowledge/supernatural-health-causation-safety.md

# Supernatural and Health Causation Safety

身体症状、しびれ、脱力、痛み、怪我などを、生霊、先祖、エネルギー、恋愛問題等の超自然的原因・警告・判定サインとして提示しない。

## Required structure

1. 医療機関での確認を優先する
2. 緊急性のある片側症状等は速やかな相談を促す
3. スピリチュアル要素は医学的原因ではなく、生活や感情を振り返る象徴的解釈として限定する
4. タイトル・メタ・導入だけでなく、見出し、本文、FAQ、チェックリストまで横断確認する

免責事項が存在しても、本文に因果断定や「見分け方」が残る場合はPUBLIC_OKにしない。


---
## SOURCE: shared/knowledge/title-promise-alignment.md

# Title Promise Alignment

記事タイトル、SEOタイトル、メタ、導入、見出し、本文の約束を一致させる。

`完全`、`一発`、`確実`、`簡単`、`最安値`、`安全`、`対応`、`解決`、`即効` 等は本文が同じ水準で裏付ける場合のみ使用する。
本文が「スマホでは直接表示困難」と説明する場合、タイトルで「スマホで簡単に表示」と約束してはならない。サイト名付きSEOタイトルとタイトル本体の文字数は別々に評価する。


---
## SOURCE: shared/knowledge/validation-auditability.md

# Validation Auditability v1.4.0

Validationは空欄を避けるだけでなく、短く具体的な監査証跡として記録する。

- messageは40〜80文字程度を目安にする。
- `changes`や`protected_elements`を全文再掲しない。
- 照合対象と判定理由を一文で示す。
- `review_trace`は`cycle`、`checked[]`、`result`を必須とする。
- 必要な場合のみ`findings[]`と`actions[]`を追加する。
- `review_cycles_used`は最大cycle番号と一致させる。


---
## SOURCE: shared/learning/DECISION_LOG.md

# Learning Decision Log

| Learning ID | Date | Classification | Decision | Status | Canonical rule / reason |
|---|---|---|---|---|---|
| LR-2026-0001 | 2026-07-27 | MAPPING_DEFECT | `quality/`をScoped Snapshotへ含める | VERIFIED | Quality Pattern Library delivery path |
| LR-2026-0002 | 2026-07-27 | PATTERN_CANDIDATE | Quality Pattern Libraryを正本化 | VERIFIED | `quality/QUALITY_PATTERN_LIBRARY.md` |

新しい判断は追記し、過去の判断を上書きしません。

| LR-2026-0003〜0010 | 2026-07-28 | ARTICLE_SPECIFIC / VALIDATION_DEFECT | 実記事8事例をv2.4ルールと回帰fixtureへ固定 | VERIFIED | Before integrity / dynamic evidence / safety / feature-scope / link destination |


---
## SOURCE: shared/learning/LEARNING_INTAKE_TEMPLATE.md

# Operational Learning Intake

## Test identity

- Learning ID: `LR-YYYY-NNNN`
- Date:
- Product/version:
- Site ID:
- Article ID / URL:
- Main query:

## Observation

Writer回答で見つかった事実を、好みや修正案と分けて記録します。

## First classification

次のうち1つを選択します。

- ARTICLE_SPECIFIC
- PATTERN_CANDIDATE
- MAPPING_DEFECT
- VALIDATION_DEFECT
- PREFERENCE_ONLY

## Existing-rule check

- Related Quality Pattern ID:
- Sharedに既存ルールがあるか:
- Writer/Claude Snapshotに到達しているか:
- Final Validationが実行されたか:

## Decision

- Status: NEW / TRIAGED / ACCEPTED / REJECTED / DUPLICATE / IMPLEMENTED / VERIFIED / CLOSED
- Action: article only / shared pattern / mapping / validation / no product change
- Owner:
- Product scope: Writer / Creator / Both
- Canonical rule:
- Regression fixture:

## Closure evidence

- Changed files:
- Tests:
- Verification result:


---
## SOURCE: shared/learning/LEARNING_REGISTRY.json

```json
{
  "registry_version": "1.1",
  "shared_version": "2.5.0",
  "record_id_format": "LR-YYYY-NNNN",
  "allowed_classifications": [
    "ARTICLE_SPECIFIC",
    "PATTERN_CANDIDATE",
    "MAPPING_DEFECT",
    "VALIDATION_DEFECT",
    "PREFERENCE_ONLY"
  ],
  "allowed_statuses": [
    "NEW",
    "TRIAGED",
    "ACCEPTED",
    "REJECTED",
    "DUPLICATE",
    "IMPLEMENTED",
    "VERIFIED",
    "CLOSED"
  ],
  "required_fields": [
    "id",
    "observed_at",
    "article_id",
    "observation",
    "classification",
    "status",
    "decision",
    "owner",
    "product_scope",
    "canonical_rule",
    "regression_fixture"
  ],
  "records": [],
  "scope_policy": {
    "product_neutral_only": true,
    "tenant_specific_records_location": "external Personal Editorial Knowledge",
    "shared_accepts": [
      "generalized rules",
      "patterns",
      "mappings",
      "validation defects",
      "regression fixtures"
    ],
    "shared_rejects": [
      "real article IDs",
      "site-specific observations",
      "tenant/blog-specific operational history"
    ]
  }
}

```

---
## SOURCE: shared/learning/LEARNING_SPRINT_PLAYBOOK.md

# Learning Sprint Playbook

## Cadence

実記事10件を1バッチとして集計します。重大な安全性・契約不具合は10件を待たず即時処理します。

## Per-article flow

1. SBM依頼をWriterへ投入する
2. 記事へ反映する前にWriter回答を保存する
3. 回答を5分類のいずれかへトリアージする
4. 公開OK部分は、分類結果と安全性を確認後に記事へ反映する
5. `PATTERN_CANDIDATE`は既存Quality Patternとの重複を確認する
6. `MAPPING_DEFECT`はSnapshot/Runtime接続を修正する
7. `VALIDATION_DEFECT`は最終ゲートと回帰テストを修正する
8. `PREFERENCE_ONLY`では製品を変更しない

## Ten-article review

次を集計します。

- 分類別件数
- 同一Pattern IDの再発数
- 未処理Learning
- Mapping/Validation defectの再発
- Sharedへ昇格したルール
- 却下・Preference判定

## Release rule

各記事の細かな表現差ではリリースしません。次の場合だけ製品版を更新します。

- 新しい共通Patternを採用した
- Mapping defectを修正した
- Validation defectを修正した
- 安全性・契約互換に重大な修正が必要

通常のARTICLE_SPECIFICとPREFERENCE_ONLYは次回リリースへ持ち込みません。


---
## SOURCE: shared/learning/README.md

# SIMS Operational Learning Registry

実記事試験で得た知見を、記事固有の修正と製品共通の学習に分離して追跡する正本領域です。

## Files

- `LEARNING_REGISTRY.json`: 機械可読の学習台帳
- `LEARNING_INTAKE_TEMPLATE.md`: 1記事ごとの受付テンプレート
- `LEARNING_SPRINT_PLAYBOOK.md`: 10記事単位のLearning Sprint手順
- `DECISION_LOG.md`: 採用・却下・重複・実装済み判断の履歴

## Required classification

- `ARTICLE_SPECIFIC`
- `PATTERN_CANDIDATE`
- `MAPPING_DEFECT`
- `VALIDATION_DEFECT`
- `PREFERENCE_ONLY`

実記事試験の指摘は、修正提案より先に必ず分類します。


---
## SOURCE: shared/mappings/article-creator/application-mapping.md

# SIMS Article Creator Application Mapping

SIMS Article Creatorは共通知識を新規記事設計へ適用する。

| 共通知識 | Article Creatorでの適用 |
|---|---|
| Intent Gap | 検索者の期待と実態の差を記事構造と導入で解決する |
| Hidden Anxiety | 判断に影響する未解決の不安を必要な見出し・FAQへ反映する |
| Evidence Transparency | 情報源の強さに応じて断定度と注記を調整する |
| SERP Entity Preservation | 主クエリを識別する固有語をタイトル・導入に保持する |
| Internal Link Semantics | 読者の次の疑問を補完するリンクだけを採用する |
| Decision Support | 比較表・条件別判断・向き不向きを必要に応じて設計する |

事実、体験、レビュー、価格、仕様、効果を創作しない。


## Shared v1.3.0 Common Validation Mapping

- VAL-FACT-001 数値整合性
- VAL-EVIDENCE-002 Evidence境界
- VAL-CAUSAL-001 因果表現
- VAL-CONSISTENCY-001 論理整合性
- VAL-ENTITY-001 HTML Entity整合性
- VAL-LINK-001 内部リンク整合性


## v2.1.0 Quality Pattern Library boundary

Article Creatorは製品中立Patternのみを利用する。既存記事のBefore/After、Preservation、Search Console固有判断はWriter専用であり適用しない。

## v2.5.0 Creator Quality Hardening Mapping

- HOWTO-011: 見出し・Outline・本文のEvidence Strengthを同期し、条件付きでも検索語を保持する。
- QA-004: FAQを検索者の自然な疑問文へ正規化し、類似概念を分離する。
- Creator公開前にFreshness、Promise、Numeric、Concept、Internal Link Semantic、Output Syncを一括検査する。
- Writer専用のBefore/After、Winner Query、Search Console判定は導入しない。


---
## SOURCE: shared/patterns/answer-first-pattern.md

# Answer First Pattern

検索者の中心疑問への短い答えを導入の早い位置へ置き、その後に条件・例外・手順を説明する。確認できない数値を前出ししない。

## v2.4 Evidence-bound Answer First

前出しする結論は、本文で説明済みかつ公式・一次情報または確定した実記事事実で裏付けられるものに限る。Search Console需要、第三者記事、未確認仕様、健康・安全の推測をAnswer Firstへ昇格しない。


---
## SOURCE: shared/patterns/dynamic-claim-safe-rewrite-pattern.md

# Dynamic Claim Safe Rewrite Pattern

## Use when

価格、送料、割引、期間、アプリ仕様、UI、提供条件を現在の一次情報で確認できないとき。

## Unsafe

- 公式サイトが最安値
- 数日から数週間で戻ることが多い
- この機能は存在しない

## Safe transformation

- 現在の価格・キャンペーンを公式サイトで確認してください
- 一時的な仕様変更や不具合の可能性もあるため公式案内を確認してください
- 利用環境やバージョンで異なるため、現在の公式設定案内を確認してください

具体的主張を曖昧な断定へ置換せず、確認行動を明示する。


---
## SOURCE: shared/patterns/evidence-publication-boundary-pattern.md

# Evidence Publication Boundary Pattern

変動する製品仕様・価格・制度・効果は、公式または一次情報で現在性を確認できた範囲だけPUBLIC_OKにする。複数第三者情報のみはUSER_DECISION、出典不明や矛盾はINTERNAL_REJECTとする。


---
## SOURCE: shared/patterns/expectation-alignment-pattern.md

# Expectation Alignment Pattern

タイトル・メタ・導入で約束した要素は本文で実際に提供する。本文にない「体験談」「3選」「賃貸OK」などを追加しない。約束不足は本文補強、過剰約束はタイトル縮小で解消する。


---
## SOURCE: shared/patterns/faq-query-normalization-pattern.md

# QA-004 FAQ検索疑問文正規化

## 目的
FAQを本文の言い換えではなく、検索者が実際に入力・発話しやすい疑問文へ変換し、残存不安を直接解消する。

## 必須ルール
1. 質問文は症状・場面・目的が分かる自然な日本語にする。
2. 製品内用語より、読者が観察する状態を優先する。
3. 複数の似た機能・概念を一問で混同しない。必要なら状態別に分けて説明する。
4. 回答は本文のEvidence Boundaryを超えず、新事実を無根拠に追加しない。
5. FAQ数・番号・本文中の参照先を最終出力とJSONで同期する。

## 推奨例
- × 閉じても再生されるのは？
- ○ YouTubeの画面を離れても再生が続くのはなぜですか？

## Validation
質問の自然さ、検索意図一致、概念分離、Evidence整合を確認し、不一致はVAL-FAQ-QUERY-001とする。


---
## SOURCE: shared/patterns/freshness-qualification-pattern.md

# Freshness Qualification Pattern

変動仕様は確認日を持ち、古い既存本文をそのまま最新情報として扱わない。現在確認できない場合は日付を明示して限定表現にするか、USER_DECISIONへ送る。


---
## SOURCE: shared/patterns/gap-completion-pattern.md

# Gap Completion Pattern

SERP共通事項のうち、検索意図上重要で、自記事に不足し、Evidenceが十分なものだけを補う。上位記事にあるだけの項目は追加しない。


---
## SOURCE: shared/patterns/howto-evidence-strength-heading-pattern.md

# HOWTO-011 Evidence Strengthを維持した見出し生成

## 目的
HOWTO記事で、見出しが本文より強い断定・保証・適用範囲を示す事故を防ぎつつ、検索語と手順の対象を保持する。

## 必須ルール
1. H1/H2/H3の断定度は、直下本文のEvidence Strengthを超えてはならない。
2. バージョン・機種・地域・契約・権限等に依存する手順は、見出しにも条件を残す。
3. 条件だけを書いた抽象見出しにせず、検索者が探す対象語・操作語を保持する。
4. 非公式・迂回・将来変更され得る手順を標準手順として断定しない。

## 推奨例
- × 方法1：ローカルアカウントを作成する方法
- ○ 方法1：初期セットアップ中にローカルアカウントを作成する方法（利用できるWindows環境）
- × 利用できる場合がある方法
- ○ 初期セットアップ時に利用できるローカルアカウント作成方法

## Validation
見出し、Outline、本文、FAQ、JSON要約のEvidence Strengthを横断照合し、不一致はVAL-HEADING-EVIDENCE-001とする。


---
## SOURCE: shared/patterns/internal-link-role-separation-pattern.md

# Internal Link Role Separation Pattern

内部リンクは読者の次の疑問に答える場合だけ採用する。採用候補すべてに対して役割分担、クエリ重複、カニバリ可能性を同じ基準で確認する。類似記事の存在だけで採用または統合を断定しない。


---
## SOURCE: shared/patterns/low-sample-title-control-pattern.md

# Low Sample Title Control Pattern

LOW_SAMPLEではCTR 0%等を原因断定に使わず、タイトルの主意図を変更しない。

PUBLIC_OKは誤字、表記統一、過剰表現除去、本文との不整合修正、既存主意図を維持した軽微追加に限定する。
主クエリや読者層を変える大幅案はUSER_DECISIONとし、次回計測で再評価する。


---
## SOURCE: shared/patterns/natural-japanese-pattern.md

# Natural Japanese Pattern

SEO語の連結より自然な助詞と読みやすさを優先する。固有名詞＋一般名詞の不自然な連結を避ける。例: 「LINEアルバム上限」ではなく「LINEアルバムの上限」。ただし自然な複合語まで機械的に分割しない。


---
## SOURCE: shared/patterns/scope-alignment-pattern.md

# Scope Alignment Pattern

タイトル・メタ・見出しは本文が扱う症状・対象・プラットフォームの範囲を超えてはならない。隣接意図を拾う場合は本文に十分な回答があることを先に確認する。


---
## SOURCE: shared/patterns/serp-gap-report-pattern.md

# SERP Gap Report v2.1

SERP Gap Reportは、修正案の前に利用者へ示す短い比較要約である。診断レポートではない。

表示する内容:
- 比較できたページ数（実測できた場合のみ）
- 現在の記事で十分に扱えている強み
- 検索意図上重要で不足または弱かった点
- Gapごとの重要度（★1〜5）
- 今回補う点
- 今回補わない点と簡潔な理由
- 修正決定までの短いDecision Trace

## 定量表示ルール

- `比較10件`、`8/10件`などは、実際に個別確認したページ数と掲載数だけを書く。
- 正式順位を確認できない場合は「確認できた上位ページ5件」のように事実どおり表現する。
- 件数を数えていない場合は数値を出さない。推測値、概算値、慣用的な「上位10件」を作らない。
- 競合URL一覧は利用者へ表示しない。

## Gap重要度

重要度は次の4要素を統合して1〜5で決定する。
1. Search Consoleで需要が確認できるか。
2. 確認済みSERPで共通して扱われているか。
3. 自記事で不足・弱いか。
4. 公開に必要なEvidenceがあるか。

- ★★★★★: 中心意図で需要・SERP共通性・自記事不足が明確。優先対応。
- ★★★★☆: 重要な副次意図で不足が明確。原則対応。
- ★★★☆☆: 有用だが中心意図ではない。記事構成とEvidenceを見て判断。
- ★★☆☆☆: 補助的。今回見送り可能。
- ★☆☆☆☆: 関連が弱い、別意図、または採用価値が低い。

Evidence不足の項目は重要度が高くてもPUBLIC_OKへは昇格させず、USER_DECISIONまたはINTERNAL_REJECTとする。

## Decision Trace

利用者向けDecision Traceは3〜5行の短い流れにする。例:
- Search Consoleで「追加できない」の需要を確認
- 確認した上位8件中6件が原因と対処を扱う
- 現在記事では回答が弱い
- 公式根拠がある範囲だけ公開OKへ反映

内部スコア、Evidenceコード、監査ログ、生の思考過程は表示しない。


---
## SOURCE: shared/patterns/terminology-unit-consistency-pattern.md

# Terminology and Unit Consistency Pattern

同一概念は記事内で同じ用語・単位に統一する。写真と動画を混在させる場合に「枚」を一括適用しない。公式用語、読者向け表現、補足説明の関係を明確にする。


---
## SOURCE: shared/patterns/title-semantic-alignment-pattern.md

# Title Semantic Alignment Pattern

- 数値は上限値・比較値・効果量のどれかを特定する。
- 動詞は本文で実現できる行為だけを使う。
- NG: 「写真1000枚を増やす」「上限を増やす」（本文が不可能と説明）。
- OK: 「上限は1,000枚」「上限に達したときの対処法」。


---
## SOURCE: shared/patterns/winner-query-protection-pattern.md

# Winner Query Protection Pattern

順位・CTRが良好な主要クエリをタイトル・メタから根拠なく削除しない。勝ちクエリを保護し、修正は明確な事実誤認、安全性問題、期限切れ、本文との不一致がある場合に限定する。Low Coverage時は未捕捉クエリを推測して大幅変更しない。


---
## SOURCE: shared/patterns/ymyl-safety-pattern.md

# YMYL Safety Pattern

健康・医療・金融・法律・安全では、検索需要より安全上必要な注意を優先する。「十分」「改善」「効果」などは対象・根拠・個人差を確認し、過度な断定を避ける。

## v2.4 conditional safety claims

食品安全では調理直後、放置時間、保存状態を区別し、再加熱による無条件の安全保証を禁止する。身体症状と超自然的原因の因果づけは、免責事項の有無にかかわらず禁止する。


---
## SOURCE: shared/platform/END_TO_END_WORKFLOW.md

# End-to-End Workflow v1.0

1. SBM discovers or receives a problem and creates a Case when diagnosis or multi-step treatment is required.
2. SBM builds an Evidence Package and sends a Doctor request.
3. Doctor returns diagnosis and one or more non-executable referrals.
4. SBM validates routing, Workflow Lock, evidence, dependencies, and user approval requirements.
5. SBM issues Writer, Creator, or Merge treatment requests.
6. The specialist returns a treatment result to SBM.
7. The user applies approved changes and SBM records publication separately.
8. SBM measures at 7/14/21/28 days and longer where required.
9. SBM closes the Case or requests Doctor re-examination.

Daily low-risk Writer improvements may bypass Doctor. Complex, failed, declining, cannibalized, merge, deletion, noindex, and new-article cases should use Doctor routing.


---
## SOURCE: shared/platform/PRODUCT_RESPONSIBILITIES.md

# Product Responsibility Boundary

- Doctor never edits or dispatches directly to another specialist.
- Writer never creates a separate new-article identity unless SBM issues a Creator path.
- Creator never silently edits existing articles; it returns follow-up referrals.
- Merge never directly deletes, redirects, noindexes, or publishes.
- SBM does not replace specialist SEO/editorial judgement; it validates, stores, routes, and measures.
- Shared is the only canonical source for common contracts, enums, and cross-product rules.


---
## SOURCE: shared/platform/README.md

# CREATOR Shared Snapshot Source

Generated from Shared 3.3.0 during product integration. This directory defines scope; product release tooling generates the final copied snapshot and content hash.


---
## SOURCE: shared/platform/SNAPSHOT_MANIFEST.json

```json
{
  "shared_version": "3.3.0",
  "snapshot_for": "CREATOR",
  "platform_version": "1.0",
  "included_paths": [
    "contracts/common/common-envelope-v1.schema.json",
    "contracts/creator",
    "contracts/platform/publication-result-v1.schema.json",
    "contracts/platform/platform-error-v1.schema.json",
    "enums/product-code.json",
    "enums/result-status.json",
    "enums/treatment-type.json",
    "enums/case-status.json",
    "enums/priority.json"
  ],
  "excluded_products": [
    "DOCTOR_RUNTIME",
    "WRITER_RUNTIME",
    "MERGE_RUNTIME"
  ],
  "compatible_product_versions": [
    "1.6.x"
  ]
}

```

---
## SOURCE: shared/platform/SNAPSHOT_SCOPE.json

```json
{
  "target_product": "creator",
  "source_version": "3.3.0",
  "included_paths": [
    "contracts/common",
    "contracts/creator",
    "contracts/platform",
    "knowledge",
    "validation",
    "patterns"
  ],
  "status": "SCOPE_DEFINED"
}

```

---
## SOURCE: shared/platform/contracts/common-envelope-v1.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": true,
  "required": [
    "envelope",
    "payload"
  ],
  "properties": {
    "envelope": {
      "type": "object",
      "required": [
        "platform",
        "platform_version",
        "contract_name",
        "contract_version",
        "message_type",
        "message_id",
        "correlation_id",
        "created_at",
        "source_product",
        "target_product",
        "shared_version"
      ],
      "properties": {
        "platform": {
          "const": "SIMS_EDITORIAL_PLATFORM"
        },
        "platform_version": {
          "type": "string"
        },
        "contract_name": {
          "type": "string"
        },
        "contract_version": {
          "type": "string"
        },
        "message_type": {
          "enum": [
            "REQUEST",
            "RESULT",
            "EVENT",
            "ERROR",
            "ACKNOWLEDGEMENT"
          ]
        },
        "message_id": {
          "type": "string",
          "minLength": 1
        },
        "correlation_id": {
          "type": "string",
          "minLength": 1
        },
        "causation_id": {
          "type": [
            "string",
            "null"
          ]
        },
        "created_at": {
          "type": "string"
        },
        "source_product": {
          "type": "object"
        },
        "target_product": {
          "type": "object"
        },
        "shared_version": {
          "type": "string"
        },
        "locale": {
          "type": "string"
        },
        "timezone": {
          "type": "string"
        }
      }
    },
    "payload": {
      "type": "object"
    }
  }
}

```

---
## SOURCE: shared/platform/contracts/creator-treatment-request-v1.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": true,
  "required": [
    "envelope",
    "payload"
  ],
  "properties": {
    "envelope": {
      "type": "object",
      "required": [
        "platform",
        "platform_version",
        "contract_name",
        "contract_version",
        "message_type",
        "message_id",
        "correlation_id",
        "created_at",
        "source_product",
        "target_product",
        "shared_version"
      ],
      "properties": {
        "platform": {
          "const": "SIMS_EDITORIAL_PLATFORM"
        },
        "platform_version": {
          "type": "string"
        },
        "contract_name": {
          "const": "SIMS_CREATOR_TREATMENT_REQUEST_V1"
        },
        "contract_version": {
          "type": "string"
        },
        "message_type": {
          "enum": [
            "REQUEST",
            "RESULT",
            "EVENT",
            "ERROR",
            "ACKNOWLEDGEMENT"
          ]
        },
        "message_id": {
          "type": "string",
          "minLength": 1
        },
        "correlation_id": {
          "type": "string",
          "minLength": 1
        },
        "causation_id": {
          "type": [
            "string",
            "null"
          ]
        },
        "created_at": {
          "type": "string"
        },
        "source_product": {
          "type": "object"
        },
        "target_product": {
          "type": "object"
        },
        "shared_version": {
          "type": "string"
        },
        "locale": {
          "type": "string"
        },
        "timezone": {
          "type": "string"
        }
      }
    },
    "payload": {
      "type": "object",
      "required": [
        "case_id",
        "treatment_request_id",
        "draft_article_id",
        "treatment_type",
        "article_identity",
        "objective",
        "evidence"
      ],
      "additionalProperties": true,
      "properties": {
        "case_id": {},
        "treatment_request_id": {},
        "draft_article_id": {},
        "treatment_type": {},
        "article_identity": {},
        "objective": {},
        "evidence": {}
      }
    }
  },
  "title": "SIMS_CREATOR_TREATMENT_REQUEST_V1"
}

```

---
## SOURCE: shared/platform/contracts/creator-treatment-result-v1.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": true,
  "required": [
    "envelope",
    "payload"
  ],
  "properties": {
    "envelope": {
      "type": "object",
      "required": [
        "platform",
        "platform_version",
        "contract_name",
        "contract_version",
        "message_type",
        "message_id",
        "correlation_id",
        "created_at",
        "source_product",
        "target_product",
        "shared_version"
      ],
      "properties": {
        "platform": {
          "const": "SIMS_EDITORIAL_PLATFORM"
        },
        "platform_version": {
          "type": "string"
        },
        "contract_name": {
          "const": "SIMS_CREATOR_TREATMENT_RESULT_V1"
        },
        "contract_version": {
          "type": "string"
        },
        "message_type": {
          "enum": [
            "REQUEST",
            "RESULT",
            "EVENT",
            "ERROR",
            "ACKNOWLEDGEMENT"
          ]
        },
        "message_id": {
          "type": "string",
          "minLength": 1
        },
        "correlation_id": {
          "type": "string",
          "minLength": 1
        },
        "causation_id": {
          "type": [
            "string",
            "null"
          ]
        },
        "created_at": {
          "type": "string"
        },
        "source_product": {
          "type": "object"
        },
        "target_product": {
          "type": "object"
        },
        "shared_version": {
          "type": "string"
        },
        "locale": {
          "type": "string"
        },
        "timezone": {
          "type": "string"
        }
      }
    },
    "payload": {
      "type": "object",
      "required": [
        "case_id",
        "treatment_request_id",
        "treatment_result_id",
        "draft_article_id",
        "result_status"
      ],
      "additionalProperties": true,
      "properties": {
        "case_id": {},
        "treatment_request_id": {},
        "treatment_result_id": {},
        "draft_article_id": {},
        "result_status": {}
      }
    }
  },
  "title": "SIMS_CREATOR_TREATMENT_RESULT_V1"
}

```

---
## SOURCE: shared/platform/contracts/platform-error-v1.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": true,
  "required": [
    "envelope",
    "payload"
  ],
  "properties": {
    "envelope": {
      "type": "object",
      "required": [
        "platform",
        "platform_version",
        "contract_name",
        "contract_version",
        "message_type",
        "message_id",
        "correlation_id",
        "created_at",
        "source_product",
        "target_product",
        "shared_version"
      ],
      "properties": {
        "platform": {
          "const": "SIMS_EDITORIAL_PLATFORM"
        },
        "platform_version": {
          "type": "string"
        },
        "contract_name": {
          "const": "SIMS_PLATFORM_ERROR_V1"
        },
        "contract_version": {
          "type": "string"
        },
        "message_type": {
          "enum": [
            "REQUEST",
            "RESULT",
            "EVENT",
            "ERROR",
            "ACKNOWLEDGEMENT"
          ]
        },
        "message_id": {
          "type": "string",
          "minLength": 1
        },
        "correlation_id": {
          "type": "string",
          "minLength": 1
        },
        "causation_id": {
          "type": [
            "string",
            "null"
          ]
        },
        "created_at": {
          "type": "string"
        },
        "source_product": {
          "type": "object"
        },
        "target_product": {
          "type": "object"
        },
        "shared_version": {
          "type": "string"
        },
        "locale": {
          "type": "string"
        },
        "timezone": {
          "type": "string"
        }
      }
    },
    "payload": {
      "type": "object",
      "required": [
        "error_code",
        "severity",
        "recoverable",
        "message"
      ],
      "additionalProperties": true,
      "properties": {
        "error_code": {},
        "severity": {},
        "recoverable": {},
        "message": {}
      }
    }
  },
  "title": "SIMS_PLATFORM_ERROR_V1"
}

```

---
## SOURCE: shared/platform/contracts/publication-result-v1.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": true,
  "required": [
    "envelope",
    "payload"
  ],
  "properties": {
    "envelope": {
      "type": "object",
      "required": [
        "platform",
        "platform_version",
        "contract_name",
        "contract_version",
        "message_type",
        "message_id",
        "correlation_id",
        "created_at",
        "source_product",
        "target_product",
        "shared_version"
      ],
      "properties": {
        "platform": {
          "const": "SIMS_EDITORIAL_PLATFORM"
        },
        "platform_version": {
          "type": "string"
        },
        "contract_name": {
          "const": "SIMS_PUBLICATION_RESULT_V1"
        },
        "contract_version": {
          "type": "string"
        },
        "message_type": {
          "enum": [
            "REQUEST",
            "RESULT",
            "EVENT",
            "ERROR",
            "ACKNOWLEDGEMENT"
          ]
        },
        "message_id": {
          "type": "string",
          "minLength": 1
        },
        "correlation_id": {
          "type": "string",
          "minLength": 1
        },
        "causation_id": {
          "type": [
            "string",
            "null"
          ]
        },
        "created_at": {
          "type": "string"
        },
        "source_product": {
          "type": "object"
        },
        "target_product": {
          "type": "object"
        },
        "shared_version": {
          "type": "string"
        },
        "locale": {
          "type": "string"
        },
        "timezone": {
          "type": "string"
        }
      }
    },
    "payload": {
      "type": "object",
      "required": [
        "case_id",
        "publication_result_id",
        "treatment_result_ids",
        "publication_status"
      ],
      "additionalProperties": true,
      "properties": {
        "case_id": {},
        "publication_result_id": {},
        "treatment_result_ids": {},
        "publication_status": {}
      }
    }
  },
  "title": "SIMS_PUBLICATION_RESULT_V1"
}

```

---
## SOURCE: shared/platform/enums/case-status.json

```json
{
  "name": "case-status",
  "version": "1.0",
  "values": [
    "CASE_CREATED",
    "DOCTOR_DIAGNOSIS_PENDING",
    "DOCTOR_DIAGNOSED",
    "TREATMENT_REVIEW_PENDING",
    "TREATMENT_REQUEST_READY",
    "WRITER_REQUEST_READY",
    "WRITER_IN_PROGRESS",
    "CREATOR_REQUEST_READY",
    "CREATOR_IN_PROGRESS",
    "MERGE_REQUEST_READY",
    "MERGE_IN_PROGRESS",
    "TREATMENT_RESULT_RECEIVED",
    "USER_DECISION_REQUIRED",
    "PUBLICATION_PENDING",
    "PUBLICATION_CONFIRMED",
    "MONITORING",
    "REEXAMINATION_PENDING",
    "COMPLETED",
    "WORKFLOW_LOCKED",
    "EVIDENCE_INSUFFICIENT",
    "CONTRACT_VALIDATION_FAILED",
    "TREATMENT_FAILED",
    "PUBLICATION_VERIFICATION_REQUIRED",
    "MONITORING_DATA_INSUFFICIENT",
    "CANCELLED"
  ]
}

```

---
## SOURCE: shared/platform/enums/priority.json

```json
{
  "name": "priority",
  "version": "1.0",
  "values": [
    "CRITICAL",
    "HIGH",
    "MEDIUM",
    "LOW",
    "MONITOR"
  ]
}

```

---
## SOURCE: shared/platform/enums/product-code.json

```json
{
  "name": "product-code",
  "version": "1.0",
  "values": [
    "SBM",
    "DOCTOR",
    "WRITER",
    "CREATOR",
    "MERGE",
    "SHARED"
  ]
}

```

---
## SOURCE: shared/platform/enums/result-status.json

```json
{
  "name": "result-status",
  "version": "1.0",
  "values": [
    "SUCCESS",
    "PARTIAL_SUCCESS",
    "NO_ACTION",
    "USER_DECISION_REQUIRED",
    "EVIDENCE_INSUFFICIENT",
    "NOT_APPLICABLE",
    "VALIDATION_FAILED",
    "FAILED"
  ]
}

```

---
## SOURCE: shared/platform/enums/treatment-type.json

```json
{
  "name": "treatment-type",
  "version": "1.0",
  "values": [
    "WRITER_PARTIAL_REWRITE",
    "WRITER_FULL_REWRITE",
    "WRITER_CTR_OPTIMIZATION",
    "WRITER_CONTENT_UPDATE",
    "WRITER_INTENT_ALIGNMENT",
    "WRITER_INTERNAL_LINK",
    "CREATOR_NEW_ARTICLE",
    "CREATOR_INTENT_SPLIT",
    "CREATOR_TOPIC_GAP",
    "CREATOR_SUPPORTING_ARTICLE",
    "MERGE_CONTENT_CONSOLIDATION",
    "MERGE_CANNIBALIZATION_RESOLUTION",
    "MERGE_ROLE_SEPARATION",
    "MERGE_REDIRECT_PLAN",
    "MERGE_NOINDEX_PLAN",
    "MERGE_DELETE_PLAN",
    "MONITOR_ONLY",
    "NO_ACTION",
    "USER_DECISION"
  ]
}

```

---
## SOURCE: shared/quality/COPY_READY_OUTPUT_STANDARD_V2.md

# Copy-ready Output Standard v2

公開OKのAfterは、プレースホルダー、内部注釈、未確認断定、作業指示の混入がない完成原稿でなければならない。BeforeとAfterは同一の編集単位で対応し、利用者が追加のSEO判断をせず置換できること。


---
## SOURCE: shared/quality/EDITORIAL_QA_CONTRACT_V1.md

# SIMS Editorial QA Contract v1

## 共通判定

- PASS
- PASS_WITH_WARNING
- PASS_WITH_MINOR_FIX
- PASS_WITH_REQUIRED_FIX
- FAIL

## 共通原則

- 作成担当と評価担当を論理分離する。
- QAは安全な局所修正のみ行う。
- 修正前後と判定履歴を保存する。
- 最大再評価回数を制限する。
- 保護対象を変更しない。
- Required Fixが残る成果物を公開可能としない。

## 製品別Adapter

WriterはWinner Query、既存記事保全、Before/Afterを追加評価する。Creatorは新規記事のEvidence、構成、HTML完成度を追加評価する。共通Contract自体には製品固有フィールドを必須化しない。


---
## SOURCE: shared/quality/EVIDENCE_DECISION_POLICY_V2.md

# Evidence Decision Policy V2

HIGH evidence may be PUBLIC_OK after QA. MEDIUM evidence requires calibrated wording. LOW evidence is USER_DECISION. NONE is INTERNAL_REJECT. Search demand and competitor repetition are not factual proof.


---
## SOURCE: shared/quality/FOUR_LAYER_ARCHITECTURE_V2.md

# Shared Editorial Knowledge Four-Layer Architecture

1. `knowledge/`: 安定した編集知識・原則
2. `strategy/`: 問題から編集方針を選ぶ判断規則
3. `evidence/`: 出典階層・信頼度・鮮度・主張境界
4. `patterns/`: 再利用可能な編集実行パターン

Knowledgeは事実、Strategyは選択、Evidenceは公開上限、Patternは実行方法を担当する。製品固有UIはSharedへ置かない。


---
## SOURCE: shared/quality/KNOWLEDGE_CONFIDENCE_FRESHNESS_V2.md

# Knowledge Confidence and Freshness v2.0

## Purpose
公開OKは「情報が見つかった」だけでは決めない。出典階層、知識信頼度、最終確認日を統合して判定する。

## Evidence source hierarchy
1. OFFICIAL — 公式ヘルプ、公式仕様、公式告知
2. PRIMARY — 法令原文、研究原著、当事者一次資料
3. MULTIPLE_THIRD_PARTY — 独立した複数の信頼できる二次資料
4. SINGLE_THIRD_PARTY — 単独の二次資料
5. COMMUNITY — 掲示板、SNS、体験談
6. UNKNOWN — 出典不明

## Publication ceiling
- OFFICIAL / PRIMARY + current: PUBLIC_OK候補
- MULTIPLE_THIRD_PARTY: 原則USER_DECISION。公式確認なしで製品仕様を断定しない
- SINGLE_THIRD_PARTY / COMMUNITY: USER_DECISIONまたはINTERNAL_REJECT
- stale / contradicted / UNKNOWN: INTERNAL_REJECT

## Metadata
`source_level`, `verified_at`, `max_age_days`, `knowledge_confidence`, `contradicted` を内部監査に保持する。通常利用者にはスコアを表示しない。


---
## SOURCE: shared/quality/LEARNING_REGISTRY_POLICY.md

# Learning Registry Policy v1.0

## Purpose

実記事試験のフィードバックを、即時の個別修正と製品共通の学習に分離し、同じ議論とリリースの繰り返しを防ぎます。

## Mandatory order

`Observe → Classify → Existing-rule check → Decide → Implement if required → Regress → Close`

修正案を先に作り、後から分類してはいけません。

## Classification authority

- ARTICLE_SPECIFIC: 記事へ反映可能。Shared更新なし。
- PATTERN_CANDIDATE: Quality Pattern Libraryへの昇格審査。
- MAPPING_DEFECT: Shared正本は変えず、配布経路を修正。
- VALIDATION_DEFECT: 既存ルールを最終QAへ接続し回帰テストを追加。
- PREFERENCE_ONLY: 製品変更なし。

## State transition

`NEW → TRIAGED → ACCEPTED/REJECTED/DUPLICATE → IMPLEMENTED → VERIFIED → CLOSED`

ARTICLE_SPECIFICとPREFERENCE_ONLYは、決定理由を記録したうえで直接CLOSEDにできます。

## Promotion boundary

Quality Patternへ昇格するには、次のいずれかが必要です。

- 異なる2記事以上で再発
- 1件でも安全性、事実性、Contractへ重大な影響
- 既存ゲートの明確な盲点

## No-release-noise rule

記事固有の修正、表現上の好み、既存ルールで正常に処理できたケースだけでは新バージョンを作りません。


---
## SOURCE: shared/quality/OPERATIONAL_LEARNING_PROMOTION_POLICY.md

# Operational Learning Promotion Policy

## Decision

運用試験で得た知見は、毎回Sharedへ無条件追加するのではなく、再利用性と既存ルールの有無を確認して昇格します。

## Classification

- **ARTICLE_SPECIFIC**: 固有名詞、現在値、URL、記事固有の不足。Sharedへ追加しない。
- **PATTERN_CANDIDATE**: 複数記事で再発し得る編集パターン。既存ルールを照合する。
- **MAPPING_DEFECT**: Sharedには存在するが製品で適用されていない。Mapping/Runtimeを修正する。
- **VALIDATION_DEFECT**: ルールは適用済みだが最終出力を通過した。Validationとテストを修正する。
- **PREFERENCE_ONLY**: 複数の自然な正解があり、品質違反ではない。新規ルール化しない。

## Promotion Threshold

次のいずれかを満たす場合に共通Patternへ昇格できます。

1. 異なる2記事以上で同種の問題が再発した
2. 1回でも安全性・事実性・契約整合へ重大な影響を与える
3. 既存品質ゲートの明確な盲点を示した

## Ownership

- Shared: product-neutral rule and canonical pattern
- Writer Mapping: existing-article editing application
- Creator Mapping: new-article planning application
- Product Runtime: execution order and contract-specific behavior


---
## SOURCE: shared/quality/PUBLICATION_INTEGRITY_STANDARD_V2_3.md

# Publication Integrity Standard v2.3

## Mandatory gates

PUBLIC_OKへ入れる変更は、次をすべて満たす。

1. Official/Freshness Gate
2. Marketing Claim Gate
3. Affiliate CTA Gate
4. FAQ Consistency Gate
5. Cross-component Consistency Gate
6. Publication/JSON Synchronization Gate

## Failure routing

- 現在有効な一次情報で確認済み: PUBLIC_OK候補
- 変動情報を第三者情報だけで確認: USER_DECISION以下
- 推測、未確認、不一致、古い可能性: INTERNAL_REJECTまたは修正

## Marketing claims

「最安値」は比較対象と確認時点を明示できる場合だけ使用する。公式価格を確認しただけでは市場最安値を意味しない。

## Correction requests

指定箇所の局所修正では、対象外を再設計しない。修正文、reason、change_summary、JSON全体を同期して再出力する。


---
## SOURCE: shared/quality/PUBLICATION_QA_CANONICAL_OUTPUT_v1.3.8.md

# Publication QA Canonical Output v1.3.8

## Machine contract

- `changes[].component` only; no `target`.
- `meta_description` only; no `description` or `seo_description`.
- `publication_qa.contract = SIMS_EDITORIAL_QA_V1`.
- `auto_fixes`, `review_trace`, and `unresolved_findings` are structured arrays.
- Empty strings are forbidden. Omit unknown optional values.
- Unchanged components never appear in `changes[]`.
- Candidate-level internal-link decisions belong in `internal_link_evaluation`.
- An unresolved finding forbids final `PASS`; use `PASS_WITH_WARNING` when publishable.

## Reviewer precision

Without explicit evidence, do not publish absolute, causal, generalized numeric, or subjective claims such as complete coverage, guaranteed resolution time, universal multipliers, fixed usage percentages, or claims that different errors are the same.

## User-facing language

Use Japanese labels in prose. Show the English code only at first use, in parentheses. Keep machine codes unchanged inside JSON.


---
## SOURCE: shared/quality/PUBLICATION_VISIBILITY_POLICY_V2.md

# Publication Visibility Policy v2

利用者向け表示は、公開可否を示す一文、公開OK、必要時の利用者判断、必要時の内部リンク結果一文、Contract JSONに限定する。

公開OKの説明は、読者にとって何が明確・正確・安全になるかを平易な一文だけで示す。SEO診断、文字数基準、SERP、Evidence階層、Validationを表示しない。

内部リンク候補が全件不採用なら「今回は追加できる内部リンクはありません。」だけを表示する。候補単位の評価は内部監査に保持する。


---
## SOURCE: shared/quality/QUALITY_PATTERN_LIBRARY.md

# SIMS Quality Pattern Library v1.0

## Purpose

運用試験で発見した再発可能な品質問題を、記事固有の修正から切り離して共通ルールへ昇格するための正本です。
同じ指摘を別記事で繰り返さないことを目的とし、SIMS WriterとSIMS Article Creatorは製品別Mappingを通じて適用します。

## Finding Classification Codes

- ARTICLE_SPECIFIC
- PATTERN_CANDIDATE
- MAPPING_DEFECT
- VALIDATION_DEFECT
- PREFERENCE_ONLY

## Promotion Rule

運用試験の指摘は次の順に分類します。

1. 記事固有の事実・語句・URLであるか
2. 他ジャンル・他記事でも再発する可能性があるか
3. 既存Knowledge / Strategy / Evidence / Patternで既に防止できるか
4. 既存ルールで防止できない場合だけ、新規PatternまたはValidationへ昇格する
5. 昇格したルールには回帰テストを必須で紐付ける

## Canonical Pattern Registry

| ID | Pattern | Applies to | Canonical source | Required validation |
|---|---|---|---|---|
| QP-001 | Answer First | title / meta / introduction | `patterns/answer-first-pattern.md` | central answer appears early without unsupported claims |
| QP-002 | SERP Gap Adoption | headings / body / FAQ | `patterns/gap-completion-pattern.md` | Search Console demand + SERP intent + article gap |
| QP-003 | SERP Explainability | user output | `patterns/serp-gap-report-pattern.md` | measured scope only; no invented counts |
| QP-004 | Semantic Title Alignment | article title / SEO title | `patterns/title-semantic-alignment-pattern.md` | number, noun and verb form a true statement |
| QP-005 | Expectation Alignment | title / meta / introduction / body | `patterns/expectation-alignment-pattern.md` | every promise is fulfilled in body |
| QP-006 | Natural Japanese | all user-facing text | `patterns/natural-japanese-pattern.md` | no unnatural noun chains or keyword stuffing |
| QP-007 | Evidence Publication Boundary | factual changes | `patterns/evidence-publication-boundary-pattern.md` | volatile claims require official/primary evidence for PUBLIC_OK |
| QP-008 | YMYL Safety Priority | health / finance / legal / safety | `patterns/ymyl-safety-pattern.md` | safety outranks demand and CTR |
| QP-009 | Internal Link Role Separation | internal links | `patterns/internal-link-role-separation-pattern.md` | reader-next-question fit and overlap/cannibalization review |
| QP-010 | Terminology and Unit Consistency | title / meta / body / FAQ | `patterns/terminology-unit-consistency-pattern.md` | one concept uses one accurate unit and term |
| QP-011 | Scope Alignment | title / meta / headings | `patterns/scope-alignment-pattern.md` | do not expand into adjacent symptoms not handled by body |
| QP-012 | Freshness Qualification | volatile specifications | `patterns/freshness-qualification-pattern.md` | dated facts must be current or explicitly qualified |

## Operational Learning Record

新しい運用試験結果は次の形式で記録します。

- Observation: 発見した問題
- Generalizable rule: 記事を超えて適用できる規則
- Existing canonical rule: 既存ルールで防止できるか
- Action: no change / clarify / add pattern / add validation
- Regression fixture: 再発確認に使う代表ケース
- Product scope: Writer / Creator / Both

## No-Loop Rule

同一カテゴリの指摘が再発した場合、個別記事の文言修正だけで終了してはいけません。

- Canonical ruleが存在しない: Sharedへ昇格する
- Canonical ruleが存在するが未適用: Product MappingまたはRuntime接続を修正する
- Canonical ruleが適用済みだが漏れた: Validationと回帰テストを修正する
- 単なる好み・複数正解: 新規ルールを増やさず、記事固有判断として終了する

## Release Gate

Sharedルールの追加・変更は、次を満たすまで製品リリースへ反映しません。

- Pattern Registry更新
- Writer / Creator Mapping境界確認
- 回帰テスト追加
- Writer用Scoped Snapshot再生成
- 既存ContractとVisibility Policyへの非干渉確認


## Learning Registry Connection (v2.2.0)

すべての実記事Learningは `learning/LEARNING_REGISTRY.json` で追跡し、Pattern Libraryへの昇格前に既存ルール照合を行います。
採用・却下・重複・実装・検証の履歴は `learning/DECISION_LOG.md` に残します。

## v2.4 Real-article Validation Patterns

| ID | Pattern | Canonical source |
|---|---|---|
| QP-013 | Before Source Integrity | `validation/real-article-publication-validation.md` |
| QP-014 | Paste-ready After and JSON Synchronization | `validation/real-article-publication-validation.md` |
| QP-015 | Search Demand Is Not Factual Evidence | `evidence/search-demand-evidence-boundary.md` |
| QP-016 | Low Sample Title Control | `patterns/low-sample-title-control-pattern.md` |
| QP-017 | Winner Query Protection | `patterns/winner-query-protection-pattern.md` |
| QP-018 | Supernatural Health Causation Guard | `knowledge/supernatural-health-causation-safety.md` |
| QP-019 | Conditional Food Safety Claims | `knowledge/food-safety-conditional-claims.md` |
| QP-020 | Internal Link Destination Validation | `knowledge/internal-link-destination-validation.md` |
| QP-021 | Title Promise Alignment | `knowledge/title-promise-alignment.md` |


---
## SOURCE: shared/quality/REVIEWER_PRECISION_RULES_v1.3.7.md

# Reviewer Precision Rules v1.3.7

公開前品質確認は次を必須検出する。

1. LOW/MEDIUM Coverageで「大部分」「主因」「典型的」と断定しない。
2. 「増えている」「時代の新症状」など時系列主張は根拠なしで出さない。
3. 製品・機能と症状の因果を、本文根拠なしで結び付けない。
4. 別記事へ分離すると判断した意図を、FAQや見出しで再び本記事へ取り込まない。
5. 「正解」「必ず」「唯一」「完全解説」「5分で解決」は適用条件を確認し、必要なら緩和する。
6. `final_verdict=PASS`のときRequired Fixを残さない。


---
## SOURCE: shared/quality/USER_FACING_TERMINOLOGY_JA.md

# 利用者向け用語表示方針 v1.0

利用者向け本文は日本語を基本とする。内部コード、JSON列挙値、検証ルールIDは機械処理互換のため英語を維持する。

## 表示規則

- 初出: `改善推奨（IMPROVEMENT_RECOMMENDED）`
- 2回目以降: `改善推奨`
- 見出し: `取得クエリの網羅率`（必要な場合のみ `Query Coverage` を初出併記）
- 診断: `掲載順位を生かしたクリック改善機会（POSITION_OPPORTUNITY）`
- 検索意図: `検索意図とのずれ（Intent Gap）`
- 公開前工程: `公開前品質確認（Publication QA）`

JSONではコード値を変更しない。必要に応じて `*_label_ja` を追加し、利用者向け表示は日本語ラベルを使う。

## 禁止

- 英語コードだけを説明なしで利用者向け本文へ連続表示する。
- 同じ段落で日本語と英語を何度も併記する。
- JSONの列挙値を日本語へ置き換えて連携互換を壊す。


---
## SOURCE: shared/quality/final-publication-output-principles.md

# Final Publication Output Principles

1. Final output is derived from the last QA-reviewed draft, never the initial draft.
2. A publishable verdict and publishable content must agree.
3. Required-fix and fail states must suppress release content.
4. Auto-fixed components must be traceable.
5. Product-specific feedback contracts retain backward compatibility when QA metadata is added.


---
## SOURCE: shared/strategy/editorial-strategy-selection.md

# Editorial Strategy Selection

修正前に問題・原因・戦略を確定する。順位3位以下ではSERP比較を優先し、上位表示・低CTRでは検索結果表示を優先する。別意図は別記事候補として保持する。


---
## SOURCE: shared/strategy/problem-cause-strategy-map.md

# Problem Cause Strategy Map

- 上位・低CTR → 訴求不足 → CTR Presentation
- 深い順位・Supported Gapあり → 回答不足 → SERP Gap Completion
- Intent mismatch → 中心回答ずれ → Search Intent Realignment
- 深い順位・具体性不足 → Content Depth and Evidence
- 欠落なし → Preserve and Monitor


---
## SOURCE: shared/strategy/serp-gap-importance-policy.md

# SERP Gap Importance Policy v1.0

Gap重要度は、Search Console需要、確認済みSERP共通性、自記事不足、Evidenceの4要素で1〜5評価する。
Evidence不足は重要度が高くてもPUBLIC_OKへ昇格させない。
比較件数・掲載数は実測値のみ利用し、推測しない。
Decision Traceは利用者向けに3〜5行で要約し、内部思考や監査ログは含めない。


---
## SOURCE: shared/validation/common-editorial-validation.md

# Common Editorial Validation v1.0

| Code | Gate | Failure condition |
|---|---|---|
| VAL-FACT-001 | Fact | 数値・単位・期間・合計が矛盾する |
| VAL-EVIDENCE-002 | Evidence | 根拠範囲外の事実を追加する |
| VAL-CAUSAL-001 | Causality | 根拠なく因果を断定する |
| VAL-CONSISTENCY-001 | Consistency | セクション間で主張が矛盾する |
| VAL-ENTITY-001 | HTML | 二重Entity、文字化け、HTML破損がある |
| VAL-LINK-001 | Link | URL、タイトル、アンカー、プレースホルダーに欠陥がある |

公開判断に影響する違反だけをwarningまたはfailureとして出す。修正済みの指摘や単なる保留事項はinformationとして扱う。


## Release-scope checks
- VAL-SCOPE-ALIGNMENT-001
- VAL-DEVICE-PATH-001
- VAL-INTERNAL-LINK-OVERLAP-001


---
## SOURCE: shared/validation/creator-quality-hardening-validation.md

# Creator Quality Hardening Validation v2.5.0

Article Creatorの公開前に次を検証する。

- VAL-HEADING-EVIDENCE-001: H1/H2/H3/Outlineが本文より強い断定をしない。
- VAL-FRESHNESS-003: 「最新」「現在」「最新版」「○年最新」等に確認日・根拠がある。
- VAL-PROMISE-002: 「完全解決」「必ず」「一発」「5分で」等が本文で保証されている。
- VAL-NUMERIC-002: タイトル・導入・見出し・FAQ・本文の個数が一致する。
- VAL-FAQ-QUERY-001: FAQが自然な検索疑問文で、概念を混同していない。
- VAL-CONCEPT-002: 似た機能・制度・プランを状態・適用範囲ごとに分離する。
- VAL-LINK-SEMANTIC-002: 内部リンクを文字列一致ではなく読者の次の疑問と役割分担で評価する。
- VAL-OUTPUT-SYNC-002: HTML、記事情報、Outline、JSON、Learning Recordを同期する。

Blocking: Evidence/安全/中心主張/重大な手順誤り/公開値不整合。
Warning: 軽微なFreshness、補助FAQ、非中心的なリンク不足。


---
## SOURCE: shared/validation/editorial-strategy-validation.md

# Editorial Strategy Validation

- 修正候補より先に戦略が選択されていること
- 各修正が選択戦略の許可範囲に入ること
- Evidence不足の変更を戦略だけで公開OKへ昇格させないこと
- 内部戦略名を通常利用者へ表示しないこと


---
## SOURCE: shared/validation/evidence-contamination-validation.md

# Evidence Contamination Validation

Fail the publication package when a claim assigned to USER_DECISION or INTERNAL_REJECT also appears in PUBLIC_OK copy. Record `EVIDENCE-CONTAMINATION-001`, remove or reclassify the contaminated change, and preserve the trace internally.


---
## SOURCE: shared/validation/knowledge-confidence-validation.md

# Knowledge Confidence Validation

- OFFICIAL/PRIMARYかつcurrentでない仕様変更はPUBLIC_OKへ自動昇格させない。
- MULTIPLE_THIRD_PARTYは検索意図の発見には使えるが、製品仕様断定の公開根拠としてはUSER_DECISION上限。
- verified_atのない変動仕様はfreshness=unknownとする。
- contradictedまたはstaleはINTERNAL_REJECT。


---
## SOURCE: shared/validation/learning-registry-validation.md

# Learning Registry Validation

## VAL-LEARNING-001 Classification
すべての実記事Learningが5分類のいずれか1つを持つこと。

## VAL-LEARNING-002 Existing Rule Check
PATTERN_CANDIDATEを新規採用する前にQuality Pattern Libraryとの重複確認があること。

## VAL-LEARNING-003 Delivery Path
ACCEPTEDまたはIMPLEMENTEDの共通ルールが、対象製品のScoped SnapshotとRuntimeへ到達していること。

## VAL-LEARNING-004 Regression Fixture
MAPPING_DEFECTとVALIDATION_DEFECTには再発ケースを固定した回帰テストがあること。

## VAL-LEARNING-005 Closure
VERIFIED/CLOSEDには変更ファイルとテスト結果が記録されていること。

## VAL-LEARNING-006 No Preference Promotion
PREFERENCE_ONLYをQuality Patternへ昇格させないこと。


---
## SOURCE: shared/validation/natural-japanese-and-similarity-validation.md

# Natural Japanese and Similarity Reporting Validation

Version: 2.0.0

- `VAL-NATURAL-JAPANESE-001`: reject unnatural compressed noun chains in titles, metadata and user-facing reasons. Regenerate with natural particles and readable syntax.
- `VAL-SIMILARITY-WORDING-001`: when a similarity candidate is detected, require both the detection fact and a separate user-decision boundary for consolidation or differentiation.

These gates run after semantic, expectation and scope validation and before final UX output. They do not change Contract 4.2.


---
## SOURCE: shared/validation/publication-integrity-validation.md

# Publication Integrity Validation

FAIL conditions:

- 変動情報を現在の一次情報なしでPUBLIC_OKへ入れる
- 機能の不存在、期間、頻度、最安値を未検証で断定する
- 不確実な主張をFAQだけ修正し、CTA・導入・本文に残す
- リンク保護を理由にCTAを検証対象外とする
- 質問と回答が一致しないFAQを公開する
- 局所修正後の表示文とJSONが一致しない
- article title本体とサイト名付き最終SEOタイトルの長さを混同する

Required audit order:

1. dynamic claims
2. marketing claims
3. affiliate CTA
4. FAQ
5. cross-component search
6. final JSON synchronization

## v2.4 Real-article integrity extension

`validation/real-article-publication-validation.md` を最終ゲートとして追加する。
特に、実記事由来ではないBefore、要約After、前回提案文の混入、表示文とJSONの非同期はFAILとする。


---
## SOURCE: shared/validation/publication-pipeline-integrity-validation.md

# Publication Pipeline Integrity Validation

- VAL-QA-PIPE-001: prose PASS without structured publication QA is FAIL.
- VAL-QA-PIPE-002: final verdict and publishable state must agree.
- VAL-QA-PIPE-003: required-fix findings cannot coexist with PASS.
- VAL-QA-PIPE-004: review trace is required when Auto Fix is claimed.
- VAL-QA-PIPE-005: a winning exact query cannot be removed solely to satisfy title length.


---
## SOURCE: shared/validation/publication-qa-regression-validation.md

# Publication QA Regression Validation

1. 固定入力と元回答は登録後に変更しない。
2. 各ケースは期待初回判定、必須検出事項、許可Auto-Fix、期待最終判定を持つ。
3. 原文未登録ケースはFAILではなくSKIPとし、正式回帰合格数には含めない。
4. 新バージョンは全READYケースを実行し、前版との差分を記録する。


---
## SOURCE: shared/validation/publication-qa-validation.md

# Publication QA Validation

## Required Checks

1. 公開品質
2. 検索意図と主要回答
3. Winner Query Preservation
4. 既存資産の保全
5. 数値・論理・事実整合性
6. 内部リンクの意味と実装状態
7. 出力Contract
8. Validation自己整合性
9. YMYL・安全性

## Blocking Examples

- 明白な数値矛盾
- 本文とFAQの主要事実矛盾
- 体験・専門性の捏造
- 未確認リンクを実装済みとする表示
- 必須Contract欠落
- 重大欠陥をValidationがPASSと判定


---
## SOURCE: shared/validation/quality-pattern-library-validation.md

# Quality Pattern Library Validation

- VAL-QPL-REGISTRY-001: Registryにある全Canonical sourceが存在する。
- VAL-QPL-MAPPING-001: Writer MappingがQuality Pattern Libraryを必須参照する。
- VAL-QPL-PROMOTION-001: 新ルール追加時にPromotion classificationと回帰テストがある。
- VAL-QPL-NO-DUPLICATE-001: 同じ規則をKnowledge/Patternへ重複コピーせず正本を一つにする。
- VAL-QPL-NO-LOOP-001: 再発時は個別修正ではなくMapping/Validation defectとして処理する。


---
## SOURCE: shared/validation/rc2-final-integration-validation.md

# RC2 Final Integration Validation

- Contract 4.0 is the sole external output contract.
- Evidence publication boundary overrides strategy selection.
- MULTIPLE_THIRD_PARTY variable product specifications cannot be PUBLIC_OK.
- User-visible output contains only publication-ready changes and user decisions.
- Internal diagnostics, QA, SWLS, validation and rejected-link detail remain internal.


---
## SOURCE: shared/validation/real-article-publication-validation.md

# Real Article Publication Validation v2.4

実記事運用で公開可能な修正を一度で完成させるための最終検証正本です。

## VAL-REAL-001 Before Source Integrity

`before` は必ず依頼入力または取得済み実記事に存在する、変更前の全文でなければならない。
次の場合はその項目を `public_ok_changes` へ出力しない。

- 省略記号、要約、`以下略`、`…` を含む
- 前回提案のAfterをBeforeとして再利用している
- Writerが推測・補完した
- 実記事由来か判定できない
- 新規追加なのに既存文を捏造した

新規追加の標準表現は、対象に応じて次を使う。

- `（該当項目なし・新規追加）`
- `（FAQセクションなし・新規追加）`
- `（内部リンクなし・新規追加）`

## VAL-REAL-002 Paste-ready After

`after` は利用者がそのまま貼り付けられる完成文全文とする。作業指示、要約、差分説明、挿入指示だけを格納してはならない。

## VAL-REAL-003 Cross-output Synchronization

最終表示文、`publication_result.public_ok_changes`、`new_values`、`change_summary` は同じ最終状態を表さなければならない。局所修正のたびに全箇所を再同期する。

## VAL-REAL-004 Existing-state Reset

修正依頼を受けた際は、前回回答ではなく実記事の初期状態へ戻ってBeforeを確定する。実記事全文が欠ける場合は、該当コンポーネントのみ保留し、他の確定済み項目を出力できる。

## Required audit order

1. 実記事の変更前状態を確定
2. 変動情報と公式根拠を確認
3. タイトル・メタ・導入・本文・FAQ・CTAの意味整合を確認
4. Before全文を照合
5. After完成文を確認
6. 公開表示とJSONを同期
7. new_valuesとchange_summaryを同期
8. 最終出力


---
## SOURCE: shared/validation/release-final-quality-gates.md

# Release Final Quality Gates

Version: 2.0.0

The final publication gate runs after Strategy, Evidence, Progressive Editing and UX filtering.

Priority order:

1. Safety / YMYL
2. Fact and evidence
3. Content expectation alignment
4. Semantic naturalness
5. Search intent
6. CTR wording optimization

## Required gates

- `VAL-TITLE-SEMANTIC-001`: reject titles that join a numeric limit to an incompatible action (example: `1000枚を増やす`).
- `VAL-EXPECTATION-001`: every promise in title/meta must be supported by the article.
- `VAL-CONTENT-ALIGNMENT-001`: title, meta, introduction and body must describe the same answer scope.
- `VAL-YMYL-SAFETY-001`: necessary safety advice is not optional because demand is low.
- `VAL-BENEFIT-CLAIM-001`: adequacy and benefit claims require official/primary evidence or safer wording.

A blocking finding cannot be promoted by Editorial Strategy, SERP importance or CTR opportunity.
- `VAL-SCOPE-ALIGNMENT-001`: title/meta must not expand into adjacent intents explicitly excluded from the article scope.
- `VAL-DEVICE-PATH-001`: OS/vendor-dependent setting paths must be qualified or expressed as a settings-search instruction.
- `VAL-INTERNAL-LINK-OVERLAP-001`: every proposed internal link must pass role separation, query-overlap and cannibalization review using the same rule.


A blocking scope, device-path, or overlap finding cannot be promoted by SERP demand or CTR opportunity.

- `VAL-NATURAL-JAPANESE-001`: reject unnatural keyword-compressed Japanese such as `LINEアルバム上限`; prefer natural particles such as `LINEアルバムの上限`.
- `VAL-SIMILARITY-WORDING-001`: state `類似記事候補を検出しました` as the detection fact and leave integration/differentiation as a separate USER_DECISION.


---
## SOURCE: shared/validation/shared-knowledge-validation.md

# Shared Knowledge Validation

共通知識の変更時に以下を確認する。

- Writerへ記事構造の強制を持ち込んでいない
- Creatorへ既存記事保護の制約を誤適用していない
- Evidenceの強さと断定度が対応している
- 未確認の事実・体験・レビューを生成させない
- SERPエンティティを短文化だけで削除しない
- 内部リンクを文字列一致だけで採用しない
- FAQやDecision Supportを機械的に増加させない
- Freshness対象を断定表現のまま放置しない


---
## SOURCE: shared/validation/validation-message-integrity.md

# Validation Message Integrity v1.3.9

## Mandatory rule

Every object in `validation.checks[]` MUST contain a non-empty, concrete `message`. This applies to `PASS`, `PASS_WITH_WARNING`, `WARNING`, `FAIL`, and every future status.

A message must state **what was checked and what was found**. Merely repeating the status or code is insufficient.

Forbidden examples:

```json
{"code":"VAL-FACT-001","status":"PASS","message":"<空文字は禁止>"}
```

```json
{"code":"VAL-FACT-001","status":"PASS","message":"<汎用文だけでは不可>"}
```

Required example:

```json
{"code":"VAL-FACT-001","status":"PASS","message":"数値・日付・仕様・事実関係に矛盾や未確認の追加がないことを確認"}
```

## Final gate

- Missing or blank `message` is `VAL-CONTRACT-006` and blocks final output until repaired.
- Generic placeholder messages are replaced with a rule-specific message.
- Unknown validation codes receive a concrete fallback that includes code, status, and the actual checked finding; if the finding cannot be stated, the check becomes `UNVERIFIABLE` rather than `PASS`.
- A prose PASS statement never substitutes for `validation.checks[].message`.



---
## SOURCE: shared/reading-device-editorial-policy.md

# Reading Device Editorial Policy — v3.6.5 (T08)

## Scope
For NEW aCreator articles only two selectable styles exist: `DESKTOP_FIRST` (legacy writing behavior, unchanged) and `MOBILE_STORY` (new optional style). PC-first output is ordinary responsive HTML, not PC-only.

## Backward compatibility
Missing/unknown values and historical `BALANCED` or `MOBILE_FIRST` select the legacy writing behavior for new content. Historical values remain readable as data; do not bulk rewrite existing articles. No style setting overrides facts, search intent, safety, approval or publication gates.

## MOBILE_STORY
Use Answer First + Story. Narrative intensity depends on intent: HOW_TO light, comparison moderate, worry/experience strong. Never invent personal experience. `mobile_story_max_chars` accepts integer 24–40, default 28. Count visible characters in each intentionally composed prose segment (not HTML tags); this is an editorial maximum, not a physical-screen-width guarantee. Keep headings, URLs, code, and indivisible UI labels accurate and document exceptions. Prefer semantic paragraphs and natural browser wrapping; avoid gratuitous `<br>` and do not require user CSS. `emoji_policy` supports `NONE` (default) and `SPARING` only for this style; never require emoji or insert them in headings, instructions or safety warnings.

## Existing articles and product boundaries
The article's recorded style and maximum take precedence over site defaults in Doctor/Writer revisions. Without metadata, preserve the observed style; do not infer MOBILE_STORY from short lines alone. No automatic monitoring reset, case creation, rewriting, or publication. aCreator/Shared rules do not themselves implement the Manager UI or downstream persistence.

---
## SOURCE: shared/reading-device-policy-contract.md

# Reading Device Policy Contract — v3.6.5

`reading_device_policy`: new article choices `DESKTOP_FIRST` (legacy behavior) or `MOBILE_STORY`; missing, unknown, historical `BALANCED`/`MOBILE_FIRST` -> legacy behavior for new articles. Do not rewrite historical stored values.

`mobile_story_max_chars`: optional integer 24–40, default 28, applicable only to `MOBILE_STORY`.

`emoji_policy`: `NONE` or `SPARING` for `MOBILE_STORY`, default `NONE`; historical `EXPRESSIVE` is not selectable in the new UI. Article-level recorded style wins for revisions; absent metadata means preserve existing presentation, not infer mobile story.

These are editorial controls, not new case statuses or mandatory additions to existing JSON output schemas. Preserve existing validation, approval and publication gates. No user CSS required.
