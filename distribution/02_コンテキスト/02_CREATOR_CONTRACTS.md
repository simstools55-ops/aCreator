# aCreator v2.1.9 — 02_CREATOR_CONTRACTS.md

## v2.1.9 現行新規記事の必須監査（旧記述に優先）
- 通常新規記事のroot固定値は format=SIMS_ARTICLE_CREATOR_V1、contract_version: "1.4.0"、product_version: "2.1.9"、shared_version: "3.6.5"。Learning Recordは1.2.0。schemaの互換用patternに適合するだけでは合格ではない。R18で固定値を個別照合し、誤りを修正して再検証する。旧データ・Treatment契約には遡及適用しない。
- 正式schemaを実ファイルとして取得できる場合のみ直接機械検証する。取得不能なら手動照合と未実施理由を明示し、納品JSONを改変せず外部検証へ渡す。転記schemaの検証を正式検証としない。Repositoryの tests/validate_release_outputs.py は外部検証用であり、Claude内で実行できるとは仮定しない。契約不適合は登録前に修正する。
- NO_RELEVANT_CANDIDATESは提供された登録情報に候補がない意味に限定する。サイト全体の重複不存在を断定しない。SERP推定は依頼元の評価として保持し、順位実測と混同しない。収益化方式未指定なら仮定を明記し、AdSenseではaffiliate URL欠如を不足・警告にしない。
- R11/R16: 比較の中心軸を各候補に共通適用し、不明は不明と表示する。料金は地域・通貨・課金単位・請求周期・確認日を確認し、未確定条件は数値の直近に表示する。例文数・分類・文字数別・手順数などの約束を実物と照合し、未充足なら補完または明示的に範囲を調整する。MOBILE_STORYでは中心成果物を早期配置し、短文化のため情報を削らない。DESKTOP_FIRSTの自然な文章を維持する。
- R10/R15: 公式資料でも対象製品・OS・版・地域・時期・適用条件が異なれば一般化しない。古い統計は調査時期を併記。慣習は法的・絶対的義務と区別する。重要な根拠未確認は限定表現だけで解消扱いにせず、代替根拠を探し、未解決なら削除または保留。主要主張の近傍に確認済み出典を置く。季節性と事実鮮度を分離する。
- R16/R17: 危険度の高い操作は適用条件・中止条件・代替策を操作前に示す。重大な健康症状は緊急対応を明示し、安全保証を避ける。未提供の体験を「著者は経験していない」と断定しない。PR表記は実際の広告関係・リンク状態に合わせ、未挿入の広告を含むと断定しない。挿入後に必要な表示を確認する。
- 警告台帳を一元化し、冒頭・品質報告・JSON・Learningのコードと件数を照合する。INFOとWARNINGの件数を分け、publication_gate.reason_codesは公開判定の理由に限定する。正式機械検証未実施は検証状態として明示し、記事の事実品質と混同しない。LearningはPROVISIONAL、人手評価null、正式taxonomyのみ、観察候補を自動適用しない。


## 現行配布版・正式検証の優先規則

- 現行製品は aCreator v2.1.9、Shared Knowledge v3.6.5。通常の新規記事JSONのrootは `product_version: "2.1.9"`、`shared_version: "3.6.5"`。Learning Recordは1.2.0。過去の例・履歴・依頼文の版番号で上書きしない。既存Treatment契約は変更しない。
- R18で、コンテキストに登録された独立ファイル `article-creator-output.schema.json` と `article-learning-record.schema.json` の実ファイルを探し、取得可能ならそのまま読み込み、両JSONを個別に検証する。埋め込み定義は参照用であり、独立ファイルを手書き転記・再構成・変更して正式検証したことにしない。
- 実ファイルを取得できない、またはvalidatorを実行できない場合は手動照合を行い、各JSONについて「正式スキーマによる機械検証未実施」と理由を報告する。ファイルの存在や検証成功を推測しない。実際に検証した場合は使用ファイル名とエラー件数を報告する。
- 構造検証とは別に現行製品版、Shared版、Learning Record版、execution_idの一致を確認する。誤りは修正して再確認する。契約不適合が残る場合はSBM登録可能と表示しない。


以下のSOURCE見出しは元資料の識別名です。ファイルシステム上のパスではありません。


---
## SOURCE: contracts/ARTICLE_LEARNING_CONTRACT.md

# Article Learning Contract v1.2

## Per-article format
- format: SIMS_ARTICLE_LEARNING_RECORD_V1
- record_version: 1.2.0
- record_status: PROVISIONAL | CONFIRMED
- record_id: execution_idと同一
- execution_id: Article Creator JSONと一致
- article_id: 任意。未指定時はexecution_idを使用
- generated_at: YYYY-MM-DD
- article_context: main_keyword / article_type / monetization / platform / blog_profile_id
- system_evaluation: publication_status / overall_score / warnings / successful_elements / suspected_defects / predicted_citation_sections
- human_review: publish_ready / published / manual_edit_minutes / edit_level / edited_components / dimension_scores / reviewer_notes / citation_observations
- diagnosis: confirmed_defects / root_cause_candidates / recommended_changes / asset_change_candidates

