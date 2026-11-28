現行配布版: aCreator v2.1.3 / Shared Knowledge v3.6.5。以下の過去版識別子は履歴参照用です。

# aCreator v2.1.3 — 07_CREATOR_REFERENCE.md

このファイルに収録する旧版マニフェスト・READMEは参照履歴であり、現行配布版のバージョンやアップロード対象を指定するものではありません。

以下のSOURCE見出しは元資料の識別名です。ファイルシステム上のパスではありません。


---
## SOURCE: CLAUDE_PACKAGE_MANIFEST.json

```json
{
  "package_name": "SIMS-Article-Creator-Claude",
  "package_version": "1.7.2",
  "product_code": "CREATOR",
  "compatible_product_versions": [
    "1.7.2"
  ],
  "platform_compatibility": "1.x",
  "shared_version": "3.3.0",
  "contract_versions": {
    "creator_treatment_request": "1.0",
    "creator_treatment_result": "1.0",
    "legacy_article_creator": "1.4.0"
  },
  "required_files": [
    "CLAUDE_PROJECT_INSTRUCTIONS.md",
    "runtime/PLATFORM_TREATMENT_RUNTIME.md",
    "contracts/platform/creator-treatment-request-v1.schema.json",
    "contracts/platform/creator-treatment-result-v1.schema.json",
    "shared/platform/SNAPSHOT_MANIFEST.json"
  ],
  "removed_files": [],
  "generated_at": "2026-09-04T10:42:05+09:00"
}

```

---
## SOURCE: PACKAGE_MANIFEST.json

```json
{
  "package_name": "SIMS-Article-Creator-Claude",
  "package_version": "1.7.2",
  "product_code": "CREATOR",
  "compatible_product_versions": [
    "1.7.2"
  ],
  "platform_compatibility": "1.x",
  "shared_version": "3.3.0",
  "contract_versions": {
    "creator_treatment_request": "1.0",
    "creator_treatment_result": "1.0",
    "legacy_article_creator": "1.4.0"
  },
  "required_files": [
    "CLAUDE_PROJECT_INSTRUCTIONS.md",
    "runtime/PLATFORM_TREATMENT_RUNTIME.md",
    "contracts/platform/creator-treatment-request-v1.schema.json",
    "contracts/platform/creator-treatment-result-v1.schema.json",
    "shared/platform/SNAPSHOT_MANIFEST.json"
  ],
  "removed_files": [],
  "generated_at": "2026-09-04T10:42:05+09:00"
}

```

---
## SOURCE: README.md

# aCreator Claude Project v1.7.2

`PROJECT_INSTRUCTIONS.md`はClaude Projectの「手順」へ登録してください。`shared/`、`knowledge/`、`runtime/`、`patterns/`、`contracts/`、`templates/`はClaude Projectの「ファイル」へ登録します。

旧版ファイルを残した差分追加ではなく、v1.7.2一式へ全置換してください。公開用完成記事はHTML、JSON Contractは1.4.0です。


`shared/`はShared Repository由来の読取専用スナップショットです。Claude Projectへフォルダごと登録し、Article Creator側で内容を編集しないでください。


Shared Editorial Knowledge v1.1.1 integrated.

## v1.4.0 Creator Quality Controls
- 見出し重要度に応じた解説量制御
- 3概念以上の比較表・関係図提案
- 番号非依存の検索意図型H2
- `CANDIDATE_TOPIC` / `CONFIRMED`内部リンク候補
- Freshness表現の標準化
- R16.5 SERP Self-Review

## v1.5.0 highlights
Section Priority、Copy Template、AI citation candidate、詳細内部リンク候補、5段階SERP Self-Reviewを標準搭載する。


T08 RC6 UAT: Coverage Preservation Gate and evidence directness checks active; not a production release.
