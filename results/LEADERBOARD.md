# Forcebench v0.3.0 results

Generated 2026-12-20T14:31:10+00:00. Scores are pass@1 in percent. The overall score is the average over suites, with a 95% bootstrap confidence interval; complete entries are ranked by it (#), the full and the lite set separately. **Partial** entries have not finished every suite (a suite is finished when every task has a graded answer and no answer is pending): they have no overall score and no rank, and are listed after the complete entries, most suites complete first. Their suite scores are shown; scores of suites still in progress are marked \*. **Legacy** answers were generated with an older protocol (not streamed, with client retries, partly through a proxy); they are never merged with current answers and count as pending until they are regenerated. The **lite** set is a fixed 4-tasks-per-suite subset used for effort sweeps; compare lite rows only with lite rows. **No answer** is the share of answers where the model used its whole token budget before answering (or returned nothing); they count as failed. **c@3** is the overall score within three attempts, each retry shown what the environment reported about the last (deploy and test errors), with the failed answers it fixed; — until the attempts are done.

## Provisional ranking, full set: 8 of 17 suites (142 tasks)

Every entry scored on the same suites, the ones all of them have complete: Salesforce APIs, Salesforce CLI, Salesforce docs, fflib Enterprise Patterns, Lightning Web Components, Nonprofit Success Pack, Packaging, Trigger Actions Framework.

| # | model | quant | engine | effort | score (95% CI) |
|---|---|---|---|---|---|
| 1 | Claude Fable 5.2 | Unknown | Unknown | high | 99 (98 to 100) |
| 2 | Claude Fable 5.2 | Unknown | Unknown | low | 94 (90 to 98) |
| 3 | Claude Opus 5.5 | Unknown | Unknown | medium | 94 (90 to 98) |
| 4 | Gemini 4 Argon | Unknown | Unknown | medium | 94 (90 to 97) |
| 5 | Claude Opus 5.5 | Unknown | Unknown | low | 93 (88 to 96) |
| 6 | Claude Opus 5.5 | Unknown | Unknown | high | 92 (88 to 96) |
| 7 | Claude Sonnet 5.5 | Unknown | Unknown | high | 90 (85 to 94) |
| 8 | Gemini 4 Argon | Unknown | Unknown | low | 89 (84 to 94) |
| 9 | Gemini 4 Argon | Unknown | Unknown | high | 89 (84 to 94) |
| 10 | Muse Wonder | Unknown | Unknown | medium | 88 (83 to 93) |
| 11 | Grok 4.6 | Unknown | Unknown | high | 87 (82 to 92) |
| 12 | Claude Sonnet 5.5 | Unknown | Unknown | medium | 85 (79 to 90) |
| 13 | Claude Sonnet 5.5 | Unknown | Unknown | low | 84 (78 to 90) |
| 14 | GPT-6 Astra | Unknown | Unknown | medium | 83 (77 to 88) |
| 15 | Grok 4.7 | Unknown | Unknown | high | 82 (76 to 88) |
| 16 | GPT-6 Astra | Unknown | Unknown | high | 81 (75 to 86) |
| 17 | Muse Wonder | Unknown | Unknown | max | 81 (74 to 86) |
| 18 | Claude Opus 4.8 | Unknown | Unknown | medium | 80 (74 to 86) |
| 19 | Gemini 3.8 Flash | Unknown | Unknown | medium | 80 (73 to 86) |
| 20 | GPT-5.6 Sol | Unknown | Unknown | medium | 79 (73 to 86) |
| 21 | Claude Opus 4.8 | Unknown | Unknown | high | 79 (73 to 85) |
| 22 | GPT-6.1 Sol | Unknown | Unknown | high | 77 (71 to 83) |
| 23 | Claude Fable 5.1 | Unknown | Unknown | high | 77 (70 to 83) |
| 24 | Muse Wonder | Unknown | Unknown | low | 76 (69 to 82) |
| 25 | Claude Opus 4.8 | Unknown | Unknown | low | 75 (69 to 82) |
| 26 | Muse Wonder | Unknown | Unknown | high | 75 (68 to 82) |
| 27 | Claude Opus 4.8 | Unknown | Unknown | off | 72 (65 to 78) |
| 28 | DeepSeek V4.1 Flash | FP8 | Unknown | high | 71 (64 to 78) |
| 29 | GPT-6 Luna | Unknown | Unknown | medium | 70 (63 to 77) |
| 30 | Claude Sonnet 5 | Unknown | Unknown | high | 68 (61 to 75) |
| 31 | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | high | 67 (60 to 73) |
| 32 | Claude Haiku 5.5 | Unknown | Unknown | medium | 66 (59 to 74) |
| 33 | Claude Haiku 5.5 | Unknown | Unknown | high | 66 (59 to 73) |
| 34 | DeepSeek V4.1 Flash | Native FP8, FP4 experts | SGLang | high | 66 (59 to 73) |
| 35 | DeepSeek V4.1 Flash | EXL3 2.9bpw | vLLM + ExLlamaV3 | high | 65 (57 to 72) |
| 36 | DeepSeek V4.1 Flash 1017 | Native FP8, FP4 experts | SGLang | high | 64 (57 to 72) |
| 37 | Claude Sonnet 5 | Unknown | Unknown | medium | 64 (57 to 71) |
| 38 | Claude Haiku 5.5 | Unknown | Unknown | low | 62 (54 to 69) |
| 39 | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | low | 61 (54 to 69) |
| 40 | Mistral 5 Flash | MXFP4 experts, BF16 (as released) | vLLM (Mistral fork) | high | 60 (53 to 67) |
| 41 | MiMo V2.6 Pro | FP8 | Unknown | on | 60 (52 to 67) |
| 42 | DeepSeek V4 Pro | FP8 | Unknown | high | 59 (51 to 66) |
| 43 | Claude Sonnet 5 | Unknown | Unknown | off | 55 (47 to 62) |
| 44 | Claude Sonnet 5 | Unknown | Unknown | low | 53 (45 to 60) |
| 45 | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | off | 50 (43 to 58) |
| 46 | Inkling Small | FP8 | Unknown | high | 48 (41 to 55) |
| 47 | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | high | 46 (38 to 54) |
| 48 | GLM-5.3 Flash | FP8 | Unknown | high | 46 (38 to 54) |
| 49 | Mistral 5 Nano | MXFP4 experts, MXFP8 (as released) | vLLM (Mistral fork) | high | 44 (36 to 51) |
| 50 | GLM-5.3 | FP8 | Unknown | low | 43 (35 to 51) |
| 51 | Qwen3.8 Flash-Next | MLX 4-bit | MTPLX | medium | 40 (32 to 48) |
| 52 | Claude Haiku 4.5 | Unknown | Unknown | on | 39 (31 to 47) |
| 53 | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | high | 39 (32 to 46) |
| 54 | Nemotron 3 Ultra | Unknown | Unknown | on | 39 (31 to 47) |
| 55 | Mistral Large 4 | Unknown | Unknown | high | 39 (31 to 47) |
| 56 | Qwen3.8 Flash-Next | NVFP4 | vLLM | medium | 37 (30 to 45) |
| 57 | MiMo V2.6 Flash | FP8 + MXFP4 experts | SGLang | on | 36 (28 to 44) |
| 58 | Gemma 4 31B | QAT W4A16 | vLLM | on | 34 (27 to 41) |
| 59 | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | off | 34 (27 to 42) |
| 60 | MiMo V2.6 Flash | FP8 | Unknown | on | 34 (26 to 41) |
| 61 | Nemotron 3.5 Super VL | NVFP4 mixed precision (NVIDIA ModelOpt) | TensorFold (Zig) | on | 34 (26 to 41) |
| 62 | DeepSeek V4 Flash Vision (exp) | FP8 + FP4 experts | vLLM | high | 33 (26 to 40) |
| 63 | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | low | 33 (26 to 40) |
| 64 | Claude Haiku 4.5 | Unknown | Unknown | off | 33 (25 to 40) |
| 65 | Qwen3.8 Flash-Next | MLX 4-bit | TensorFold | medium | 32 (25 to 40) |
| 66 | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | 30 (23 to 38) |
| 67 | Gemma 4 26B-A4B | NVFP4 | vLLM | on | 30 (23 to 37) |
| 68 | Muse Glimmer 30B | NVFP4 + FP8 mixed (NVIDIA ModelOpt) | vLLM | high | 30 (23 to 37) |
| 69 | Muse Glimmer 1.5 30B | NVFP4 (as released) | vLLM | xhigh | 30 (23 to 37) |
| 70 | Qwen4 35B-A3B | FP8, MXFP4 experts | vLLM | high | 29 (22 to 37) |
| 71 | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | 28 (21 to 35) |
| 72 | MiniMax M3.1 Flash | NVFP4 experts, MXFP8 (QAT) | vLLM | high | 26 (20 to 33) |
| 73 | Qwen3.8 27B | MLX 8-bit | MTPLX | low | 26 (19 to 33) |
| 74 | Qwen3.8 Flash-Next | Unknown | Unknown | on | 25 (19 to 33) |
| 75 | Nemotron 3 Super | Unknown | Unknown | on | 23 (17 to 30) |
| 76 | Laguna S 2.1 | FP4 | Unknown | on | 23 (16 to 30) |
| 77 | Qwen3.8 27B | MLX 4-bit | MTPLX | low | 23 (16 to 30) |
| 78 | Qwen3.8 27B | AWQ-INT4 | vLLM | medium | 22 (16 to 28) |
| 79 | Qwen3.8 27B | Splash 4-bit | Splash | low | 21 (15 to 28) |
| 80 | Qwen3.6 35B-A3B | NVFP4 | vLLM | on | 19 (13 to 26) |
| 81 | Qwen3.8 27B | AWQ-INT4 | vLLM | low | 19 (13 to 25) |
| 82 | Ornith 1.5 122B | NVFP4 experts, FP8 attention (NVIDIA ModelOpt) | vLLM | on | 19 (13 to 25) |
| 83 | Qwen3.8 27B | AWQ-INT4 | vLLM | xhigh | 19 (13 to 25) |
| 84 | Ling 3.0 Flash | BF16 | Unknown | on | 19 (13 to 25) |
| 85 | Nemotron 3.5 Bolt | IQ2_XXS + NVFP4 + Q8_0 mixed (NVIDIA ModelOpt) | TensorFold (Zig) | on | 15 (10 to 21) |
| 86 | MiniCPM-V 4.7 35B-A3B | BF16 | vLLM | on | 15 (10 to 21) |
| 87 | Nemotron 3.5 Lightning | NVFP4 | Unknown | on | 14 (9 to 20) |
| 88 | MiniCPM-V 4.7 35B-A3B | INT4 W4A16 experts, BF16 dense | vLLM | on | 14 (9 to 20) |
| 89 | Nemotron-Labs Cascade-3 30B-A3B | NVFP4 post-training quant (NVIDIA ModelOpt) | vLLM | on | 9 (4 to 14) |

## All entries

| # | model | quant | engine | effort | set | overall (95% CI) | c@3 | status | apex | api | ci | cli | diagnose | docs | fflib | flow | limits | lwc | npsp | packaging | permissions | scratch-def | security | soql | taf | no answer | out tok | s/task |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Claude Fable 5.2 | Unknown | Unknown | high | full | 94 (92 to 97) | 96 (9/25 fixed) | complete | 94 | 94 | 82 | 100 | 94 | 100 | 100 | 89 | 92 | 100 | 100 | 100 | 94 | 83 | 82 | 100 | 100 | 0 | 5574 | 53 |
| 2 | Claude Fable 5.2 | Unknown | Unknown | low | full | 93 (90 to 95) | 96 (11/28 fixed) | complete | 91 | 88 | 100 | 100 | 98 | 88 | 94 | 83 | 92 | 100 | 94 | 94 | 94 | 83 | 84 | 100 | 94 | 0 | 2151 | 20 |
| 3 | Claude Opus 5.5 | Unknown | Unknown | low | full | 92 (89 to 94) | 95 (13/31 fixed) | complete | 91 | 76 | 94 | 100 | 98 | 100 | 94 | 89 | 100 | 100 | 81 | 94 | 88 | 72 | 84 | 100 | 94 | 0 | 1566 | 14 |
| 4 | Claude Opus 5.5 | Unknown | Unknown | high | full | 92 (89 to 94) | 94 (11/32 fixed) | complete | 94 | 82 | 82 | 100 | 94 | 100 | 89 | 83 | 100 | 100 | 81 | 94 | 94 | 89 | 84 | 100 | 89 | 0 | 3276 | 30 |
| 5 | Claude Opus 5.5 | Unknown | Unknown | medium | full | 91 (88 to 93) | 94 (16/39 fixed) | complete | 88 | 94 | 88 | 100 | 94 | 94 | 94 | 89 | 100 | 100 | 81 | 94 | 82 | 72 | 73 | 100 | 94 | 0 | 2422 | 22 |
| 6 | Claude Sonnet 5.5 | Unknown | Unknown | high | full | 83 (79 to 86) | 91 (33/70 fixed) | complete | 71 | 88 | 100 | 100 | 94 | 94 | 78 | 67 | 72 | 100 | 81 | 83 | 76 | 44 | 69 | 92 | 94 | 0 | 2597 | 18 |
| 7 | Claude Sonnet 5.5 | Unknown | Unknown | low | full | 79 (75 to 83) | 90 (36/75 fixed) | complete | 65 | 88 | 88 | 100 | 94 | 88 | 61 | 50 | 88 | 100 | 75 | 67 | 82 | 33 | 84 | 92 | 94 | 0 | 1285 | 9 |
| 8 | Claude Fable 5.1 | Unknown | Unknown | high | full | 78 (74 to 82) | 88 (37/79 fixed) | complete | 82 | 35 | 82 | 65 | 89 | 94 | 78 | 83 | 88 | 100 | 75 | 78 | 82 | 44 | 76 | 92 | 89 | 0 | 3108 | 37 |
| 9 | Claude Sonnet 5.5 | Unknown | Unknown | medium | full | 78 (74 to 82) | 89 (39/83 fixed) | complete | 65 | 88 | 88 | 95 | 91 | 88 | 56 | 44 | 80 | 100 | 81 | 78 | 82 | 22 | 78 | 92 | 94 | 0 | 1525 | 11 |
| 10 | Claude Opus 4.8 | Unknown | Unknown | high | full | 76 (72 to 80) | 85 (36/94 fixed) | complete | 56 | 82 | 88 | 100 | 96 | 82 | 72 | 89 | 72 | 100 | 81 | 78 | 76 | 28 | 60 | 96 | 33 | 1 | 3883 | 48 |
| 11 | Claude Opus 4.8 | Unknown | Unknown | medium | full | 74 (70 to 79) | 87 (45/100 fixed) | complete | 68 | 94 | 94 | 100 | 89 | 88 | 72 | 67 | 64 | 89 | 81 | 78 | 71 | 22 | 58 | 92 | 39 | 0 | 2934 | 36 |
| 12 | Claude Opus 4.8 | Unknown | Unknown | low | full | 70 (66 to 75) | 84 (49/112 fixed) | complete | 62 | 94 | 100 | 100 | 94 | 88 | 61 | 50 | 68 | 94 | 75 | 56 | 59 | 22 | 58 | 84 | 33 | 0 | 1801 | 22 |
| 13 | Claude Opus 4.8 | Unknown | Unknown | off | full | 68 (64 to 72) | 81 (48/122 fixed) | complete | 59 | 88 | 100 | 95 | 87 | 88 | 61 | 39 | 68 | 89 | 56 | 61 | 59 | 28 | 56 | 88 | 33 | 0 | 1625 | 19 |
| 14 | Claude Sonnet 5 | Unknown | Unknown | high | full | 66 (61 to 70) | 77 (41/128 fixed) | complete | 53 | 88 | 59 | 75 | 89 | 65 | 50 | 78 | 64 | 100 | 62 | 67 | 59 | 22 | 60 | 88 | 39 | 0 | 5425 | 55 |
| 15 | Claude Haiku 5.5 | Unknown | Unknown | medium | full | 65 (61 to 70) | 76 (41/129 fixed) | complete | 56 | 88 | 94 | 75 | 89 | 71 | 50 | 39 | 80 | 89 | 69 | 50 | 65 | 17 | 64 | 72 | 39 | 0 | 4428 | 19 |
| 16 | Claude Haiku 5.5 | Unknown | Unknown | high | full | 63 (58 to 67) | 76 (58/146 fixed) | complete | 59 | 88 | 88 | 75 | 77 | 76 | 44 | 50 | 72 | 94 | 62 | 50 | 59 | 22 | 40 | 72 | 39 | 3 | 7769 | 33 |
| 17 | Claude Sonnet 5 | Unknown | Unknown | medium | full | 62 (57 to 66) | 76 (53/144 fixed) | complete | 50 | 82 | 53 | 75 | 87 | 76 | 50 | 61 | 68 | 94 | 50 | 50 | 65 | 28 | 56 | 68 | 33 | 0 | 2821 | 29 |
| 18 | Claude Haiku 5.5 | Unknown | Unknown | low | full | 61 (56 to 65) | 74 (47/143 fixed) | complete | 53 | 76 | 76 | 80 | 89 | 71 | 39 | 33 | 72 | 94 | 56 | 50 | 59 | 11 | 62 | 80 | 28 | 0 | 3148 | 13 |
| 19 | Claude Haiku 4.5 | Unknown | Unknown | on | full | 37 (33 to 42) | 50 (53/237 fixed) | complete | 38 | 41 | 41 | 30 | 60 | 41 | 39 | 6 | 48 | 72 | 38 | 22 | 47 | 6 | 33 | 44 | 28 | 0 | 6554 | 53 |
| 20 | Claude Haiku 4.5 | Unknown | Unknown | off | full | 29 (25 to 34) | 44 (64/276 fixed) | complete | 26 | 41 | 47 | 30 | 38 | 41 | 28 | 6 | 28 | 50 | 31 | 17 | 24 | 6 | 11 | 52 | 22 | 0 | 1346 | 11 |
| 21 | Nemotron-Labs Cascade-3 30B-A3B | NVFP4 post-training quant (NVIDIA ModelOpt) | vLLM | on | full | 10 (7 to 14) | 15 (25/347 fixed) | complete | 6 | 24 | 18 | 0 | 13 | 6 | 0 | 0 | 12 | 6 | 19 | 11 | 24 | 0 | 11 | 24 | 6 | 26 | 19808 | 141 |
| — | Claude Sonnet 5 | Unknown | Unknown | low | full | — | — | partial (8/17 suites complete) | 80\* | 71 | 50\* | 65 | - | 24 | 50 | 38\* | 68\* | 89 | 56 | 39 | 67\* | 12\* | - | 79\* | 28 | 0 | 747 | 7 |
| — | Claude Sonnet 5 | Unknown | Unknown | off | full | — | — | partial (8/17 suites complete) | 85\* | 76 | 44\* | 70 | - | 24 | 50 | 50\* | 63\* | 94 | 56 | 39 | 67\* | 19\* | - | 84\* | 28 | 0 | 935 | 9 |
| — | DeepSeek V4 Flash Vision (exp) | FP8 + FP4 experts | vLLM | high | full | — | — | partial (8/17 suites complete) | 25\* | 47 | 50\* | 50 | - | 29 | 11 | 6\* | 74\* | 50 | 19 | 28 | 33\* | 19\* | - | 74\* | 28 | 19 | 15886 | 927 |
| — | DeepSeek V4 Pro | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 45\* | 65 | 62\* | 80 | - | 53 | 39 | 6\* | 74\* | 83 | 56 | 28 | 67\* | 25\* | - | 89\* | 67 | 6 | 11324 | 161 |
| — | DeepSeek V4.1 Flash 1017 | Native FP8, FP4 experts | SGLang | high | full | — | — | partial (8/17 suites complete) | 60\* | 71 | 81\* | 85 | - | 59 | 39 | 25\* | 68\* | 89 | 50 | 44 | 60\* | 19\* | - | 84\* | 78 | 3 | 9068 | 626 |
| — | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 55\* | 94 | 81\* | 85 | - | 71 | 22 | 38\* | 63\* | 89 | 50 | 50 | 53\* | 12\* | - | 89\* | 72 | 2 | 7794 | 91 |
| — | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | low | full | — | — | partial (8/17 suites complete) | 60\* | 82 | 62\* | 75 | - | 59 | 28 | 25\* | 63\* | 83 | 69 | 39 | 47\* | 12\* | - | 95\* | 56 | 2 | 5291 | 101 |
| — | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | off | full | — | — | partial (8/17 suites complete) | 55\* | 65 | 56\* | 50 | - | 76 | 33 | 12\* | 53\* | 83 | 31 | 28 | 47\* | 19\* | - | 74\* | 33 | 0 | 741 | 11 |
| — | DeepSeek V4.1 Flash | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 55\* | 82 | 88\* | 85 | - | 71 | 33 | 19\* | 74\* | 94 | 56 | 61 | 53\* | 6\* | - | 84\* | 83 | 0 | 9729 | 193 |
| — | DeepSeek V4.1 Flash | EXL3 2.9bpw | vLLM + ExLlamaV3 | high | full | — | — | partial (8/17 suites complete) | 55\* | 76 | 75\* | 85 | - | 59 | 44 | 19\* | 74\* | 83 | 69 | 22 | 67\* | 19\* | - | 84\* | 78 | 6 | 7526 | 322 |
| — | DeepSeek V4.1 Flash | Native FP8, FP4 experts | SGLang | high | full | — | — | partial (8/17 suites complete) | 55\* | 88 | 81\* | 80 | - | 71 | 33 | 6\* | 68\* | 89 | 62 | 39 | 53\* | 19\* | - | 84\* | 67 | 8 | 9766 | 394 |
| — | Gemini 3.8 Flash | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 85\* | 88 | 88\* | 85 | - | 82 | 56 | 81\* | 95\* | 100 | 75 | 67 | 73\* | 19\* | - | 95\* | 83 | 0 | 7486 | 68 |
| — | Gemini 4 Argon | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 95\* | 94 | 88\* | 95 | - | 88 | 78 | 94\* | 100\* | 100 | 75 | 89 | 87\* | 75\* | - | 100\* | 94 | 1 | 5430 | 63 |
| — | Gemini 4 Argon | Unknown | Unknown | low | full | — | — | partial (8/17 suites complete) | 95\* | 88 | 100\* | 95 | - | 88 | 78 | 100\* | 100\* | 100 | 88 | 78 | 87\* | 62\* | - | 100\* | 100 | 0 | 608 | 13 |
| — | Gemini 4 Argon | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 85\* | 94 | 94\* | 95 | - | 88 | 83 | 94\* | 100\* | 94 | 100 | 94 | 87\* | 56\* | - | 95\* | 100 | 0 | 719 | 13 |
| — | Gemma 4 26B-A4B | NVFP4 | vLLM | on | full | — | — | partial (8/17 suites complete) | 50\* | 35 | 31\* | 15 | - | 47 | 0 | 6\* | 68\* | 67 | 38 | 11 | 27\* | 12\* | - | 68\* | 28 | 0 | 5922 | 47 |
| — | Gemma 4 31B | QAT W4A16 | vLLM | on | full | — | — | partial (8/17 suites complete) | 35\* | 47 | 56\* | 15 | - | 53 | 6 | 0\* | 74\* | 72 | 44 | 17 | 27\* | 6\* | - | 63\* | 22 | 0 | 2838 | 43 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | high | full | — | — | partial (8/17 suites complete) | 40\* | 29 | 56\* | 45 | - | 65 | 0 | 6\* | 53\* | 67 | 44 | 39 | 33\* | 6\* | - | 74\* | 22 | 2 | 4113 | 180 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | high | full | — | — | partial (8/17 suites complete) | 40\* | 47 | 56\* | 50 | - | 65 | 17 | 12\* | 58\* | 61 | 62 | 39 | 33\* | 25\* | - | 89\* | 28 | 2 | 3489 | 216 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | low | full | — | — | partial (8/17 suites complete) | 25\* | 41 | 50\* | 25 | - | 65 | 6 | 19\* | 58\* | 44 | 25 | 44 | 40\* | 6\* | - | 74\* | 11 | 0 | 738 | 43 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | off | full | — | — | partial (8/17 suites complete) | 30\* | 53 | 56\* | 35 | - | 47 | 11 | 12\* | 47\* | 44 | 31 | 33 | 27\* | 0\* | - | 79\* | 17 | 0 | 2415 | 148 |
| — | GLM-5.3 Flash | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 60\* | 71 | 62\* | 55 | - | 53 | 17 | 6\* | 58\* | 67 | 38 | 33 | 47\* | 19\* | - | 84\* | 33 | 1 | 3524 | 73 |
| — | GLM-5.3 | FP8 | Unknown | low | full | — | — | partial (8/17 suites complete) | 50\* | 53 | 69\* | 35 | - | 65 | 17 | 6\* | 37\* | 50 | 38 | 33 | 53\* | 6\* | - | 79\* | 56 | 0 | 766 | 17 |
| — | GPT-5.6 Sol | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 65\* | 76 | 88\* | 95 | - | 88 | 39 | 88\* | 89\* | 89 | 81 | 89 | 80\* | 50\* | - | 100\* | 78 | 0 | 1447 | 16 |
| — | GPT-6 Astra | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 85\* | 100 | 94\* | 100 | - | 88 | 56 | 88\* | 100\* | 94 | 81 | 94 | 93\* | 25\* | - | 100\* | 33 | 0 | 1834 | 24 |
| — | GPT-6 Astra | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 90\* | 88 | 100\* | 100 | - | 94 | 61 | 88\* | 100\* | 94 | 81 | 100 | 100\* | 31\* | - | 100\* | 44 | 0 | 860 | 12 |
| — | GPT-6 Luna | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 65\* | 71 | 75\* | 90 | - | 88 | 44 | 38\* | 79\* | 83 | 75 | 61 | 60\* | 25\* | - | 89\* | 44 | 0 | 1542 | 20 |
| — | GPT-6.1 Sol | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 85\* | 88 | 94\* | 100 | - | 88 | 50 | 81\* | 100\* | 94 | 69 | 94 | 100\* | 38\* | - | 100\* | 33 | 0 | 1478 | 30 |
| — | Grok 4.6 | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 80\* | 76 | 94\* | 100 | - | 76 | 83 | 100\* | 89\* | 100 | 94 | 78 | 87\* | 50\* | - | 95\* | 89 | 0 | 6293 | 101 |
| — | Grok 4.7 | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 70\* | 88 | 81\* | 100 | - | 88 | 50 | 75\* | 95\* | 100 | 88 | 67 | 80\* | 56\* | - | 95\* | 78 | 0 | 13485 | 190 |
| — | Inkling Small | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 40\* | 53 | 56\* | 40 | - | 53 | 6 | 19\* | 63\* | 94 | 38 | 44 | 27\* | 25\* | - | 84\* | 56 | 0 | 5487 | 54 |
| — | Laguna S 2.1 | FP4 | Unknown | on | full | — | — | partial (8/17 suites complete) | 20\* | 29 | 38\* | 10 | - | 41 | 11 | 6\* | 32\* | 44 | 19 | 17 | 20\* | 0\* | - | 63\* | 11 | 3 | 3510 | 68 |
| — | Ling 3.0 Flash | BF16 | Unknown | on | full | — | — | partial (8/17 suites complete) | 25\* | 29 | 31\* | 0 | - | 18 | 0 | 0\* | 37\* | 39 | 25 | 17 | 20\* | 6\* | - | 58\* | 22 | 2 | 4982 | 93 |
| — | MiMo V2.6 Flash | FP8 + MXFP4 experts | SGLang | on | full | — | — | partial (8/17 suites complete) | 55\* | 29 | 31\* | 40 | - | 35 | 22 | 6\* | 47\* | 50 | 38 | 33 | 33\* | 6\* | - | 68\* | 39 | 26 | 14098 | 1757 |
| — | MiMo V2.6 Flash | FP8 | Unknown | on | full | — | — | partial (8/17 suites complete) | 50\* | 41 | 38\* | 40 | - | 35 | 17 | 6\* | 37\* | 56 | 19 | 28 | 20\* | 6\* | - | 79\* | 33 | 23 | 13127 | 293 |
| — | MiMo V2.6 Pro | FP8 | Unknown | on | full | — | — | partial (8/17 suites complete) | 55\* | 71 | 50\* | 75 | - | 53 | 28 | 6\* | 79\* | 78 | 50 | 33 | 53\* | 19\* | - | 89\* | 89 | 21 | 14140 | 405 |
| — | MiniCPM-V 4.7 35B-A3B | BF16 | vLLM | on | full | — | — | partial (8/17 suites complete) | 15\* | 29 | 31\* | 0 | - | 29 | 0 | 0\* | 26\* | 17 | 25 | 6 | 20\* | 12\* | - | 58\* | 17 | 1 | 1934 | 148 |
| — | MiniCPM-V 4.7 35B-A3B | INT4 W4A16 experts, BF16 dense | vLLM | on | full | — | — | partial (8/17 suites complete) | 10\* | 18 | 31\* | 5 | - | 29 | 0 | 0\* | 37\* | 6 | 25 | 17 | 13\* | 6\* | - | 37\* | 11 | 2 | 2476 | 16 |
| — | MiniMax M3.1 Flash | NVFP4 experts, MXFP8 (QAT) | vLLM | high | full | — | — | partial (8/17 suites complete) | 15\* | 29 | 25\* | 15 | - | 47 | 0 | 6\* | 37\* | 56 | 19 | 22 | 20\* | 6\* | - | 47\* | 22 | 0 | 9727 | 812 |
| — | Mistral 5 Flash | MXFP4 experts, BF16 (as released) | vLLM (Mistral fork) | high | full | — | — | partial (8/17 suites complete) | 85\* | 76 | 50\* | 65 | - | 24 | 33 | 19\* | 63\* | 100 | 56 | 39 | 53\* | 12\* | - | 89\* | 83 | 0 | 5566 | 370 |
| — | Mistral 5 Nano | MXFP4 experts, MXFP8 (as released) | vLLM (Mistral fork) | high | full | — | — | partial (8/17 suites complete) | 35\* | 53 | 31\* | 35 | - | 35 | 17 | 12\* | 74\* | 83 | 38 | 17 | 60\* | 0\* | - | 74\* | 72 | 3 | 7570 | 603 |
| — | Mistral Large 4 | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 35\* | 35 | 56\* | 40 | - | 65 | 22 | 0\* | 53\* | 61 | 25 | 28 | 47\* | 25\* | - | 74\* | 33 | 28 | 15629 | 233 |
| — | Muse Glimmer 1.5 30B | NVFP4 (as released) | vLLM | xhigh | full | — | — | partial (8/17 suites complete) | 30\* | 41 | 38\* | 25 | - | 24 | 6 | 6\* | 74\* | 61 | 38 | 22 | 40\* | 12\* | - | 63\* | 22 | 2 | 7987 | 64 |
| — | Muse Glimmer 30B | NVFP4 + FP8 mixed (NVIDIA ModelOpt) | vLLM | high | full | — | — | partial (8/17 suites complete) | 60\* | 35 | 38\* | 30 | - | 41 | 6 | 12\* | 58\* | 61 | 38 | 11 | 27\* | 6\* | - | 47\* | 17 | 0 | 4060 | 78 |
| — | Muse Wonder | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 70\* | 76 | 81\* | 90 | - | 71 | 50 | 56\* | 74\* | 94 | 69 | 61 | 67\* | 31\* | - | 89\* | 89 | 0 | 4433 | 42 |
| — | Muse Wonder | Unknown | Unknown | low | full | — | — | partial (8/17 suites complete) | 85\* | 82 | 81\* | 95 | - | 76 | 39 | 31\* | 95\* | 94 | 62 | 72 | 73\* | 25\* | - | 89\* | 83 | 0 | 2009 | 18 |
| — | Muse Wonder | Unknown | Unknown | max | full | — | — | partial (8/17 suites complete) | 80\* | 82 | 81\* | 100 | - | 76 | 50 | 25\* | 89\* | 94 | 75 | 67 | 87\* | 31\* | - | 89\* | 100 | 1 | 8308 | 81 |
| — | Muse Wonder | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 75\* | 94 | 75\* | 100 | - | 82 | 67 | 44\* | 89\* | 94 | 88 | 83 | 67\* | 44\* | - | 89\* | 94 | 0 | 3159 | 30 |
| — | Nemotron 3 Super | Unknown | Unknown | on | full | — | — | partial (8/17 suites complete) | 15\* | 35 | 25\* | 10 | - | 41 | 0 | 6\* | 37\* | 33 | 31 | 11 | 40\* | 0\* | - | 68\* | 22 | 0 | 2696 | 25 |
| — | Nemotron 3 Ultra | Unknown | Unknown | on | full | — | — | partial (8/17 suites complete) | 30\* | 35 | 50\* | 40 | - | 47 | 17 | 12\* | 42\* | 56 | 44 | 17 | 33\* | 12\* | - | 79\* | 56 | 0 | 1851 | 55 |
| — | Nemotron 3.5 Bolt | IQ2_XXS + NVFP4 + Q8_0 mixed (NVIDIA ModelOpt) | TensorFold (Zig) | on | full | — | — | partial (8/17 suites complete) | 10\* | 18 | 25\* | 0 | - | 41 | 0 | 0\* | 21\* | 0 | 31 | 17 | 13\* | 0\* | - | 58\* | 17 | 17 | 15222 | 1274 |
| — | Nemotron 3.5 Lightning | NVFP4 | Unknown | on | full | — | — | partial (8/17 suites complete) | 10\* | 29 | 12\* | 0 | - | 18 | 6 | 0\* | 21\* | 6 | 25 | 11 | 7\* | 0\* | - | 37\* | 17 | 0 | 6639 | 211 |
| — | Nemotron 3.5 Super VL | NVFP4 mixed precision (NVIDIA ModelOpt) | TensorFold (Zig) | on | full | — | — | partial (8/17 suites complete) | 20\* | 47 | 38\* | 30 | - | 65 | 6 | 12\* | 42\* | 50 | 38 | 22 | 47\* | 12\* | - | 63\* | 11 | 5 | 10631 | 923 |
| — | Ornith 1.5 122B | NVFP4 experts, FP8 attention (NVIDIA ModelOpt) | vLLM | on | full | — | — | partial (8/17 suites complete) | 15\* | 24 | 31\* | 15 | - | 24 | 6 | 0\* | 32\* | 39 | 12 | 22 | 27\* | 6\* | - | 47\* | 11 | 21 | 13356 | 1333 |
| — | Qwen3.6 35B-A3B | NVFP4 | vLLM | on | full | — | — | partial (8/17 suites complete) | 15\* | 35 | 25\* | 10 | - | 18 | 11 | 0\* | 32\* | 22 | 19 | 17 | 13\* | 6\* | - | 53\* | 22 | 2 | 6235 | 39 |
| — | Qwen3.8 27B | AWQ-INT4 | vLLM | low | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 20\* | 35 | 31\* | 20 | - | 24 | 0 | 0\* | 50\* | 28 | 12 | 17 | 33\* | 6\* | - | 53\* | 17 | 1 | 3378 | 23 |
| — | Qwen3.8 27B | AWQ-INT4 | vLLM | medium | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 10\* | 35 | 31\* | 15 | - | 26 | 0 | 9\* | 45\* | 22 | 28 | 19 | 27\* | 6\* | - | 47\* | 28 | 2 | 4738 | 34 |
| — | Qwen3.8 27B | AWQ-INT4 | vLLM | xhigh | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 5\* | 29 | 38\* | 20 | - | 24 | 0 | 0\* | 47\* | 6 | 12 | 33 | 13\* | 6\* | - | 53\* | 28 | 26 | 18736 | 149 |
| — | Qwen3.8 27B | MLX 4-bit | MTPLX | low | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 20\* | 29 | 38\* | 15 | - | 29 | 0 | 6\* | 53\* | 33 | 25 | 17 | 27\* | 12\* | - | 53\* | 33 | 0 | 3466 | 76 |
| — | Qwen3.8 27B | MLX 8-bit | MTPLX | low | full | — | — | partial (8/17 suites complete) | 35\* | 41 | 25\* | 30 | - | 24 | 0 | 6\* | 47\* | 22 | 25 | 22 | 40\* | 6\* | - | 53\* | 44 | 0 | 3121 | 86 |
| — | Qwen3.8 27B | Splash 4-bit | Splash | low | full | — | — | partial (8/17 suites complete) | 10\* | 41 | 31\* | 25 | - | 24 | 0 | 0\* | 37\* | 22 | 25 | 11 | 27\* | 6\* | - | 42\* | 22 | 0 | 3500 | 82 |
| — | Qwen3.8 Flash-Next | Unknown | Unknown | on | full | — | — | partial (8/17 suites complete) | 0\* | 24 | 38\* | 20 | - | 35 | 6 | 0\* | 37\* | 39 | 19 | 17 | 33\* | 12\* | - | 68\* | 44 | 35 | 20930 | 384 |
| — | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | full | — | — | partial (8/17 suites complete) | 10\* | 35 | 38\* | 25 | - | 41 | 6 | 6\* | 37\* | 39 | 25 | 22 | 27\* | 6\* | - | 63\* | 50 | 25 | 13771 | 639 |
| — | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | full | — | — | partial (8/17 suites complete) | 10\* | 53 | 31\* | 30 | - | 18 | 6 | 6\* | 42\* | 39 | 25 | 17 | 33\* | 12\* | - | 53\* | 39 | 27 | 13503 | 393 |
| — | Qwen3.8 Flash-Next | MLX 4-bit | TensorFold | medium | full | — | — | partial (8/17 suites complete) | 15\* | 35 | 38\* | 25 | - | 24 | 22 | 6\* | 47\* | 67 | 19 | 28 | 47\* | 6\* | - | 74\* | 39 | 15 | 11713 | 509 |
| — | Qwen3.8 Flash-Next | MLX 4-bit | MTPLX | medium | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 25\* | 41 | 38\* | 50 | - | 35 | 17 | 12\* | 39\* | 61 | 38 | 28 | 33\* | 6\* | - | 74\* | 50 | 12 | 9962 | 142 |
| — | Qwen3.8 Flash-Next | NVFP4 | vLLM | medium | full | — | — | partial (8/17 suites complete) | 50\* | 41 | 56\* | 40 | - | 35 | 6 | 12\* | 58\* | 67 | 31 | 17 | 33\* | 6\* | - | 74\* | 61 | 2 | 5160 | 145 |
| — | Qwen4 35B-A3B | FP8, MXFP4 experts | vLLM | high | full | — | — | partial (8/17 suites complete) | 15\* | 35 | 56\* | 25 | - | 35 | 17 | 19\* | 42\* | 33 | 31 | 17 | 20\* | 6\* | - | 47\* | 39 | 14 | 14843 | 77 |
| — | Claude Haiku 5.5 | Unknown | Unknown | max | lite | — | — | partial (2/17 suites complete) | 0\* | 0\* | 50 | 100\* | - | 67\* | 0\* | 0\* | 0\* | 0 | 0\* | 0\* | 67\* | 33\* | - | 100\* | 0\* | 64 | 27091 | 111 |
| — | Claude Sonnet 5.5 | Unknown | Unknown | low | lite | — | — | partial (2/17 suites complete) | 67\* | 100\* | 100 | 100\* | - | 100\* | 0\* | 100\* | 100\* | 100 | 67\* | 100\* | 67\* | 33\* | - | 50\* | 67\* | 0 | 1017 | 7 |
| — | Claude Sonnet 5.5 | Unknown | Unknown | max | lite | — | — | partial (2/17 suites complete) | 0\* | 100\* | 50 | 100\* | - | 100\* | 0\* | 0\* | 67\* | 25 | 33\* | 50\* | 67\* | 0\* | - | 100\* | 33\* | 51 | 22939 | 160 |
| — | Claude Sonnet 5.5 | Unknown | Unknown | medium | lite | — | — | partial (2/17 suites complete) | 67\* | 100\* | 100 | 100\* | - | 100\* | 0\* | 100\* | 100\* | 100 | 100\* | 100\* | 67\* | 0\* | - | 50\* | 67\* | 0 | 1078 | 8 |
| — | DeepSeek V4.1 Flash | EXL3 2.9bpw | vLLM + ExLlamaV3 | max | lite | — | — | partial (2/17 suites complete) | 33\* | 100\* | 75 | 100\* | - | 33\* | 0\* | 0\* | 100\* | 25 | 33\* | 0\* | 67\* | 33\* | - | 100\* | 67\* | 33 | 19665 | 1538 |
| — | DeepSeek V4.1 Flash | Native FP8, FP4 experts | SGLang | max | lite | — | — | partial (2/17 suites complete) | 67\* | 100\* | 25 | 100\* | - | 67\* | 0\* | 0\* | 100\* | 75 | 67\* | 0\* | 67\* | 33\* | - | 50\* | 67\* | 23 | 16594 | 686 |
| — | Gemma 4 26B-A4B | NVFP4 | vLLM | off | lite | — | — | partial (2/17 suites complete) | 100\* | 0\* | 25 | 0\* | - | 33\* | 0\* | 0\* | 33\* | 50 | 0\* | 0\* | 33\* | 0\* | - | 0\* | 0\* | 0 | 1050 | 8 |
| — | Gemma 4 31B | QAT W4A16 | vLLM | off | lite | — | — | partial (2/17 suites complete) | 100\* | 0\* | 50 | 0\* | - | 0\* | 0\* | 0\* | 67\* | 25 | 0\* | 0\* | 33\* | 0\* | - | 100\* | 0\* | 0 | 551 | 9 |
| — | GLM-5.3 | EXL3 2.75bpw experts, 4-bit dense | TensorFold | high | lite | — | — | partial (2/17 suites complete) | 100\* | 0\* | 50 | 50\* | - | 33\* | 0\* | 50\* | 67\* | 50 | 33\* | 50\* | 67\* | 0\* | - | 100\* | 33\* | 8 | 7326 | 282 |
| — | GLM-5.3 | EXL3 2.75bpw experts, 4-bit dense | TensorFold | low | lite | — | — | partial (2/17 suites complete) | 67\* | 0\* | 50 | 50\* | - | 33\* | 0\* | 0\* | 67\* | 25 | 0\* | 0\* | 67\* | 0\* | - | 50\* | 67\* | 0 | 1409 | 54 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | low | lite | — | — | partial (2/17 suites complete) | 67\* | 0\* | 25 | 50\* | - | 33\* | 0\* | 0\* | 0\* | 50 | 0\* | 0\* | 67\* | 0\* | - | 0\* | 33\* | 3 | 1561 | 50 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | max | lite | — | — | partial (2/17 suites complete) | 67\* | 0\* | 75 | 100\* | - | 33\* | 0\* | 0\* | 33\* | 25 | 33\* | 0\* | 0\* | 0\* | - | 50\* | 0\* | 31 | 16974 | 731 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | off | lite | — | — | partial (2/17 suites complete) | 67\* | 0\* | 75 | 0\* | - | 33\* | 0\* | 0\* | 33\* | 25 | 0\* | 0\* | 67\* | 0\* | - | 0\* | 0\* | 0 | 2928 | 126 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | low | lite | — | — | partial (2/17 suites complete) | 33\* | 0\* | 50 | 0\* | - | 33\* | 0\* | 0\* | 33\* | 25 | 0\* | 0\* | 67\* | 0\* | - | 100\* | 0\* | 0 | 675 | 39 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | max | lite | — | — | partial (2/17 suites complete) | 67\* | 0\* | 75 | 100\* | - | 33\* | 0\* | 0\* | 67\* | 50 | 33\* | 0\* | 0\* | 0\* | - | 50\* | 0\* | 28 | 16481 | 988 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | off | lite | — | — | partial (2/17 suites complete) | 67\* | 0\* | 50 | 50\* | - | 33\* | 0\* | 0\* | 67\* | 50 | 67\* | 0\* | 67\* | 0\* | - | 0\* | 33\* | 0 | 2200 | 122 |
| — | MiMo V2.6 Flash | FP8 + MXFP4 experts | SGLang | off | lite | — | — | partial (2/17 suites complete) | 67\* | 0\* | 50 | 50\* | - | 33\* | 0\* | 0\* | 33\* | 0 | 0\* | 0\* | 33\* | 0\* | - | 50\* | 0\* | 0 | 3418 | 332 |
| — | Mistral 5 Nano | MXFP4 experts, MXFP8 (as released) | vLLM (Mistral fork) | high | lite | — | — | partial (2/17 suites complete) | 100\* | 0\* | 50 | 50\* | - | 67\* | 0\* | 0\* | 100\* | 100 | 0\* | 0\* | 33\* | 0\* | - | 0\* | 67\* | 3 | 8429 | 516 |
| — | Qwen3.6 35B-A3B | NVFP4 | vLLM | off | lite | — | — | partial (2/17 suites complete) | 33\* | 0\* | 25 | 0\* | - | 0\* | 0\* | 0\* | 0\* | 0 | 0\* | 0\* | 67\* | 0\* | - | 0\* | 0\* | 0 | 1985 | 12 |

Suites: `apex` Apex (34), `api` Salesforce APIs (17), `ci` CI/CD (17), `cli` Salesforce CLI (20), `diagnose` Diagnosis (47), `docs` Salesforce docs (17), `fflib` fflib Enterprise Patterns (18), `flow` Flow (18), `limits` Governor limits & pushback (25), `lwc` Lightning Web Components (18), `npsp` Nonprofit Success Pack (16), `packaging` Packaging (18), `permissions` Permissions & access (17), `scratch-def` Scratch org definitions (18), `security` Security review (45), `soql` SOQL (25), `taf` Trigger Actions Framework (18)