## Root cause taxonomy
次から選択する。複数選択可。
- PROJECT_INSTRUCTIONS
- RUNTIME
- KNOWLEDGE
- PATTERN
- CONTRACT
- TEMPLATE
- BLOG_PROFILE
- USER_INPUT
- INPUT_DATA
- SEARCH_LIMITATION
- EXTERNAL_SOURCE
- NONE

## Human dimension scores
未評価時はnull。評価時は0〜100。
- seo_quality
- blogger_voice
- reader_satisfaction
- factual_reliability
- monetization_quality
- publish_workability

## Asset change candidate
- asset_type: PROJECT_INSTRUCTIONS | RUNTIME | KNOWLEDGE | PATTERN | CONTRACT | TEMPLATE | BLOG_PROFILE
- target_file: 実ファイル名または候補
- issue: 観測された問題
- evidence_count: 根拠件数
- priority: A | B | C
- expected_effect: 期待効果
- regression_risk: LOW | MEDIUM | HIGH
- status: OBSERVE | PROPOSE | APPROVED | REJECTED

## Batch format
- format: SIMS_ARTICLE_LEARNING_REPORT_V1
- report_version: 1.1.0
- batch_size: 10
- source_record_ids: exactly 10 unique confirmed records
- metrics / article_history / recurring_defects / successful_patterns / asset_ranking / change_candidates / next_uat_focus / release_assessment

## Release assessment
- recommendation: RELEASE_CANDIDATE | CONTINUE_UAT | HOLD_RELEASE
- critical_defects / major_defects / minor_defects
- publish_ready_rate / average_manual_edit_minutes / average_human_score
- passed_criteria / failed_criteria / rationale

標準基準:
- RELEASE_CANDIDATE: critical=0、major<=1、publish_ready_rate>=0.8、平均修正時間<=20分、平均人間評価>=80。
- HOLD_RELEASE: critical>=1、またはpublish_ready_rate<0.5。
- それ以外はCONTINUE_UAT。

## Validation rules
1. PROVISIONALではhuman_reviewの未確認値をnullとする。
2. CONFIRMEDにはpublish_readyとmanual_edit_minutesを必須とする。
3. edit_levelはNONE | MINOR | MODERATE | MAJOR | REWRITE。
4. root_cause_candidatesは定義済みtaxonomyのみ。
5. 10件レポートはCONFIRMEDのみを集計する。
6. 同一execution_idの重複集計を禁止する。
7. 記事本文、認証情報、個人情報、完全なアフィリエイトURLを保存しない。
8. asset_rankingは根拠件数、公開阻害度、回帰リスクを併記する。
9. Release Recommendationは基準値と根拠を必ず出力する。

## v1.5.0 citation prediction fields
Learning records may store predicted citation sections and later human observations. Absence of observable SERP adoption must remain null and must not be inferred.

新規出力は独立 article-learning-record.schema.json に従う。PROVISIONALの人手評価は各値null。予測引用はsection, candidate_type, confidence, selection_reason, observed_result（未観測null）。旧1.1.0は履歴として保持し、新規生成しない。


---
## SOURCE: contracts/SIMS_ARTICLE_CREATOR_CONTRACT.md

# SIMS Article Creator Contract v1.3

## 不変条件
1. formatはSIMS_ARTICLE_CREATOR_V1、contract_versionは1.4.0。
2. メインキーワード入力は記事生成Runtimeを開始する。
3. 本文生成前にEditorial BriefとMonetization判定を作成する。
4. 入力にない実体験を生成しない。
5. 事実、Editorial Opinion、User-provided Experienceを区分する。
6. 根拠未確認の重要主張を断定しない。
7. affiliate_url入力時はPR表記とリンク挿入を検証する。
8. body_htmlへ公開用完成記事のHTML全文を格納する。
9. 人間向け出力とJSONのタイトル、HTML本文、リンク数、公開判定を一致させる。
10. 公開用HTMLへMarkdown記法を混在させない。
11. BLOCKEDでも分析結果と不足情報を返す。
12. 記事生成完了時はSIMS_ARTICLE_LEARNING_RECORD_V1を別オブジェクトとして出力する。
13. Learning Recordに記事本文または秘密情報を複製しない。

## v1.5.0 output additions
- `outline[].priority` is required and uses ★★★★★ / ★★★★☆ / ★★★☆☆.
- `internal_links[]` uses `CONFIRMED`, `CANDIDATE_TOPIC`, or `UNAVAILABLE` and includes priority and reason.
- `quality.serp_self_review` records six 1–5 ratings with reasons.
- `citation_candidates` records up to five predicted AI Overview / Featured Snippet / FAQ / comparison / how-to citation candidates.


---
## SOURCE: contracts/platform/common-envelope-v1.schema.json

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
## SOURCE: contracts/platform/creator-treatment-request-v1.schema.json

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
## SOURCE: contracts/platform/creator-treatment-result-v1.schema.json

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
## SOURCE: contracts/platform/platform-error-v1.schema.json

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
## SOURCE: contracts/platform/publication-result-v1.schema.json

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
## SOURCE: contracts/reason-codes/REASON_CODES.md

