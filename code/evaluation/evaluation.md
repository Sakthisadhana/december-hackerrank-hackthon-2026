# Evaluation

Scored cases: 500 | PASS 167 | REVIEW 125 | FAIL 208

## How decisions are reviewed
- **Evidence:** the evaluator rebuilds the as_of-safe evidence itself (rows reported after as_of are hidden) and checks the agent retrieved the brief and performance records, cited only IDs that exist in that evidence, and inspected creatives when it made creative claims.
- **Reasoning:** every reported primary/secondary value, status and meets_limit is recomputed from delivery, outcome and secondary snapshots and compared; analyzed comparisons must be visible completed tests; proposed tests need a decision rule.
- **Decision:** eligible scopes only, client campaign ads only, scope and ad caps, secondary limit, allocations + unallocated = budget; REVIEW flags budget left unallocated while passing options had headroom.
- Verdicts: **FAIL** = a hard violation or wrong number; **REVIEW** = warnings (pending-metric funding, unexplained leftover, creative claim without inspection, judge score <= 3); **PASS** = none.

## Verdict per case_id

| case_id | verdict | reasons | steps |
|---|---|---|---|
| case_36 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx6, submit_planx1 |
| case_37 | REVIEW | $65 unallocated while passing options had $35 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx2, submit_planx1 |
| case_38 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx4, compare_ratesx1, submit_planx1 |
| case_41 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, compare_ratesx1, sql_queryx1, submit_planx1 |
| case_43 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx2 |
| case_44 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_46 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, compare_ratesx1, submit_planx1 |
| case_47 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_48 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_49 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_50 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_52 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, compare_ratesx1, calcx3, submit_planx1 |
| case_54 | REVIEW | $89 unallocated while passing options had $79 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_55 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $60 unallocated while passing options had $60 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_57 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx2 |
| case_58 | REVIEW | $120 unallocated while passing options had $120 headroom; text mentions a date after as_of (check for leakage vs. a future test date) | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_59 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx10, submit_planx1 |
| case_60 | REVIEW | $150 unallocated while passing options had $150 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_61 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, compare_ratesx1, submit_planx1 |
| case_62 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_63 | FAIL | primary 15 != recomputed 48 for ad_28/scope_345; primary 9 != recomputed 64 for ad_29/scope_345 | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_64 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, inspect_creativex2, submit_planx1 |
| case_65 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, compare_ratesx1, submit_planx1 |
| case_67 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_68 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_70 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, compare_ratesx1, submit_planx1 |
| case_71 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx2 |
| case_72 | REVIEW | $120 unallocated while passing options had $120 headroom | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_73 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_74 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, compare_ratesx1, submit_planx1 |
| case_75 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, compare_ratesx1, inspect_creativex2, submit_planx1 |
| case_76 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, sql_queryx1, submit_planx1 |
| case_77 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, compare_ratesx1, sql_queryx1, submit_planx1 |
| case_78 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_80 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, compare_ratesx1, sql_queryx1, submit_planx1 |
| case_81 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx5, submit_planx1 |
| case_82 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx5, sql_queryx1, submit_planx1 |
| case_83 | REVIEW | question concerns creative but no inspection happened; $78 unallocated while passing options had $78 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx3, submit_planx1 |
| case_85 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $130 unallocated while passing options had $130 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_86 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_87 | REVIEW | $65 unallocated while passing options had $65 headroom; text mentions a date after as_of (check for leakage vs. a future test date) | tools: read_briefx1, get_case_evidencex1, submit_planx2 |
| case_88 | REVIEW | question concerns creative but no inspection happened; $166 unallocated while passing options had $149 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_89 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $150 unallocated while passing options had $150 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, compare_ratesx1, calcx1, submit_planx1 |
| case_90 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_91 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, calcx3, compare_ratesx1, submit_planx2 |
| case_93 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx2 |
| case_94 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx3, submit_planx1 |
| case_99 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx2, calcx2, compare_ratesx1, submit_planx1 |
| case_100 | REVIEW | question concerns creative but no inspection happened; $65 unallocated while passing options had $90 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_101 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_102 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_103 | REVIEW | $22 unallocated while passing options had $22 headroom | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx2 |
| case_106 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_107 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, sql_queryx1, compare_ratesx1, calcx1, submit_planx2 |
| case_109 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, sql_queryx1, submit_planx1 |
| case_111 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx2, submit_planx1 |
| case_112 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $120 unallocated while passing options had $120 headroom | tools: read_briefx1, get_case_evidencex1, compare_ratesx1, sql_queryx1, submit_planx1 |
| case_113 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_114 | REVIEW | $80 unallocated while passing options had $80 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_115 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_116 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, sql_queryx1, submit_planx1 |
| case_117 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_118 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_119 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_121 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_122 | REVIEW | creative claim with a reference but no creative was inspected; $108 unallocated while passing options had $71 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_123 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, compare_ratesx1, calcx1, submit_planx1 |
| case_124 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $145 unallocated while passing options had $145 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_126 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_127 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx2 |
| case_128 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $125 unallocated while passing options had $125 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_129 | REVIEW | $70 unallocated while passing options had $70 headroom; text mentions a date after as_of (check for leakage vs. a future test date) | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_131 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex3, submit_planx1 |
| case_132 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, inspect_creativex4, submit_planx1 |
| case_133 | REVIEW | $130 unallocated while passing options had $130 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_134 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, compare_ratesx1, calcx2, submit_planx1 |
| case_135 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_138 | REVIEW | question concerns creative but no inspection happened; $123 unallocated while passing options had $77 headroom | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_139 | REVIEW | $14.36 unallocated while passing options had $14.36 headroom; text mentions a date after as_of (check for leakage vs. a future test date) | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_140 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx4, submit_planx2 |
| case_141 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_142 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_143 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, compare_ratesx1, submit_planx1 |
| case_145 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx10, submit_planx2 |
| case_147 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, compare_ratesx1, submit_planx1 |
| case_148 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx2 |
| case_149 | REVIEW | $60 unallocated while passing options had $60 headroom | tools: read_briefx1, get_case_evidencex1, calcx5, submit_planx1 |
| case_150 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $63 unallocated while passing options had $35 headroom | tools: read_briefx1, get_case_evidencex1, calcx6, submit_planx1 |
| case_151 | FAIL | primary 37.17 != recomputed 4162.76 for ad_123/scope_394; primary 34.97 != recomputed 2692.76 for ad_124/scope_394 | tools: read_briefx1, get_case_evidencex1, calcx4, sql_queryx1, submit_planx1 |
| case_152 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_153 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_155 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, sql_queryx1, submit_planx1 |
| case_156 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $63 unallocated while passing options had $35 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_157 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_158 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx10, submit_planx1 |
| case_160 | REVIEW | $135 unallocated while passing options had $135 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, inspect_creativex1, calcx2, submit_planx1 |
| case_161 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, sql_queryx1, compare_ratesx1, calcx1, submit_planx1 |
| case_162 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_164 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $8.17 unallocated while passing options had $8.17 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx3, submit_planx1 |
| case_165 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_166 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_168 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, sql_queryx1, submit_planx1 |
| case_169 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_170 | REVIEW | $140 unallocated while passing options had $140 headroom | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_171 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_172 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $78 unallocated while passing options had $78 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx2, submit_planx1 |
| case_173 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_175 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx2, submit_planx1 |
| case_176 | REVIEW | $160 unallocated while passing options had $160 headroom | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_177 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_178 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_179 | FAIL | primary 4.4 != recomputed 198 for ad_09/scope_409; primary 5.69 != recomputed 153 for ad_11/scope_409 | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx3, submit_planx1 |
| case_180 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_182 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_183 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx5, submit_planx2 |
| case_184 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, sql_queryx1, compare_ratesx2, submit_planx1 |
| case_188 | REVIEW | $32 unallocated while passing options had $32 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, inspect_creativex2, submit_planx2 |
| case_189 | REVIEW | text mentions a date after as_of (check for leakage vs. a future test date) | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_190 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_191 | REVIEW | text mentions a date after as_of (check for leakage vs. a future test date) | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_192 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx2 |
| case_193 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, sql_queryx1, calcx1, submit_planx1 |
| case_195 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $100 unallocated while passing options had $90 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_196 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $160 unallocated while passing options had $160 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_197 | FAIL | primary 20 != recomputed 130 for ad_75/scope_417; primary 32 != recomputed 100 for ad_76/scope_417 | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_198 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx2 |
| case_199 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx5, sql_queryx1, submit_planx1 |
| case_200 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $160 unallocated while passing options had $160 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, compare_ratesx1, calcx1, submit_planx1 |
| case_201 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_202 | FAIL | primary 5.62 != recomputed 105 for ad_09/scope_421; primary 7.87 != recomputed 75 for ad_11/scope_421 | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_205 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_207 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $50 unallocated while passing options had $50 headroom | tools: read_briefx1, get_case_evidencex1, calcx5, submit_planx2 |
| case_208 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx4, submit_planx1 |
| case_209 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_210 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_211 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_212 | REVIEW | $78 unallocated while passing options had $35 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_213 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_214 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_215 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx1, calcx1, submit_planx1 |
| case_216 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_217 | REVIEW | $120 unallocated while passing options had $120 headroom | tools: read_briefx1, get_case_evidencex1, sql_queryx1, submit_planx1 |
| case_218 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_219 | REVIEW | question concerns creative but no inspection happened; $130 unallocated while passing options had $130 headroom | tools: read_briefx1, get_case_evidencex1, compare_ratesx1, submit_planx1 |
| case_221 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_222 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $125 unallocated while passing options had $125 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_224 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_225 | REVIEW | $82.06 unallocated while passing options had $157.06 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_226 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_227 | FAIL | primary 427.0 != recomputed 409.79 for ad_124/scope_435; $78 unallocated while passing options had $78 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_228 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_229 | REVIEW | $135 unallocated while passing options had $135 headroom | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, calcx1, submit_planx1 |
| case_231 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_232 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $68 unallocated while passing options had $68 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_233 | REVIEW | creative claim with a reference but no creative was inspected; $194 unallocated while passing options had $150 headroom | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx2 |
| case_234 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_235 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_236 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx2 |
| case_237 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx2 |
| case_238 | REVIEW | $65 unallocated while passing options had $65 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_240 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, inspect_creativex1, submit_planx1 |
| case_241 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_242 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_243 | FAIL | primary 36.95 != recomputed 7094.28 for ad_123/scope_447; primary 34.65 != recomputed 4574.28 for ad_124/scope_447 | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_244 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_245 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_246 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_247 | FAIL | primary 12 != recomputed 140 for ad_131/scope_451; primary 17 != recomputed 98 for ad_132/scope_451 | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_249 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_250 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_251 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_253 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_254 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_255 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_256 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_257 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, inspect_creativex2, submit_planx1 |
| case_258 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_260 | REVIEW | question concerns creative but no inspection happened; $60 unallocated while passing options had $60 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_261 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_263 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_264 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx6, submit_planx2 |
| case_265 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_266 | REVIEW | $65 unallocated while passing options had $35 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_267 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_268 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_270 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx2 |
| case_272 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_273 | FAIL | primary 18.93 != recomputed 5450.88 for ad_50/scope_1199; primary 16.91 != recomputed 3786.88 for ad_51/scope_1199 | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_274 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_275 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_276 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_277 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_281 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_282 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_283 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, inspect_creativex1, submit_planx1 |
| case_285 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_287 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_288 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_289 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, inspect_creativex1, submit_planx1 |
| case_290 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_291 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_293 | FAIL | primary 10 != recomputed 23 for ad_13/scope_291; secondary 8.33 != recomputed 8.0 for ad_13/scope_291; primary 7 != recomputed 18 for ad_12/scope_292; $20 unallocated while passing options had $26 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_294 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_295 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_296 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_297 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_298 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_299 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_300 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_302 | REVIEW | ad_181 in scope_229 funded with secondary status pending; creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_303 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_304 | FAIL | primary 3528 != recomputed 3132.7799999999997 for ad_124/scope_1227; primary 3528 != recomputed 3132.7799999999997 for ad_123/scope_1227 | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_305 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_306 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_307 | FAIL | primary 13 != recomputed 190 for ad_41/scope_480; primary 18 != recomputed 130 for ad_42/scope_480 | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_308 | FAIL | primary 12 != recomputed 70 for ad_131/scope_482; primary 8 != recomputed 98 for ad_132/scope_482 | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_309 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_311 | REVIEW | $60 unallocated while passing options had $60 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_312 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx2 |
| case_313 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_314 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_315 | REVIEW | $150 unallocated while passing options had $150 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_316 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_317 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_318 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_319 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx2 |
| case_320 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, inspect_creativex1, submit_planx2 |
| case_322 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_323 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_325 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_326 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_327 | REVIEW | $60 unallocated while passing options had $60 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx2 |
| case_328 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_329 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_330 | REVIEW | $68 unallocated while passing options had $35 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_331 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_332 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $50 unallocated while passing options had $50 headroom | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_333 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_334 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, inspect_creativex2, submit_planx1 |
| case_335 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_336 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_337 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_339 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx4, submit_planx1 |
| case_340 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx2 |
| case_342 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_343 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx7, submit_planx1 |
| case_346 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx7, submit_planx1 |
| case_347 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_348 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_349 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_350 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_351 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_352 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_353 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_354 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_355 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, compare_ratesx1, submit_planx1 |
| case_358 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_359 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, inspect_creativex1, submit_planx2 |
| case_360 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_361 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_362 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, sql_queryx2, submit_planx1 |
| case_364 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_365 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_366 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_367 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_370 | REVIEW | text mentions a date after as_of (check for leakage vs. a future test date) | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_371 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, inspect_creativex1, submit_planx1 |
| case_372 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_374 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, inspect_creativex2, submit_planx2 |
| case_375 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $15 unallocated while passing options had $15 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_376 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_377 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_378 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_379 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_380 | REVIEW | $135 unallocated while passing options had $135 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_382 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_383 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx2 |
| case_384 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_385 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_386 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx2 |
| case_387 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx1, sql_queryx1, submit_planx1 |
| case_388 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_389 | REVIEW | creative claim with a reference but no creative was inspected; $130 unallocated while passing options had $130 headroom | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_390 | REVIEW | $75 unallocated while passing options had $75 headroom | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_391 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, calcx2, submit_planx1 |
| case_392 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_393 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, submit_planx1 |
| case_394 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_395 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_396 | REVIEW | $60 unallocated while passing options had $35 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx2 |
| case_397 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_398 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_399 | REVIEW | ad_182 in scope_233 funded with secondary status pending; creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_400 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx2 |
| case_401 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_402 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_404 | REVIEW | question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx2 |
| case_406 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened; $73 unallocated while passing options had $73 headroom | tools: read_briefx1, get_case_evidencex1, calcx3, submit_planx1 |
| case_407 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex1, submit_planx1 |
| case_408 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_409 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, inspect_creativex2, submit_planx1 |
| case_411 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, compare_ratesx1, submit_planx1 |
| case_412 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_413 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_414 | REVIEW | creative claim with a reference but no creative was inspected | tools: read_briefx1, get_case_evidencex1, calcx1, submit_planx1 |
| case_415 | REVIEW | creative claim with a reference but no creative was inspected; question concerns creative but no inspection happened | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_416 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_417 | PASS | all checks passed | tools: read_briefx1, get_case_evidencex1, calcx2, submit_planx1 |
| case_418 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $225 headroom | tools:  |
| case_419 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $95 headroom | tools:  |
| case_421 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_422 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_423 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $70 headroom | tools:  |
| case_424 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_425 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_426 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $181 unallocated while passing options had $135 headroom | tools:  |
| case_427 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_429 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_430 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $107 headroom | tools:  |
| case_431 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_432 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_433 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $110 headroom | tools:  |
| case_434 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $280 headroom | tools:  |
| case_435 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_436 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_437 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_438 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_440 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_441 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $95 headroom | tools:  |
| case_442 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $126 headroom | tools:  |
| case_443 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $210 headroom | tools:  |
| case_444 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $95 headroom | tools:  |
| case_446 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $176 unallocated while passing options had $122 headroom | tools:  |
| case_447 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_448 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_449 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_450 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_451 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_452 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $300 headroom | tools:  |
| case_453 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_454 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_455 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_456 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_457 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_458 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_459 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $110 headroom | tools:  |
| case_460 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_461 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_462 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_463 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $97 headroom | tools:  |
| case_464 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_465 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $57 headroom | tools:  |
| case_466 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_467 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $195 headroom | tools:  |
| case_468 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $232 headroom | tools:  |
| case_469 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_470 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_471 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_472 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $97 headroom | tools:  |
| case_473 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_474 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_477 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_479 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_480 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $202 headroom | tools:  |
| case_481 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_482 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_483 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_484 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $280 headroom | tools:  |
| case_485 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_486 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_487 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_488 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $232 headroom | tools:  |
| case_490 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $204 unallocated while passing options had $163 headroom | tools:  |
| case_491 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_492 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $77 headroom | tools:  |
| case_494 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_495 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_497 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_498 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_499 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_500 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_501 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_502 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_503 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_505 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $110 headroom | tools:  |
| case_507 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_510 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_512 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $97 headroom | tools:  |
| case_513 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_514 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $62 headroom | tools:  |
| case_515 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $65 headroom | tools:  |
| case_516 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_517 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_518 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_519 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $280 headroom | tools:  |
| case_520 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_521 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_522 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_523 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_525 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_526 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $100 headroom | tools:  |
| case_528 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_529 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $97 headroom | tools:  |
| case_531 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_532 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_533 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $90 headroom | tools:  |
| case_534 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_535 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_536 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_537 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $100 headroom | tools:  |
| case_538 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_539 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_541 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_542 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_543 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_544 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_545 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_546 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $107 headroom | tools:  |
| case_547 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_548 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_550 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_551 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_552 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $105 headroom | tools:  |
| case_553 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_554 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_555 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_556 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $107 headroom | tools:  |
| case_557 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $62 headroom | tools:  |
| case_559 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_561 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_562 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_565 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_567 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_568 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_569 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_570 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_571 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_572 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_573 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_574 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $225 headroom | tools:  |
| case_575 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $110 headroom | tools:  |
| case_576 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $67 headroom | tools:  |
| case_577 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_578 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_579 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_580 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_581 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_582 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $300 headroom | tools:  |
| case_584 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $115 headroom | tools:  |
| case_585 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $110 headroom | tools:  |
| case_586 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_587 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_588 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_589 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $187 headroom | tools:  |
| case_590 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_591 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $112 headroom | tools:  |
| case_592 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $204 unallocated while passing options had $147 headroom | tools:  |
| case_593 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_595 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $300 headroom | tools:  |
| case_596 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_597 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_598 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $207 unallocated while passing options had $142 headroom | tools:  |
| case_599 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_600 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $50 headroom | tools:  |
| case_601 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_602 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_603 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_604 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_605 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $107 headroom | tools:  |
| case_606 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_607 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_608 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_609 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_610 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_611 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $125 headroom | tools:  |
| case_612 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_613 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $145 unallocated while passing options had $145 headroom | tools:  |
| case_614 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $135 unallocated while passing options had $135 headroom | tools:  |
| case_617 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $125 unallocated while passing options had $187 headroom | tools:  |
| case_618 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $90 headroom | tools:  |
| case_619 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_620 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $105 headroom | tools:  |
| case_621 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_622 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $195 headroom | tools:  |
| case_624 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_625 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_626 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $160 headroom | tools:  |
| case_627 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_628 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $160 unallocated while passing options had $150 headroom | tools:  |
| case_629 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $77 headroom | tools:  |
| case_631 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $75 headroom | tools:  |
| case_632 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $155 unallocated while passing options had $155 headroom | tools:  |
| case_634 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read | tools:  |
| case_635 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $130 unallocated while passing options had $130 headroom | tools:  |
| case_638 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_639 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $150 unallocated while passing options had $150 headroom | tools:  |
| case_640 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_641 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $120 unallocated while passing options had $120 headroom | tools:  |
| case_642 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
| case_643 | FAIL | decided without retrieving any performance evidence; fallback row: agent produced no validated plan; brief never read; $140 unallocated while passing options had $140 headroom | tools:  |
