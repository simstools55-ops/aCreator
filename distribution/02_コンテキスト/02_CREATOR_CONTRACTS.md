# aCreator v2.1.3 — 02_CREATOR_CONTRACTS.md

以下のSOURCE見出しは元資料の識別名です。ファイルシステム上のパスではありません。


---
## SOURCE: contracts/ARTICLE_LEARNING_CONTRACT.md

# Article Learning Contract v1.1

## Per-article format
- format: SIMS_ARTICLE_LEARNING_RECORD_V1
- record_version: 1.1.0
- record_status: PROVISIONAL | CONFIRMED
- execution_id: Article Creator JSONと一致
- article_id: 任意。未指定時はexecution_idを使用
- generated_at: YYYY-MM-DD
- article_context: keyword / article_type / monetization / platform / blog_profile_id
- system_evaluation: publication_status / overall_score / warnings / successful_elements / suspected_defects
- human_review: publish_ready / published / manual_edit_minutes / edit_level / edited_components / dimension_scores / reviewer_notes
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
          "type": "string",
          "minLength": 1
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
    }
  }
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
- `SIMS_ARTICLE_CREATOR_V1` JSON root: `product_version` = `2.1.3`, `shared_version` = `3.6.5`（新規生成必須）。
- schemaでは後方互換のためoptional。`editorial_core`への格納のみでは新規生成条件を満たさない。


# T08 CURRENT DEVICE CONTRACT — overrides earlier device constraints
# Reading Device Policy Contract v3.6.5

New-article UI: `DESKTOP_FIRST` (legacy, default) and `MOBILE_STORY` only.
Historical `MOBILE_FIRST` and `BALANCED` remain accepted as legacy aliases for backward compatibility; do not display as selectable new modes. Missing or unknown values use legacy aCreator behavior.
For `MOBILE_STORY` only: `mobile_story_max_chars` integer 24..40, default 28; `emoji_policy` `NONE` (default) or `SPARING`. Historical `EXPRESSIVE` normalizes to `SPARING` for mobile only.
The limit is an editorial visible-grapheme segment limit, not a guaranteed physical screen width. Prefer natural paragraph wrapping and avoid gratuitous `<br>`; no user CSS required.
Existing article improvement: preserve recorded article-level style and maximum characters, overriding current site defaults; if absent, preserve source style without guessing.
No change to existing required JSON fields, status transitions, approval gates, or publication behavior.


## T08 RC6 Coverage / Evidence Contract
- `MOBILE_STORY` must preserve a fixed pre-draft Coverage Ledger (MUST/SHOULD/OPTIONAL); short sentences must not silently remove important procedures, conditions, safety notes, or FAQ.
- Quality Gate: compare Ledger with Outline, HTML and JSON; evidence-supported MUST missing => revise before PASS/PASS_WITH_WARNING. Evidence gaps follow the existing Publication Gate.
- A/B comparability requires the same pre-fixed Ledger. Differences from independently generated outlines alone do not establish a style-caused omission.
- Exempt only indivisible UI labels/paths and headings from mobile prose length; move explanatory notes into normal sentences, not UI-path exceptions.
- Third-party reproductions or community quotations of official text are `INDIRECT_QUOTE`, never `DIRECT_PRIMARY`/`VERIFIED` by themselves. Keep directness, scope, and freshness explicit.
- No change to required JSON schema, article.body_html equality, or legacy DESKTOP_FIRST behavior.