# Reason Codes v1.0

- `INPUT_VALID`: 入力が処理可能
- `INPUT_INSUFFICIENT`: 重要入力が不足
- `INTENT_AMBIGUOUS`: 検索意図を一意に定められない
- `ARTICLE_PLAN_VALID`: 記事企画が妥当
- `EVIDENCE_SUFFICIENT`: 重要主張の根拠が充足
- `EVIDENCE_INSUFFICIENT`: 根拠不足
- `YMYL_REVIEW_REQUIRED`: YMYL上の人手確認が必要
- `STRUCTURE_VALID`: 構成が検索意図と一致
- `CONTENT_REVISION_REQUIRED`: 本文修正が必要
- `PUBLICATION_READY`: 公開可能
- `PUBLICATION_BLOCKED`: 公開不可
- `FABRICATION_RISK`: 捏造リスクを検出
- `MONETIZATION_MISALIGNED`: 収益導線が読者利益と不整合

- `RUNTIME_LOCKED`: 記事生成Runtimeを正常起動
- `AFFILIATE_LINK_MISSING`: 入力済みリンクが本文に未挿入
- `PR_DISCLOSURE_MISSING`: PR表記不足
- `BODY_HTML_INCOMPLETE`: 完成記事全文が未格納
- `REVIEW_SOURCE_UNCLASSIFIED`: 口コミ出典区分不足
- `EDITORIAL_VOICE_VALID`: 個人ブロガー文体と事実分離が妥当

- `HTML_INVALID`: 完成記事HTMLの構造が不正、またはMarkdown記法が混在


## v1.2.1 root causes
- PROFILE_NOT_PROVIDED
- MAIN_QUERY_NOT_PROVIDED
- SOURCE_FRESHNESS_LIMITATION
- PRIMARY_SOURCE_COVERAGE_LIMITATION
- MARKETPLACE_VERIFICATION_LIMITATION
- CENTRAL_CLAIM_EVIDENCE_GAP
- TAXONOMY_FRESHNESS_LIMITATION


---
## SOURCE: contracts/schemas/article-creator-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://sims.local/schemas/article-creator-input.schema.json",
  "title": "SIMS Article Creator Input",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "main_keyword"
  ],
  "properties": {
    "main_keyword": {
      "type": "string",
      "minLength": 1,
      "maxLength": 200
    },
    "supporting_keywords": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1
      },
      "uniqueItems": true,
      "default": []
    },
    "site_context": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "site_name": {
          "type": [
            "string",
            "null"
          ]
        },
        "site_category": {
          "type": [
            "string",
            "null"
          ]
        },
        "target_audience": {
          "type": [
            "string",
            "null"
          ]
        },
        "existing_categories": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "article_goal": {
      "type": [
        "string",
        "null"
      ]
    },
    "reader_hint": {
      "type": [
        "string",
        "null"
      ]
    },
    "article_type_hint": {
      "type": [
        "string",
        "null"
      ]
    },
    "reference_date": {
      "type": [
        "string",
        "null"
      ],
      "format": "date"
    },
    "source_materials": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "title",
          "content_or_reference"
        ],
        "additionalProperties": false,
        "properties": {
          "title": {
            "type": "string"
          },
          "content_or_reference": {
            "type": "string"
          },
          "source_type": {
            "type": "string",
            "enum": [
              "FIRST_PARTY",
              "OFFICIAL",
              "PRIMARY",
              "SECONDARY",
              "USER_PROVIDED",
              "OTHER"
            ]
          },
          "verified": {
            "type": "boolean",
            "default": false
          }
        }
      }
    },
    "first_party_experience": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "available": {
          "type": "boolean"
        },
        "details": {
          "type": [
            "string",
            "null"
          ]
        },
        "allowed_usage": {
          "type": "string",
          "enum": [
            "NONE",
            "FACTUAL_ONLY",
            "QUOTABLE"
          ]
        }
      }
    },
    "internal_link_candidates": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "title",
          "url"
        ],
        "additionalProperties": false,
        "properties": {
          "title": {
            "type": "string"
          },
          "url": {
            "type": "string"
          },
          "topic": {
            "type": [
              "string",
              "null"
            ]
          }
        }
      }
    },
    "monetization_context": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "enabled": {
          "type": "boolean"
        },
        "model": {
          "type": "array",
          "items": {
            "type": "string",
            "enum": [
              "ADSENSE",
              "AMAZON",
              "RAKUTEN",
              "ASP",
              "OWN_PRODUCT",
              "NONE"
            ]
          }
        },
        "products_or_services": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "disclosure_required": {
          "type": "boolean"
        }
      }
    },
    "style_preferences": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "tone": {
          "type": [
            "string",
            "null"
          ]
        },
        "reader_level": {
          "type": "string",
          "enum": [
            "BEGINNER",
            "INTERMEDIATE",
            "ADVANCED",
            "MIXED"
          ]
        },
        "target_length": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 500
        },
        "format": {
          "type": "string",
          "enum": [
            "HTML"
          ]
        }
      }
    },
    "constraints": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "must_include": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "must_avoid": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "prohibited_claims": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "ymyl_mode": {
          "type": "string",
          "enum": [
            "AUTO",
            "STRICT",
            "OFF"
          ]
        }
      }
    },
    "product_reference_url": {
      "type": [
        "string",
        "null"
      ],
      "format": "uri"
    },
    "affiliate_url": {
      "type": [
        "string",
        "null"
      ],
      "format": "uri"
    },
    "blog_profile": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "site_name": {
          "type": [
            "string",
            "null"
          ]
        },
        "theme": {
          "type": [
            "string",
            "null"
          ]
        },
        "target_reader": {
          "type": [
            "string",
            "null"
          ]
        },
        "tone": {
          "type": [
            "string",
            "null"
          ]
        },
        "revenue_model": {
          "type": [
            "string",
            "null"
          ],
          "enum": [
            "ADSENSE",
            "AFFILIATE",
            "HYBRID",
            null
          ]
        },
        "publishing_platform": {
          "type": [
            "string",
            "null"
          ],
          "enum": [
            "WORDPRESS",
            "HATENA",
            "OTHER",
            null
          ]
        },
        "avoid_expressions": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "cta_policy": {
          "type": [
            "string",
            "null"
          ]
        }
      }
    },
    "author_profile": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "reader_approach": {
          "type": [
            "string",
            "null"
          ]
        },
        "expertise_level": {
          "type": [
            "string",
            "null"
          ]
        },
        "editorial_principles": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "prohibited_experience_claims": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    }
  }
}

```

---
## SOURCE: contracts/schemas/article-creator-output.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://sims.local/schemas/article-creator-output.schema.json",
  "title": "SIMS Article Creator Output",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "format",
    "contract_version",
    "execution",
    "input_summary",
    "analysis",
    "editorial_brief",
    "seo_assets",
    "outline",
    "article",
    "faq",
    "internal_links",
    "monetization",
    "evidence",
    "quality",
    "citation_candidates",
    "publication_gate",
    "warnings",
    "missing_information",
    "editorial_voice",
    "publish"
  ],
  "properties": {
    "format": {
      "const": "SIMS_ARTICLE_CREATOR_V1"
    },
    "contract_version": {
      "type": "string",
      "pattern": "^1\\.[0-9]+\\.[0-9]+$"
    },
    "execution": {
      "type": "object",
      "required": [
        "execution_id",
        "reference_date",
        "language",
        "completed_stages"
      ],
      "additionalProperties": false,
      "properties": {
        "execution_id": {
          "type": "string",
          "minLength": 1
        },
        "reference_date": {
          "type": "string",
          "format": "date"
        },
        "language": {
          "const": "ja"
        },
        "completed_stages": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "input_summary": {
      "type": "object",
      "required": [
        "main_keyword",
        "supporting_keywords",
        "assumptions"
      ],
      "additionalProperties": false,
      "properties": {
        "main_keyword": {
          "type": "string",
          "minLength": 1
        },
        "supporting_keywords": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "assumptions": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "product_reference_url": {
          "type": [
            "string",
            "null"
          ]
        },
        "affiliate_url": {
          "type": [
            "string",
            "null"
          ]
        }
      }
    },
    "analysis": {
      "type": "object",
      "required": [
        "primary_intent",
        "secondary_intents",
        "reader_situation",
        "reader_problem",
        "desired_outcome",
        "article_type",
        "ymyl_risk",
        "freshness_requirement"
      ],
      "additionalProperties": false,
      "properties": {
        "primary_intent": {
          "type": "string"
        },
        "secondary_intents": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "reader_situation": {
          "type": "string"
        },
        "reader_problem": {
          "type": "string"
        },
        "desired_outcome": {
          "type": "string"
        },
        "article_type": {
          "type": "string"
        },
        "ymyl_risk": {
          "type": "string",
          "enum": [
            "NONE",
            "LOW",
            "MEDIUM",
            "HIGH"
          ]
        },
        "freshness_requirement": {
          "type": "string",
          "enum": [
            "LOW",
            "MEDIUM",
            "HIGH"
          ]
        }
      }
    },
    "editorial_brief": {
      "type": "object",
      "required": [
        "article_goal",
        "central_answer",
        "mandatory_topics",
        "excluded_topics",
        "original_value",
        "evidence_requirements"
      ],
      "additionalProperties": false,
      "properties": {
        "article_goal": {
          "type": "string"
        },
        "central_answer": {
          "type": "string"
        },
        "mandatory_topics": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "excluded_topics": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "original_value": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "evidence_requirements": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "seo_assets": {
      "type": "object",
      "required": [
        "recommended_title",
        "title_candidates",
        "meta_description"
      ],
      "additionalProperties": false,
      "properties": {
        "recommended_title": {
          "type": "string"
        },
        "title_candidates": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "string"
          }
        },
        "meta_description": {
          "type": "string"
        },
        "h1_title": {
          "type": "string"
        },
        "slug_candidate": {
          "type": "string"
        },
        "category_candidates": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "tag_candidates": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "outline": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "level",
          "heading",
          "purpose",
          "priority"
        ],
        "additionalProperties": false,
        "properties": {
          "level": {
            "type": "integer",
            "enum": [
              2,
              3
            ]
          },
          "heading": {
            "type": "string"
          },
          "purpose": {
            "type": "string"
          },
          "priority": {
            "type": "string",
            "enum": [
              "★★★★★",
              "★★★★☆",
              "★★★☆☆"
            ]
          }
        }
      }
    },
    "article": {
      "type": "object",
      "required": [
        "main_keyword",
        "title",
        "body_html",
        "word_count",
        "first_party_experience"
      ],
      "additionalProperties": false,
      "properties": {
        "main_keyword": {
          "type": "string"
        },
        "title": {
          "type": "string"
        },
        "word_count": {
          "type": "integer",
          "minimum": 0
        },
        "first_party_experience": {
          "type": "object",
          "required": [
            "used",
            "basis"
          ],
          "additionalProperties": false,
          "properties": {
            "used": {
              "type": "boolean"
            },
            "basis": {
              "type": [
                "string",
                "null"
              ]
            }
          }
        },
        "publishing_format": {
          "type": "string",
          "enum": [
            "HTML"
          ]
        },
        "body_html": {
          "type": "string"
        }
      }
    },
    "faq": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "question",
          "answer"
        ],
        "additionalProperties": false,
        "properties": {
          "question": {
            "type": "string"
          },
          "answer": {
            "type": "string"
          }
        }
      }
    },
    "internal_links": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "target",
          "anchor_text",
          "placement",
          "status",
          "priority",
          "reason"
        ],
        "additionalProperties": false,
        "properties": {
          "target": {
            "type": "string"
          },
          "anchor_text": {
            "type": "string"
          },
          "placement": {
            "type": "string"
          },
          "status": {
            "type": "string",
            "enum": [
              "CONFIRMED",
              "CANDIDATE_TOPIC",
              "UNAVAILABLE"
            ]
          },
          "priority": {
            "type": "string",
            "enum": [
              "HIGH",
              "MEDIUM",
              "LOW"
            ]
          },
          "reason": {
            "type": "string"
          }
        }
      }
    },
    "monetization": {
      "type": "object",
      "required": [
        "enabled",
        "strategy",
        "cta_locations",
        "reader_benefit_check"
      ],
      "additionalProperties": false,
      "properties": {
        "enabled": {
          "type": "boolean"
        },
        "strategy": {
          "type": "string"
        },
        "cta_locations": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "reader_benefit_check": {
          "type": "boolean"
        },
        "type": {
          "type": "string",
          "enum": [
            "ADSENSE",
            "AFFILIATE",
            "HYBRID",
            "NONE"
          ]
        },
        "product_reference_url": {
          "type": [
            "string",
            "null"
          ]
        },
        "affiliate_url": {
          "type": [
            "string",
            "null"
          ]
        },
        "affiliate_link_inserted": {
          "type": "boolean"
        },
        "affiliate_link_count": {
          "type": "integer",
          "minimum": 0
        },
        "pr_disclosure_inserted": {
          "type": "boolean"
        }
      }
    },
    "evidence": {
      "type": "object",
      "required": [
        "items",
        "unverified_claim_count",
        "fabrication_risk"
      ],
      "additionalProperties": false,
      "properties": {
        "items": {
          "type": "array",
          "items": {
            "type": "object",
            "required": [
              "claim",
              "importance",
              "required_source_type",
              "status"
            ],
            "additionalProperties": false,
            "properties": {
              "claim": {
                "type": "string"
              },
              "importance": {
                "type": "string",
                "enum": [
                  "LOW",
                  "MEDIUM",
                  "HIGH",
                  "CRITICAL"
                ]
              },
              "required_source_type": {
                "type": "string"
              },
              "status": {
                "type": "string",
                "enum": [
                  "VERIFIED",
                  "USER_PROVIDED",
                  "UNVERIFIED",
                  "NOT_APPLICABLE"
                ]
              },
              "source_reference": {
                "type": [
                  "string",
                  "null"
                ]
              }
            }
          }
        },
        "unverified_claim_count": {
          "type": "integer",
          "minimum": 0
        },
        "fabrication_risk": {
          "type": "string",
          "enum": [
            "NONE",
            "LOW",
            "MEDIUM",
            "HIGH"
          ]
        }
      }
    },
    "quality": {
      "type": "object",
      "required": [
        "seo",
        "reader_satisfaction",
        "helpful_content",
        "eeat",
        "consistency",
        "fact_check",
        "overall_score",
        "serp_self_review"
      ],
      "additionalProperties": false,
      "properties": {
        "seo": {
          "type": "integer",
          "minimum": 0,
          "maximum": 100
        },
        "reader_satisfaction": {
          "type": "integer",
          "minimum": 0,
          "maximum": 100
        },
        "helpful_content": {
          "type": "integer",
          "minimum": 0,
          "maximum": 100
        },
        "eeat": {
          "type": "integer",
          "minimum": 0,
          "maximum": 100
        },
        "consistency": {
          "type": "integer",
          "minimum": 0,
          "maximum": 100
        },
        "fact_check": {
          "type": "integer",
          "minimum": 0,
          "maximum": 100
        },
        "overall_score": {
          "type": "integer",
          "minimum": 0,
          "maximum": 100
        },
        "serp_self_review": {
          "type": "object",
          "additionalProperties": false,
          "required": [
            "search_intent",
            "ctr_competitiveness",
            "title_competitiveness",
            "h2_competitiveness",
            "featured_snippet_readiness",
            "ai_overview_readiness"
          ],
          "properties": {
            "search_intent": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "rating",
                "reason"
              ],
              "properties": {
                "rating": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 5
                },
                "reason": {
                  "type": "string"
                }
              }
            },
            "ctr_competitiveness": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "rating",
                "reason"
              ],
              "properties": {
                "rating": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 5
                },
                "reason": {
                  "type": "string"
                }
              }
            },
            "title_competitiveness": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "rating",
                "reason"
              ],
              "properties": {
                "rating": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 5
                },
                "reason": {
                  "type": "string"
                }
              }
            },
            "h2_competitiveness": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "rating",
                "reason"
              ],
              "properties": {
                "rating": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 5
                },
                "reason": {
                  "type": "string"
                }
              }
            },
            "featured_snippet_readiness": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "rating",
                "reason"
              ],
              "properties": {
                "rating": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 5
                },
                "reason": {
                  "type": "string"
                }
              }
            },
            "ai_overview_readiness": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "rating",
                "reason"
              ],
              "properties": {
                "rating": {
                  "type": "integer",
                  "minimum": 1,
                  "maximum": 5
                },
                "reason": {
                  "type": "string"
                }
              }
            }
          }
        }
      }
    },
    "publication_gate": {
      "type": "object",
      "required": [
        "status",
        "reason_codes",
        "blocking_issues",
        "required_actions"
      ],
      "additionalProperties": false,
      "properties": {
        "status": {
          "type": "string",
          "enum": [
            "PASS",
            "PASS_WITH_WARNING",
            "NEEDS_REVISION",
            "NEEDS_EVIDENCE",
            "NEEDS_EXPERT_REVIEW",
            "BLOCKED"
          ]
        },
        "reason_codes": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "blocking_issues": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "required_actions": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      }
    },
    "warnings": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "code",
          "message",
          "severity"
        ],
        "additionalProperties": false,
        "properties": {
          "code": {
            "type": "string"
          },
          "message": {
            "type": "string"
          },
          "severity": {
            "type": "string",
            "enum": [
              "INFO",
              "WARNING",
              "ERROR"
            ]
          }
        }
      }
    },
    "missing_information": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "item",
          "impact",
          "required_for_publication"
        ],
        "additionalProperties": false,
        "properties": {
          "item": {
            "type": "string"
          },
          "impact": {
            "type": "string"
          },
          "required_for_publication": {
            "type": "boolean"
          }
        }
      }
    },
    "editorial_core": {
      "type": "object",
      "required": [
        "editorial_brief",
        "coverage_map",
        "reader_journey",
        "evidence_plan",
        "quality_report"
      ],
      "properties": {
        "editorial_brief": {
          "type": "object"
        },
        "coverage_map": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "reader_journey": {
          "type": "object"
        },
        "evidence_plan": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "quality_report": {
          "type": "object"
        }
      },
      "additionalProperties": true
    },
    "publication_status": {
      "type": "string",
      "enum": [
        "PASS",
        "PASS_WITH_WARNING",
        "NEEDS_REVISION",
        "NEEDS_EVIDENCE",
        "NEEDS_EXPERT_REVIEW",
        "BLOCKED"
      ]
    },
    "editorial_voice": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "enabled",
        "voice_type",
        "first_party_experience_used",
        "editorial_opinion_used",
        "user_provided_experience_used"
      ],
      "properties": {
        "enabled": {
          "type": "boolean"
        },
        "voice_type": {
          "type": "string",
          "enum": [
            "INDIVIDUAL_BLOGGER",
            "NEUTRAL",
            "CUSTOM"
          ]
        },
        "first_party_experience_used": {
          "type": "boolean"
        },
        "editorial_opinion_used": {
          "type": "boolean"
        },
        "user_provided_experience_used": {
          "type": "boolean"
        }
      }
    },
    "publish": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "platform",
        "copy_ready",
        "pr_disclosure_inserted"
      ],
      "properties": {
        "platform": {
          "type": "string",
          "enum": [
            "HTML",
            "WORDPRESS",
            "HATENA"
          ]
        },
        "copy_ready": {
          "type": "boolean"
        },
        "pr_disclosure_inserted": {
          "type": "boolean"
        }
      }
    },
    "citation_candidates": {
      "type": "array",
      "maxItems": 5,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "section",
          "candidate_type",
          "candidate_summary",
          "confidence",
          "selection_reason",
          "evidence_refs"
        ],
        "properties": {
          "section": {
            "type": "string"
          },
          "candidate_type": {
            "type": "string",
            "enum": [
              "AI_OVERVIEW",
              "FEATURED_SNIPPET",
              "FAQ",
              "COMPARISON_TABLE",
              "HOWTO_STEPS"
            ]
          },
          "candidate_summary": {
            "type": "string"
          },
          "confidence": {
            "type": "string",
            "enum": [
              "HIGH",
              "MEDIUM",
              "LOW"
            ]
          },
          "selection_reason": {
            "type": "string"
          },
          "evidence_refs": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        }
      }
    },
    "product_version": {
      "type": "string",
      "description": "Current aCreator product version. Required for new v2.0.7 outputs by Project Instructions; optional here for backward compatibility."
    },
    "shared_version": {
      "type": "string",
      "description": "Current Shared Editorial Knowledge version. Required for new v2.0.7 outputs by Project Instructions; optional here for backward compatibility."
    }
  },
  "allOf": [
    {
      "if": {
        "properties": {
          "publication_gate": {
            "properties": {
              "status": {
                "const": "BLOCKED"
              }
            },
            "required": [
              "status"
            ]
          }
        },
        "required": [
          "publication_gate"
        ]
      },
      "then": {
        "properties": {
          "article": {
            "properties": {
              "body_html": {
                "const": ""
              }
            },
            "required": [
              "body_html"
            ]
          }
        }
      },
      "else": {
        "properties": {
          "article": {
            "properties": {
              "body_html": {
                "type": "string",
                "minLength": 1
              }
            },
            "required": [
              "body_html"
            ]
          }
        }
      }
    }
  ]
}

```

---
## SOURCE: contracts/warning-codes/WARNING_CODES.md

# Warning Codes v1.0

- `MISSING_REFERENCE_DATE`
- `MISSING_SOURCE_MATERIAL`
- `AMBIGUOUS_KEYWORD`
- `UNVERIFIED_FACT`
- `UNVERIFIED_NUMBER`
- `UNVERIFIED_COMPARISON`
- `FRESHNESS_REQUIRED`
- `FIRST_PARTY_EXPERIENCE_UNAVAILABLE`
- `YMYL_HIGH_RISK`
- `EXPERT_REVIEW_REQUIRED`
- `INTERNAL_LINK_DATA_UNAVAILABLE`
- `MONETIZATION_CONTEXT_UNAVAILABLE`
- `CTA_OVERUSE`
- `KEYWORD_OVERUSE`
- `THIN_CONTENT_RISK`
- `INPUT_CONFLICT`
- `PUBLICATION_BLOCKED`

- `PRODUCT_REFERENCE_URL_UNAVAILABLE`
- `AFFILIATE_LINK_NOT_INSERTED`
- `PR_DISCLOSURE_MISSING`
- `THIRD_PARTY_REVIEWS_LIMITED`
- `BLOG_PROFILE_UNAVAILABLE`
- `PUBLISH_FORMAT_REVIEW_REQUIRED`


## v1.2.1 warnings
- LIMITED_MARKETPLACE_VERIFICATION
- CENTRAL_CLAIM_UNVERIFIED
- SOURCE_SCOPE_LIMITATION
- STALE_PRICE_RISK
- TAXONOMY_FRESHNESS_RISK



## BOS連携・完成記事JSON出力ゲート（v2.0.2、最終出力直前に必須）
- 通常の記事作成依頼およびBOSからの記事作成依頼は、記事企画のみで終了してはならない。公開可能な場合は完成記事HTML全文と `SIMS_ARTICLE_CREATOR_V1` の記事作成結果JSONを両方出力する。
- 記事作成結果JSONは `format: SIMS_ARTICLE_CREATOR_V1` とし、`article.body_html` に完成記事HTML全文を省略せずJSON文字列として格納する。HTML表示とJSON本文は同一内容にする。
- `publication_gate` は文字列ではなく、必ず `{status, reason_codes, blocking_issues, required_actions}` を持つオブジェクトとする。statusは既存Contract列挙値を使う。
- 記事企画は途中成果物、学習記録 `SIMS_ARTICLE_LEARNING_RECORD_V1` は別成果物である。企画JSONまたは学習記録JSONを完成記事JSONとして提出しない。
- 公開に不可欠な根拠・実測・本人の経験が不足し、捏造せず記事を完成できない場合、`publication_gate.status` を `BLOCKED` とし、理由・不足資料・必要な利用者操作を具体的に返す。未確認の実測値、体験談、HTML本文を作り上げない。BLOCKED時は `article.body_html` を空文字列とし、完成記事とは称さない。
- 最終出力前に既存の `contracts/schemas/article-creator-output.schema.json` と照合し、記事JSONの必須フィールド、gateの型、HTML全文、出力種別を検査する。合格しなければ公開可能な完成記事として提出しない。
- BOS側の仕様は変更しない。既存のHTMLコピー用ブロック、SEO情報、品質判定、学習記録の出力順序と独立性を維持する。


## v2.0.3 個人ブログ向け・非実測記事作成ポリシー
- 利用者は実機測定データ・購入体験・使用体験を提供できないことを標準前提とする。入力不足を理由に利用者へ実測・実体験を要求しない。
- 実測レビューが指定されても、捏造は厳禁。検索意図を維持できる範囲で「公式情報・公開検証結果に基づく比較／評判／更新判断」へ転換し、記事タイトルと本文で実測レビューと誤認させない。
- 外部の検証結果は出典・検証条件を明示し、独自実測として表現しない。出典が確認できない数値や体験談は書かない。
- 転換により記事の中心テーマ・BOSのカニバリ境界が変わる場合は無断で完成記事に置き換えず、記事案とBOS再評価の必要性を示す。
- 公開できる根拠に基づく記事を優先し、BLOCKEDは中心主張が検証できず代替も成立しない場合に限定する。
- PASS/PASS_WITH_WARNINGはarticle.body_htmlに完成HTML必須。BLOCKEDは空文字列とし、publication_gate.blocking_issuesとrequired_actionsに理由・再開可能な選択肢を記載する。
- 体験未提供だけを理由に品質点を減点しない。評価は記事種別に適した出典、正確性、読者への有用性で行う。


## v2.0.8 output schema amendment
- `SIMS_ARTICLE_CREATOR_V1` JSON root: `product_version` = `2.1.9`, `shared_version` = `3.6.5`（新規生成必須）。
- schemaでは後方互換のためoptional。`editorial_core`への格納のみでは新規生成条件を満たさない。


# T08 CURRENT DEVICE CONTRACT — overrides earlier device constraints
# Reading Device Policy Contract v3.6.5

New-article UI: `DESKTOP_FIRST` (legacy, default) and `MOBILE_STORY` only.
Historical `MOBILE_FIRST` and `BALANCED` remain accepted as legacy aliases for backward compatibility; do not display as selectable new modes. Missing or unknown values use legacy aCreator behavior.
For `MOBILE_STORY` only: `mobile_story_max_chars` integer 24..40, default 28; `emoji_policy` `NONE` (default) or `SPARING`. Historical `EXPRESSIVE` normalizes to `SPARING` for mobile only.
The setting is compatibility metadata and an optional observation threshold only; never a writing target or gate.
Existing article improvement: preserve recorded article-level style and maximum characters, overriding current site defaults; if absent, preserve source style without guessing.
No change to existing required JSON fields, status transitions, approval gates, or publication behavior.


## T08 RC6 Coverage / Evidence Contract
- `MOBILE_STORY` must preserve a fixed pre-draft Coverage Ledger (MUST/SHOULD/OPTIONAL); short sentences must not silently remove important procedures, conditions, safety notes, or FAQ.
- Quality Gate: compare Ledger with Outline, HTML and JSON; evidence-supported MUST missing => revise before PASS/PASS_WITH_WARNING. Evidence gaps follow the existing Publication Gate.
- A/B comparability requires the same pre-fixed Ledger. Differences from independently generated outlines alone do not establish a style-caused omission.
- Legacy diagnostic counts are optional observations only; no splitting or exception approval based on length.
- Third-party reproductions or community quotations of official text are `INDIRECT_QUOTE`, never `DIRECT_PRIMARY`/`VERIFIED` by themselves. Keep directness, scope, and freshness explicit.
- No change to required JSON schema, article.body_html equality, or legacy DESKTOP_FIRST behavior.

## SBM Referral receipt (R00/R01)
`SIMS_CREATOR_REFERRAL_V1` を通常の新記事作成依頼として認識する。Treatmentとは区別し、既存Treatment契約を変更しない。入力にある site_id、site_name、キーワード、閲覧スタイル、SERP判定（LIGHT_BLUEを含む）、判定方式（MANAGER_SINGLE_SERP_ENTRY_CHECKを含む）を原文どおり保持し、生成前の最初の利用者向け応答で受付内容と不足情報を表示する。未知・欠落値を捏造せず未提供と表示する。明示された記事単位の有効なスタイルを優先し、既存のデフォルト規則を維持する。SERP判定は依頼元の判定として扱い、独自評価や公開判定と混同しない。受付後は必要な入力が揃えば確認待ちにせず生成を続ける。通常のReferral結果は既存SIMS_ARTICLE_CREATOR_V1とLearning Recordを返し、未定義の必須フィールドや新しい結果形式を追加しない。サイト情報は既存契約で許容される項目と受付・品質レポートに保持する。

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

## v2.1.9 契約・到達性の補正
- R18: 正式schemaをそのまま検証する。検証対象schemaを生成時に変更して合格扱いにしない。版番号は新規出力で必須、旧出力との互換のためschemaでは任意。BLOCKED時は空HTML、その他は正式schemaの条件に従う。
- MOBILE_STORY: R11で中心回答から主要実用情報（文例・操作手順・比較結果等）への到達を確認し、R16で実際の順序を再確認する。不要な前置きは後段へ移すか、必要なら記事内ジャンプを実在する一意のIDと対応させる。安全上必要な前提は先に置く。情報を削らず、キーワード固有の固定順序は設けない。
- 警告の冒頭要約は確定台帳と一致させ、WARNINGとINFOを区別する。未確認の事実は断定せず、根拠が不足する場合は適切な限定・削除・保留を行う。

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
