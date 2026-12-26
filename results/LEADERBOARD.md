# Forcebench v0.3.0 results

Generated 2026-12-26T14:24:03+00:00. Scores are pass@1 in percent. The overall score is the average over suites, with a 95% bootstrap confidence interval; complete entries are ranked by it (#), the full and the lite set separately. **Partial** entries have not finished every suite (a suite is finished when every task has a graded answer and no answer is pending): they have no overall score and no rank, and are listed after the complete entries, most suites complete first. Their suite scores are shown; scores of suites still in progress are marked \*. **Legacy** answers were generated with an older protocol (not streamed, with client retries, partly through a proxy); they are never merged with current answers and count as pending until they are regenerated. The **lite** set is a fixed 4-tasks-per-suite subset used for effort sweeps; compare lite rows only with lite rows. **No answer** is the share of answers where the model used its whole token budget before answering (or returned nothing); they count as failed. **c@2** is the overall score within two attempts, the second shown what the environment reported about the first (deploy and test errors), with the failed answers it fixed; — until the second attempts are done.

## Provisional ranking, full set: 8 of 17 suites (110 tasks)

Every entry scored on the same suites, the ones all of them have complete: Salesforce APIs, Salesforce CLI, Salesforce docs, fflib Enterprise Patterns, Lightning Web Components, Nonprofit Success Pack, Packaging, Trigger Actions Framework.

| # | model | quant | engine | effort | score (95% CI) |
|---|---|---|---|---|---|
| 1 | Claude Fable 5.2 | Unknown | Unknown | high | 99 (97 to 100) |
| 2 | Claude Opus 5.6 | Unknown | Unknown | medium | 96 (92 to 99) |
| 3 | Claude Sonnet 5.6 | Unknown | Unknown | medium | 95 (92 to 99) |
| 4 | Claude Fable 5.2 | Unknown | Unknown | low | 92 (87 to 97) |
| 4 | Claude Opus 5.5 | Unknown | Unknown | medium | 92 (87 to 97) |
| 6 | Gemini 4 Argon | Unknown | Unknown | medium | 92 (87 to 97) |
| 7 | Gemini 4 Neon | Unknown | Unknown | medium | 92 (87 to 97) |
| 8 | Gemini 4 Carbon | Unknown | Unknown | medium | 91 (86 to 96) |
| 9 | Claude Opus 5.5 | Unknown | Unknown | low | 91 (86 to 96) |
| 10 | Gemini Helium | Unknown | Unknown | medium | 91 (85 to 96) |
| 11 | Claude Opus 5.5 | Unknown | Unknown | high | 90 (84 to 95) |
| 12 | Gemini 4 Hydrogen | Unknown | Unknown | medium | 89 (82 to 94) |
| 13 | Claude Sonnet 5.5 | Unknown | Unknown | high | 89 (82 to 94) |
| 14 | Gemini 4 Argon | Unknown | Unknown | low | 87 (80 to 92) |
| 15 | Gemini 4 Argon | Unknown | Unknown | high | 86 (80 to 92) |
| 16 | GPT-6.2 Sol | Unknown | Unknown | medium | 85 (78 to 91) |
| 17 | Muse Wonder | Unknown | Unknown | medium | 85 (78 to 91) |
| 18 | Grok 4.6 | Unknown | Unknown | high | 83 (77 to 90) |
| 19 | GPT-6.3 Astra | Unknown | Unknown | medium | 82 (76 to 87) |
| 20 | Claude Sonnet 5.5 | Unknown | Unknown | medium | 82 (75 to 88) |
| 21 | Kimi K3.1 Pro | MXFP4 | Unknown | max | 81 (74 to 88) |
| 22 | Claude Sonnet 5.5 | Unknown | Unknown | low | 81 (74 to 87) |
| 23 | GPT-6 Astra | Unknown | Unknown | medium | 80 (73 to 86) |
| 24 | Grok 4.7 | Unknown | Unknown | high | 79 (72 to 85) |
| 25 | GPT-6 Astra | Unknown | Unknown | high | 78 (71 to 84) |
| 26 | Claude Fable 5.1 | Unknown | Unknown | high | 76 (68 to 83) |
| 27 | Muse Wonder | Unknown | Unknown | max | 76 (68 to 83) |
| 28 | GPT-5.6 Sol | Unknown | Unknown | medium | 76 (68 to 83) |
| 29 | Claude Opus 4.8 | Unknown | Unknown | medium | 75 (68 to 82) |
| 30 | Gemini 3.8 Flash | Unknown | Unknown | medium | 75 (67 to 82) |
| 31 | Claude Opus 4.8 | Unknown | Unknown | high | 74 (66 to 80) |
| 32 | GPT-6.1 Sol | Unknown | Unknown | high | 73 (66 to 80) |
| 33 | GPT-6.1 Terra | Unknown | Unknown | medium | 71 (63 to 78) |
| 34 | Muse Wonder | Unknown | Unknown | low | 70 (62 to 78) |
| 35 | Claude Opus 4.8 | Unknown | Unknown | low | 70 (62 to 77) |
| 36 | Muse Wonder | Unknown | Unknown | high | 69 (60 to 77) |
| 37 | Amazon Ergo | EXL3 2.5bpw | vLLM + ExLlamaV3 | on | 68 (60 to 76) |
| 38 | Claude Opus 4.8 | Unknown | Unknown | off | 66 (58 to 73) |
| 39 | DeepSeek V4.1 Flash | FP8 | Unknown | high | 65 (56 to 73) |
| 40 | GPT-6 Luna | Unknown | Unknown | medium | 63 (55 to 71) |
| 41 | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | high | 62 (53 to 70) |
| 42 | Claude Sonnet 5 | Unknown | Unknown | high | 61 (53 to 69) |
| 43 | DeepSeek V4.1 Flash | Native FP8, FP4 experts | SGLang | high | 60 (52 to 68) |
| 44 | Mistral 5 Flash | MXFP4 experts, BF16 (as released) | vLLM (Mistral fork) | high | 59 (52 to 66) |
| 45 | Claude Haiku 5.5 | Unknown | Unknown | high | 58 (50 to 67) |
| 46 | Claude Haiku 5.5 | Unknown | Unknown | medium | 58 (49 to 66) |
| 47 | DeepSeek V4.1 Flash | EXL3 2.9bpw | vLLM + ExLlamaV3 | high | 58 (49 to 67) |
| 48 | DeepSeek V4.1 Flash 1017 | Native FP8, FP4 experts | SGLang | high | 57 (48 to 65) |
| 49 | Mistral 5 Flash | Unknown | Unknown | high | 56 (48 to 65) |
| 50 | Claude Sonnet 5 | Unknown | Unknown | medium | 56 (48 to 65) |
| 51 | DeepSeek V4.1 Flash 1214 | Native FP8, FP4 experts | vLLM (spark-ds41f) | high | 55 (46 to 64) |
| 52 | DeepSeek V4.1 Flash 1017 | FP8 | Unknown | high | 55 (46 to 63) |
| 53 | Claude Haiku 5.5 | Unknown | Unknown | low | 55 (46 to 63) |
| 54 | Claude Sonnet 5 | Unknown | Unknown | off | 54 (45 to 62) |
| 55 | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | low | 52 (44 to 61) |
| 56 | Claude Sonnet 5 | Unknown | Unknown | low | 51 (42 to 59) |
| 57 | MiMo V2.6 Pro | FP8 | Unknown | on | 50 (41 to 58) |
| 58 | DeepSeek V4 Pro | FP8 | Unknown | high | 48 (40 to 57) |
| 59 | GLM-5.4 | FP8 | Unknown | max | 42 (34 to 50) |
| 60 | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | off | 40 (31 to 48) |
| 61 | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | high | 37 (28 to 46) |
| 62 | GLM-5.3 Flash | NVFP4 experts, MXFP8 attention (NVIDIA ModelOpt) | vLLM (b12x build) | high | 36 (28 to 45) |
| 63 | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | high | 35 (27 to 43) |
| 64 | Inkling Small | FP8 | Unknown | high | 35 (27 to 43) |
| 65 | GLM-5.3 Flash | FP8 | Unknown | high | 34 (26 to 43) |
| 66 | GLM-5.3 | FP8 | Unknown | low | 33 (25 to 42) |
| 67 | Mistral 5 Nano | MXFP4 experts, MXFP8 (as released) | vLLM (Mistral fork) | high | 31 (24 to 39) |
| 68 | Mistral 5 Nano | Unknown | Unknown | high | 30 (23 to 38) |
| 69 | Mistral 5 Nano | GGUF MXFP4 experts, BF16 | llama.cpp | high | 29 (22 to 37) |
| 70 | Mistral Large 4 | Unknown | Unknown | high | 29 (21 to 37) |
| 71 | Claude Haiku 4.5 | Unknown | Unknown | on | 26 (19 to 34) |
| 72 | Nemotron 3 Ultra | Unknown | Unknown | on | 26 (18 to 34) |
| 73 | Qwen3.8 Flash-Next | MLX 4-bit | MTPLX | medium | 26 (18 to 34) |
| 74 | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | off | 24 (16 to 32) |
| 75 | MiMo V2.6 Flash | FP8 + MXFP4 experts | SGLang | on | 24 (17 to 32) |
| 76 | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | low | 22 (15 to 30) |
| 77 | Qwen3.8 Flash-Next | NVFP4 | vLLM | medium | 22 (16 to 30) |
| 78 | Gemma 4 31B | QAT W4A16 | vLLM | on | 22 (14 to 29) |
| 79 | Qwen3.8 Flash-Next | MLX 4-bit | TensorFold | medium | 20 (13 to 27) |
| 80 | DeepSeek V4 Flash Vision (exp) | FP8 + FP4 experts | vLLM | high | 19 (13 to 27) |
| 81 | Nemotron 3.5 Super VL | NVFP4 mixed precision (NVIDIA ModelOpt) | TensorFold (Zig) | on | 19 (12 to 26) |
| 82 | Claude Haiku 4.5 | Unknown | Unknown | off | 19 (12 to 26) |
| 83 | Gemma 4 26B-A4B | NVFP4 | vLLM | on | 18 (12 to 25) |
| 84 | MiMo V2.6 Flash | FP8 | Unknown | on | 18 (11 to 25) |
| 85 | Muse Glimmer 1.5 30B | NVFP4 (as released) | vLLM | xhigh | 18 (11 to 25) |
| 86 | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | 17 (10 to 24) |
| 87 | Qwen4 35B-A3B | FP8, MXFP4 experts | vLLM | high | 16 (9 to 23) |
| 88 | Inkling 2 Mini | NVFP4 + MXFP8 experts (as released) | vLLM | high | 15 (9 to 22) |
| 89 | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | 13 (8 to 20) |
| 90 | MiniMax M3.1 Flash | NVFP4 experts, MXFP8 (QAT) | vLLM | high | 12 (7 to 19) |
| 91 | Laguna S 2.1 | FP4 | Unknown | on | 12 (6 to 18) |
| 92 | Muse Glimmer 30B | NVFP4 + FP8 mixed (NVIDIA ModelOpt) | vLLM | high | 12 (6 to 18) |
| 93 | Qwen3.8 27B | MLX 8-bit | MTPLX | low | 11 (6 to 16) |
| 94 | Qwen3.8 Flash-Next | Unknown | Unknown | on | 10 (5 to 16) |
| 95 | Qwen3.8 27B | MLX 4-bit | MTPLX | low | 10 (5 to 16) |
| 96 | Nemotron 3 Super | Unknown | Unknown | on | 10 (5 to 16) |
| 97 | Ling 3.0 Flash | BF16 | Unknown | on | 8 (3 to 13) |
| 98 | Qwen3.8 27B | Splash 4-bit | Splash | low | 8 (3 to 13) |
| 99 | Qwen3.8 27B | AWQ-INT4 | vLLM | medium | 8 (4 to 12) |
| 100 | Qwen3.8 27B | AWQ-INT4 | vLLM | xhigh | 6 (2 to 11) |
| 101 | Qwen3.8 27B | AWQ-INT4 | vLLM | low | 6 (2 to 11) |
| 102 | Nemotron 3.5 Bolt | IQ2_XXS + NVFP4 + Q8_0 mixed (NVIDIA ModelOpt) | TensorFold (Zig) | on | 6 (2 to 11) |
| 103 | Ornith 1.5 122B | NVFP4 experts, FP8 attention (NVIDIA ModelOpt) | vLLM | on | 5 (1 to 9) |
| 104 | Qwen3.8 27B | NVFP4 mixed precision (NVIDIA ModelOpt) | vLLM | medium | 5 (1 to 8) |
| 105 | Nemotron 3.5 Lightning | NVFP4 | Unknown | on | 4 (1 to 9) |
| 106 | MiniCPM-V 4.7 35B-A3B | BF16 | vLLM | on | 4 (1 to 8) |
| 107 | Nemotron-Labs Cascade-3 30B-A3B | NVFP4 post-training quant (NVIDIA ModelOpt) | vLLM | on | 4 (1 to 8) |
| 108 | MiniCPM-V 4.7 35B-A3B | INT4 W4A16 experts, BF16 dense | vLLM | on | 4 (1 to 8) |
| 109 | Qwen3.6 35B-A3B | NVFP4 | vLLM | on | 3 (0 to 6) |

## All entries

| # | model | quant | engine | effort | set | overall (95% CI) | c@2 | status | apex | api | ci | cli | diagnose | docs | fflib | flow | limits | lwc | npsp | packaging | permissions | scratch-def | security | soql | taf | no answer | out tok | s/task |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Claude Fable 5.2 | Unknown | Unknown | high | full | 94 (91 to 96) | 95 (9/25 fixed) | complete | 94 | 92 | 75 | 100 | 94 | 100 | 100 | 88 | 89 | 100 | 100 | 100 | 93 | 83 | 82 | 100 | 100 | 0 | 6293 | 60 |
| 2 | Claude Opus 5.6 | Unknown | Unknown | medium | full | 93 (91 to 96) | 96 (11/21 fixed) | complete | 91 | 100 | 83 | 100 | 96 | 100 | 82 | 88 | 100 | 100 | 83 | 100 | 93 | 83 | 96 | 94 | 100 | 0 | 2613 | 21 |
| 3 | Claude Sonnet 5.6 | Unknown | Unknown | medium | full | 92 (90 to 95) | 95 (13/31 fixed) | complete | 88 | 100 | 83 | 100 | 85 | 100 | 71 | 88 | 94 | 100 | 100 | 93 | 93 | 89 | 87 | 100 | 100 | 0 | 2988 | 19 |
| 4 | Claude Fable 5.2 | Unknown | Unknown | low | full | 92 (89 to 95) | 95 (11/28 fixed) | complete | 91 | 83 | 100 | 100 | 98 | 83 | 94 | 82 | 89 | 100 | 92 | 93 | 93 | 83 | 84 | 100 | 93 | 0 | 2379 | 22 |
| 5 | Claude Opus 5.5 | Unknown | Unknown | low | full | 91 (87 to 94) | 94 (10/30 fixed) | complete | 91 | 75 | 92 | 100 | 98 | 100 | 94 | 88 | 100 | 100 | 75 | 93 | 86 | 72 | 84 | 100 | 93 | 0 | 1716 | 16 |
| 6 | Claude Opus 5.5 | Unknown | Unknown | high | full | 90 (86 to 93) | 93 (11/32 fixed) | complete | 94 | 75 | 75 | 100 | 94 | 100 | 88 | 82 | 100 | 100 | 75 | 93 | 93 | 89 | 84 | 100 | 87 | 0 | 3648 | 33 |
| 7 | Claude Opus 5.5 | Unknown | Unknown | medium | full | 90 (86 to 93) | 93 (12/37 fixed) | complete | 91 | 92 | 83 | 100 | 94 | 92 | 94 | 88 | 100 | 100 | 75 | 93 | 86 | 72 | 73 | 100 | 93 | 0 | 2675 | 24 |
| 8 | Gemini 4 Neon | Unknown | Unknown | medium | full | 90 (86 to 93) | 92 (9/36 fixed) | complete | 91 | 92 | 92 | 94 | 96 | 83 | 88 | 88 | 100 | 100 | 92 | 87 | 86 | 67 | 78 | 94 | 100 | 0 | 7128 | 47 |
| 9 | Gemini Helium | Unknown | Unknown | medium | full | 89 (85 to 92) | 92 (10/39 fixed) | complete | 84 | 83 | 92 | 100 | 100 | 75 | 82 | 88 | 94 | 100 | 92 | 93 | 86 | 78 | 71 | 94 | 100 | 0 | 3541 | 13 |
| 10 | Gemini 4 Carbon | Unknown | Unknown | medium | full | 85 (82 to 89) | — | complete | 88 | 92 | 92 | 94 | 70 | 92 | 76 | 82 | 89 | 100 | 92 | 87 | 93 | 67 | 44 | 94 | 100 | 9 | 12102 | 105 |
| 11 | Gemini 4 Hydrogen | Unknown | Unknown | medium | full | 85 (80 to 89) | 89 (14/50 fixed) | complete | 75 | 83 | 75 | 94 | 100 | 83 | 76 | 88 | 94 | 100 | 92 | 87 | 79 | 56 | 78 | 88 | 93 | 0 | 4876 | 18 |
| 12 | Claude Sonnet 5.5 | Unknown | Unknown | high | full | 81 (76 to 85) | 88 (25/68 fixed) | complete | 72 | 83 | 100 | 100 | 94 | 92 | 76 | 65 | 61 | 100 | 83 | 80 | 71 | 44 | 69 | 88 | 93 | 0 | 2913 | 21 |
| 13 | GPT-6.3 Astra | Unknown | Unknown | medium | full | 80 (76 to 84) | 89 (35/81 fixed) | complete | 81 | 83 | 100 | 100 | 77 | 92 | 82 | 88 | 94 | 100 | 92 | 87 | 86 | 50 | 40 | 88 | 20 | 0 | 1137 | 16 |
| 14 | GPT-6.2 Sol | Unknown | Unknown | medium | full | 77 (73 to 82) | 84 (26/92 fixed) | complete | 75 | 92 | 75 | 94 | 60 | 83 | 65 | 76 | 89 | 91 | 83 | 93 | 86 | 50 | 44 | 81 | 80 | 0 | 1612 | 22 |
| 15 | Claude Fable 5.1 | Unknown | Unknown | high | full | 77 (72 to 82) | 86 (30/72 fixed) | complete | 81 | 50 | 75 | 62 | 89 | 92 | 76 | 82 | 89 | 100 | 67 | 73 | 79 | 44 | 76 | 88 | 87 | 0 | 3517 | 41 |
| 16 | Claude Sonnet 5.5 | Unknown | Unknown | low | full | 77 (72 to 81) | 87 (31/74 fixed) | complete | 66 | 83 | 83 | 100 | 94 | 83 | 59 | 47 | 83 | 100 | 67 | 60 | 79 | 33 | 84 | 88 | 93 | 0 | 1415 | 10 |
| 17 | Claude Sonnet 5.5 | Unknown | Unknown | medium | full | 75 (70 to 79) | 85 (33/82 fixed) | complete | 66 | 83 | 83 | 94 | 91 | 83 | 53 | 41 | 72 | 100 | 75 | 73 | 79 | 22 | 78 | 88 | 93 | 0 | 1696 | 12 |
| 18 | Kimi K3.1 Pro | MXFP4 | Unknown | max | full | 74 (69 to 78) | 82 (29/87 fixed) | complete | 78 | 92 | 83 | 100 | 87 | 75 | 53 | 76 | 61 | 91 | 67 | 80 | 64 | 22 | 64 | 69 | 93 | 1 | 8722 | 341 |
| 19 | Claude Opus 4.8 | Unknown | Unknown | high | full | 72 (67 to 76) | 79 (24/94 fixed) | complete | 53 | 75 | 83 | 100 | 96 | 75 | 71 | 88 | 61 | 100 | 75 | 73 | 71 | 28 | 60 | 94 | 20 | 1 | 4462 | 54 |
| 20 | GPT-6.1 Terra | Unknown | Unknown | medium | full | 70 (66 to 75) | 81 (41/111 fixed) | complete | 56 | 83 | 75 | 94 | 64 | 83 | 35 | 94 | 78 | 100 | 58 | 73 | 86 | 33 | 49 | 94 | 40 | 0 | 1889 | 14 |
| 21 | Claude Opus 4.8 | Unknown | Unknown | medium | full | 70 (65 to 75) | 81 (36/100 fixed) | complete | 66 | 92 | 92 | 100 | 89 | 83 | 71 | 65 | 50 | 82 | 75 | 73 | 64 | 22 | 58 | 88 | 27 | 0 | 3366 | 41 |
| 22 | Claude Opus 4.8 | Unknown | Unknown | low | full | 66 (61 to 70) | 79 (42/112 fixed) | complete | 59 | 92 | 100 | 100 | 94 | 83 | 59 | 47 | 56 | 91 | 67 | 47 | 50 | 22 | 58 | 75 | 20 | 0 | 2061 | 25 |
| 23 | Claude Opus 4.8 | Unknown | Unknown | off | full | 63 (59 to 68) | 74 (34/120 fixed) | complete | 56 | 83 | 100 | 94 | 89 | 83 | 59 | 35 | 56 | 91 | 42 | 53 | 50 | 28 | 56 | 81 | 20 | 0 | 1843 | 22 |
| 24 | Amazon Ergo | EXL3 2.5bpw | vLLM + ExLlamaV3 | on | full | 62 (57 to 67) | 70 (35/142 fixed) | complete | 47 | 83 | 75 | 94 | 53 | 67 | 29 | 76 | 56 | 64 | 67 | 53 | 71 | 28 | 33 | 69 | 87 | 18 | 15208 | 1392 |
| 25 | Claude Sonnet 5 | Unknown | Unknown | high | full | 60 (55 to 65) | 70 (30/126 fixed) | complete | 50 | 83 | 42 | 69 | 89 | 50 | 47 | 76 | 61 | 100 | 50 | 60 | 50 | 22 | 60 | 81 | 27 | 1 | 6271 | 64 |
| 26 | Claude Haiku 5.5 | Unknown | Unknown | medium | full | 59 (53 to 64) | 69 (33/129 fixed) | complete | 53 | 83 | 92 | 69 | 89 | 58 | 47 | 35 | 72 | 82 | 58 | 40 | 57 | 17 | 64 | 56 | 27 | 1 | 4984 | 21 |
| 27 | Claude Haiku 5.5 | Unknown | Unknown | high | full | 56 (51 to 62) | 69 (44/146 fixed) | complete | 56 | 83 | 83 | 69 | 77 | 67 | 41 | 47 | 61 | 91 | 50 | 40 | 50 | 22 | 40 | 56 | 27 | 4 | 8816 | 37 |
| 28 | Mistral 5 Flash | MXFP4 experts, BF16 (as released) | vLLM (Mistral fork) | high | full | 55 (51 to 60) | 71 (98/278 fixed) | complete | 72 | 62 | 50 | 59 | 86 | 62 | 35 | 15 | 56 | 95 | 50 | 27 | 50 | 22 | 52 | 66 | 80 | 1 | 9320 | 600 |
| 29 | Claude Sonnet 5 | Unknown | Unknown | medium | full | 55 (50 to 60) | 68 (40/141 fixed) | complete | 47 | 75 | 33 | 69 | 87 | 67 | 47 | 59 | 56 | 91 | 42 | 40 | 64 | 28 | 56 | 56 | 20 | 1 | 3253 | 33 |
| 30 | Claude Haiku 5.5 | Unknown | Unknown | low | full | 55 (49 to 60) | 66 (36/140 fixed) | complete | 53 | 67 | 67 | 75 | 89 | 67 | 35 | 29 | 61 | 91 | 42 | 40 | 50 | 11 | 62 | 69 | 20 | 0 | 3521 | 15 |
| 31 | Mistral 5 Flash | Unknown | Unknown | high | full | 54 (49 to 60) | 71 (49/142 fixed) | complete | 62 | 67 | 50 | 56 | 87 | 58 | 47 | 24 | 67 | 73 | 50 | 27 | 50 | 17 | 49 | 69 | 73 | 1 | 9306 | 56 |
| 32 | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | high | full | 54 (49 to 59) | 66 (47/154 fixed) | complete | 50 | 92 | 75 | 81 | 77 | 58 | 18 | 29 | 39 | 82 | 42 | 47 | 43 | 11 | 40 | 62 | 73 | 8 | 13048 | 126 |
| 33 | DeepSeek V4.1 Flash 1214 | Native FP8, FP4 experts | vLLM (spark-ds41f) | high | full | 54 (48 to 59) | 65 (40/150 fixed) | complete | 56 | 75 | 75 | 56 | 83 | 58 | 24 | 12 | 61 | 73 | 33 | 60 | 64 | 22 | 40 | 62 | 60 | 7 | 12804 | 688 |
| 34 | DeepSeek V4.1 Flash | FP8 | Unknown | high | full | 54 (48 to 59) | 68 (53/162 fixed) | complete | 47 | 75 | 83 | 81 | 64 | 58 | 29 | 12 | 50 | 91 | 42 | 60 | 43 | 6 | 33 | 56 | 80 | 11 | 14931 | 169 |
| 35 | Claude Sonnet 5 | Unknown | Unknown | off | full | 50 (45 to 56) | 64 (44/158 fixed) | complete | 56 | 67 | 25 | 62 | 72 | 67 | 47 | 41 | 44 | 91 | 50 | 33 | 57 | 17 | 51 | 62 | 13 | 0 | 1883 | 18 |
| 36 | DeepSeek V4.1 Flash 1017 | FP8 | Unknown | high | full | 50 (44 to 55) | — | complete | 53 | 58 | 67 | 75 | 79 | 50 | 29 | 24 | 39 | 82 | 17 | 53 | 50 | 17 | 31 | 50 | 73 | 11 | 14751 | 146 |
| 37 | Claude Sonnet 5 | Unknown | Unknown | low | full | 50 (44 to 55) | 62 (38/157 fixed) | complete | 47 | 67 | 42 | 56 | 85 | 50 | 47 | 29 | 50 | 82 | 50 | 40 | 64 | 11 | 53 | 56 | 13 | 0 | 1737 | 17 |
| 38 | GLM-5.4 | FP8 | Unknown | max | full | 42 (37 to 47) | — | complete | 53 | 33 | 42 | 25 | 79 | 58 | 12 | 6 | 56 | 91 | 33 | 20 | 29 | 11 | 38 | 62 | 67 | 13 | 16465 | 140 |
| 39 | GLM-5.3 Flash | NVFP4 experts, MXFP8 attention (NVIDIA ModelOpt) | vLLM (b12x build) | high | full | 38 (33 to 43) | 51 (44/190 fixed) | complete | 34 | 25 | 50 | 38 | 81 | 50 | 12 | 6 | 44 | 82 | 25 | 40 | 29 | 6 | 51 | 56 | 20 | 4 | 6704 | 419 |
| 40 | Mistral 5 Nano | Unknown | Unknown | high | full | 33 (28 to 38) | 47 (45/206 fixed) | complete | 47 | 42 | 8 | 12 | 77 | 17 | 6 | 0 | 50 | 82 | 25 | 13 | 43 | 11 | 33 | 50 | 47 | 9 | 12031 | 39 |
| 41 | Mistral 5 Nano | MXFP4 experts, MXFP8 (as released) | vLLM (Mistral fork) | high | full | 32 (28 to 37) | 44 (42/210 fixed) | complete | 38 | 33 | 8 | 25 | 68 | 8 | 12 | 6 | 50 | 73 | 25 | 7 | 50 | 0 | 38 | 44 | 67 | 9 | 12258 | 1012 |
| 42 | Mistral 5 Nano | GGUF MXFP4 experts, BF16 | llama.cpp | high | full | 31 (27 to 36) | 43 (42/211 fixed) | complete | 56 | 17 | 8 | 25 | 68 | 25 | 6 | 0 | 50 | 73 | 17 | 13 | 36 | 6 | 31 | 44 | 60 | 10 | 11931 | 326 |
| 43 | Muse Glimmer 1.5 30B | NVFP4 (as released) | vLLM | xhigh | full | 28 (24 to 32) | 41 (43/208 fixed) | complete | 28 | 17 | 8 | 12 | 91 | 8 | 0 | 0 | 61 | 55 | 25 | 13 | 29 | 11 | 58 | 44 | 13 | 2 | 11186 | 99 |
| 44 | Claude Haiku 4.5 | Unknown | Unknown | on | full | 26 (22 to 31) | 37 (40/231 fixed) | complete | 34 | 17 | 17 | 25 | 60 | 17 | 35 | 0 | 28 | 73 | 25 | 7 | 36 | 6 | 33 | 19 | 13 | 0 | 7223 | 58 |
| 45 | Qwen4 35B-A3B | FP8, MXFP4 experts | vLLM | high | full | 20 (16 to 24) | 34 (49/250 fixed) | complete | 16 | 8 | 33 | 6 | 49 | 8 | 12 | 12 | 28 | 27 | 25 | 7 | 14 | 6 | 38 | 19 | 33 | 18 | 19009 | 98 |
| 46 | Claude Haiku 4.5 | Unknown | Unknown | off | full | 18 (14 to 22) | 29 (39/267 fixed) | complete | 22 | 17 | 33 | 19 | 38 | 17 | 24 | 0 | 6 | 55 | 8 | 7 | 14 | 6 | 11 | 25 | 7 | 0 | 1491 | 12 |
| 47 | Inkling 2 Mini | NVFP4 + MXFP8 experts (as released) | vLLM | high | full | 17 (13 to 22) | 24 (33/263 fixed) | complete | 28 | 8 | 17 | 12 | 34 | 25 | 0 | 0 | 39 | 36 | 33 | 0 | 14 | 0 | 29 | 12 | 7 | 23 | 20125 | 112 |
| 48 | Qwen3.8 27B | NVFP4 mixed precision (NVIDIA ModelOpt) | vLLM | medium | full | 14 (11 to 17) | 22 (32/254 fixed) | complete | 22 | 0 | 0 | 6 | 77 | 0 | 0 | 6 | 28 | 0 | 17 | 7 | 14 | 6 | 36 | 12 | 7 | 2 | 6142 | 43 |
| 49 | Nemotron-Labs Cascade-3 30B-A3B | NVFP4 post-training quant (NVIDIA ModelOpt) | vLLM | on | full | 6 (3 to 8) | 8 (14/307 fixed) | complete | 3 | 8 | 0 | 0 | 13 | 8 | 0 | 0 | 0 | 0 | 8 | 7 | 14 | 0 | 11 | 25 | 0 | 30 | 21481 | 153 |
| — | DeepSeek V4 Flash Vision (exp) | FP8 + FP4 experts | vLLM | high | full | — | — | partial (8/17 suites complete) | 17\* | 25 | 27\* | 38 | - | 8 | 6 | 0\* | 58\* | 45 | 0 | 20 | 25\* | 19\* | - | 50\* | 13 | 22 | 18183 | 1057 |
| — | DeepSeek V4 Pro | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 39\* | 50 | 45\* | 81 | - | 33 | 35 | 0\* | 58\* | 73 | 42 | 13 | 58\* | 25\* | - | 80\* | 60 | 8 | 13290 | 189 |
| — | DeepSeek V4.1 Flash 1017 | Native FP8, FP4 experts | SGLang | high | full | — | — | partial (8/17 suites complete) | 56\* | 67 | 73\* | 81 | - | 42 | 35 | 20\* | 50\* | 91 | 33 | 33 | 50\* | 19\* | - | 70\* | 73 | 4 | 10691 | 735 |
| — | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | low | full | — | — | partial (8/17 suites complete) | 56\* | 75 | 45\* | 69 | - | 42 | 24 | 20\* | 50\* | 73 | 58 | 27 | 33\* | 12\* | - | 90\* | 53 | 2 | 6382 | 123 |
| — | DeepSeek V4.1 Flash 1214 | FP8 | Unknown | off | full | — | — | partial (8/17 suites complete) | 50\* | 50 | 36\* | 38 | - | 67 | 29 | 7\* | 33\* | 73 | 17 | 20 | 33\* | 19\* | - | 60\* | 27 | 0 | 857 | 13 |
| — | DeepSeek V4.1 Flash | EXL3 2.9bpw | vLLM + ExLlamaV3 | high | full | — | — | partial (8/17 suites complete) | 56\* | 67 | 64\* | 81 | - | 50 | 41 | 13\* | 58\* | 73 | 58 | 20 | 58\* | 19\* | - | 70\* | 73 | 7 | 9096 | 390 |
| — | DeepSeek V4.1 Flash | Native FP8, FP4 experts | SGLang | high | full | — | — | partial (8/17 suites complete) | 50\* | 83 | 73\* | 75 | - | 58 | 29 | 0\* | 50\* | 91 | 50 | 33 | 42\* | 19\* | - | 70\* | 60 | 9 | 11480 | 463 |
| — | Gemini 3.8 Flash | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 83\* | 83 | 82\* | 81 | - | 75 | 53 | 80\* | 92\* | 100 | 67 | 60 | 67\* | 19\* | - | 90\* | 80 | 0 | 8757 | 76 |
| — | Gemini 4 Argon | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 94\* | 92 | 82\* | 94 | - | 83 | 76 | 93\* | 100\* | 100 | 67 | 87 | 83\* | 75\* | - | 100\* | 93 | 2 | 6326 | 73 |
| — | Gemini 4 Argon | Unknown | Unknown | low | full | — | — | partial (8/17 suites complete) | 94\* | 83 | 100\* | 94 | - | 83 | 76 | 100\* | 100\* | 100 | 83 | 73 | 83\* | 62\* | - | 100\* | 100 | 0 | 685 | 13 |
| — | Gemini 4 Argon | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 83\* | 92 | 91\* | 94 | - | 83 | 82 | 93\* | 100\* | 91 | 100 | 93 | 83\* | 56\* | - | 90\* | 100 | 0 | 806 | 13 |
| — | Gemma 4 26B-A4B | NVFP4 | vLLM | on | full | — | — | partial (8/17 suites complete) | 44\* | 8 | 0\* | 12 | - | 33 | 0 | 0\* | 50\* | 64 | 17 | 0 | 17\* | 12\* | - | 40\* | 13 | 0 | 6606 | 52 |
| — | Gemma 4 31B | QAT W4A16 | vLLM | on | full | — | — | partial (8/17 suites complete) | 28\* | 25 | 36\* | 6 | - | 33 | 0 | 0\* | 67\* | 64 | 25 | 7 | 8\* | 6\* | - | 30\* | 13 | 0 | 3162 | 48 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | high | full | — | — | partial (8/17 suites complete) | 39\* | 25 | 36\* | 44 | - | 58 | 0 | 0\* | 42\* | 73 | 42 | 27 | 17\* | 6\* | - | 60\* | 13 | 3 | 5063 | 221 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | high | full | — | — | partial (8/17 suites complete) | 39\* | 42 | 36\* | 38 | - | 50 | 18 | 7\* | 33\* | 55 | 50 | 27 | 25\* | 25\* | - | 80\* | 20 | 2 | 4295 | 267 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | low | full | — | — | partial (8/17 suites complete) | 17\* | 17 | 27\* | 19 | - | 50 | 0 | 13\* | 42\* | 45 | 8 | 33 | 25\* | 6\* | - | 50\* | 7 | 0 | 873 | 51 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | off | full | — | — | partial (8/17 suites complete) | 28\* | 33 | 36\* | 31 | - | 42 | 6 | 7\* | 25\* | 45 | 8 | 20 | 8\* | 0\* | - | 60\* | 7 | 0 | 2917 | 178 |
| — | GLM-5.3 Flash | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 61\* | 58 | 45\* | 44 | - | 42 | 12 | 0\* | 33\* | 64 | 17 | 20 | 33\* | 19\* | - | 70\* | 20 | 2 | 4327 | 89 |
| — | GLM-5.3 | FP8 | Unknown | low | full | — | — | partial (8/17 suites complete) | 50\* | 33 | 55\* | 25 | - | 50 | 12 | 0\* | 8\* | 55 | 17 | 27 | 50\* | 6\* | - | 60\* | 47 | 0 | 901 | 19 |
| — | GPT-5.6 Sol | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 61\* | 67 | 82\* | 94 | - | 83 | 35 | 87\* | 83\* | 91 | 75 | 87 | 75\* | 50\* | - | 100\* | 73 | 0 | 1710 | 18 |
| — | GPT-6 Astra | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 83\* | 100 | 91\* | 100 | - | 83 | 53 | 87\* | 100\* | 91 | 75 | 93 | 92\* | 25\* | - | 100\* | 27 | 0 | 2173 | 28 |
| — | GPT-6 Astra | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 89\* | 83 | 100\* | 100 | - | 92 | 59 | 87\* | 100\* | 91 | 75 | 100 | 100\* | 31\* | - | 100\* | 40 | 0 | 1012 | 13 |
| — | GPT-6 Luna | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 61\* | 58 | 64\* | 88 | - | 83 | 41 | 33\* | 75\* | 82 | 67 | 53 | 58\* | 25\* | - | 80\* | 33 | 0 | 1817 | 23 |
| — | GPT-6.1 Sol | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 83\* | 83 | 91\* | 100 | - | 83 | 47 | 80\* | 100\* | 91 | 58 | 93 | 100\* | 38\* | - | 100\* | 27 | 0 | 1743 | 34 |
| — | Grok 4.6 | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 78\* | 67 | 91\* | 100 | - | 67 | 82 | 100\* | 83\* | 100 | 92 | 73 | 83\* | 50\* | - | 90\* | 87 | 0 | 7351 | 118 |
| — | Grok 4.7 | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 67\* | 83 | 73\* | 100 | - | 83 | 47 | 73\* | 100\* | 100 | 83 | 60 | 75\* | 56\* | - | 90\* | 73 | 0 | 16081 | 226 |
| — | Inkling Small | FP8 | Unknown | high | full | — | — | partial (8/17 suites complete) | 33\* | 33 | 36\* | 25 | - | 33 | 0 | 13\* | 42\* | 91 | 17 | 33 | 25\* | 25\* | - | 70\* | 47 | 0 | 6514 | 64 |
| — | Laguna S 2.1 | FP4 | Unknown | on | full | — | — | partial (8/17 suites complete) | 17\* | 8 | 9\* | 6 | - | 33 | 6 | 0\* | 8\* | 36 | 0 | 7 | 8\* | 0\* | - | 40\* | 0 | 4 | 4258 | 82 |
| — | Ling 3.0 Flash | BF16 | Unknown | on | full | — | — | partial (8/17 suites complete) | 28\* | 8 | 0\* | 0 | - | 8 | 0 | 0\* | 8\* | 18 | 8 | 7 | 8\* | 6\* | - | 20\* | 13 | 2 | 6036 | 113 |
| — | MiMo V2.6 Flash | FP8 + MXFP4 experts | SGLang | on | full | — | — | partial (8/17 suites complete) | 50\* | 8 | 0\* | 25 | - | 17 | 18 | 0\* | 17\* | 55 | 17 | 27 | 17\* | 6\* | - | 70\* | 27 | 33 | 17510 | 2146 |
| — | MiMo V2.6 Flash | FP8 | Unknown | on | full | — | — | partial (8/17 suites complete) | 50\* | 17 | 9\* | 25 | - | 8 | 18 | 0\* | 0\* | 36 | 8 | 13 | 0\* | 6\* | - | 60\* | 20 | 29 | 16149 | 359 |
| — | MiMo V2.6 Pro | FP8 | Unknown | on | full | — | — | partial (8/17 suites complete) | 50\* | 58 | 27\* | 69 | - | 33 | 24 | 0\* | 67\* | 73 | 33 | 20 | 42\* | 19\* | - | 80\* | 87 | 27 | 17315 | 495 |
| — | MiniCPM-V 4.7 35B-A3B | BF16 | vLLM | on | full | — | — | partial (8/17 suites complete) | 11\* | 0 | 0\* | 0 | - | 8 | 0 | 0\* | 8\* | 9 | 8 | 0 | 8\* | 12\* | - | 20\* | 7 | 0 | 2145 | 164 |
| — | MiniCPM-V 4.7 35B-A3B | INT4 W4A16 experts, BF16 dense | vLLM | on | full | — | — | partial (8/17 suites complete) | 11\* | 0 | 0\* | 0 | - | 8 | 0 | 0\* | 17\* | 0 | 8 | 7 | 0\* | 6\* | - | 0\* | 7 | 3 | 2840 | 19 |
| — | MiniMax M3.1 Flash | NVFP4 experts, MXFP8 (QAT) | vLLM | high | full | — | — | partial (8/17 suites complete) | 11\* | 8 | 0\* | 0 | - | 33 | 0 | 0\* | 33\* | 36 | 8 | 7 | 8\* | 6\* | - | 10\* | 7 | 0 | 11619 | 969 |
| — | Mistral Large 4 | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 33\* | 8 | 36\* | 31 | - | 58 | 24 | 0\* | 33\* | 64 | 8 | 13 | 33\* | 25\* | - | 60\* | 27 | 35 | 18304 | 271 |
| — | Muse Glimmer 30B | NVFP4 + FP8 mixed (NVIDIA ModelOpt) | vLLM | high | full | — | — | partial (8/17 suites complete) | 56\* | 8 | 18\* | 19 | - | 17 | 0 | 7\* | 42\* | 36 | 17 | 0 | 8\* | 6\* | - | 30\* | 0 | 0 | 4574 | 88 |
| — | Muse Wonder | Unknown | Unknown | high | full | — | — | partial (8/17 suites complete) | 72\* | 67 | 73\* | 88 | - | 58 | 47 | 53\* | 67\* | 91 | 58 | 53 | 58\* | 31\* | - | 80\* | 87 | 0 | 5072 | 48 |
| — | Muse Wonder | Unknown | Unknown | low | full | — | — | partial (8/17 suites complete) | 89\* | 75 | 73\* | 94 | - | 67 | 35 | 27\* | 92\* | 91 | 50 | 67 | 67\* | 25\* | - | 80\* | 80 | 0 | 2268 | 20 |
| — | Muse Wonder | Unknown | Unknown | max | full | — | — | partial (8/17 suites complete) | 78\* | 75 | 73\* | 100 | - | 67 | 47 | 20\* | 83\* | 91 | 67 | 60 | 83\* | 31\* | - | 80\* | 100 | 2 | 9728 | 95 |
| — | Muse Wonder | Unknown | Unknown | medium | full | — | — | partial (8/17 suites complete) | 72\* | 92 | 64\* | 100 | - | 75 | 65 | 40\* | 92\* | 91 | 83 | 80 | 58\* | 44\* | - | 80\* | 93 | 0 | 3604 | 34 |
| — | Nemotron 3 Super | Unknown | Unknown | on | full | — | — | partial (8/17 suites complete) | 6\* | 17 | 0\* | 6 | - | 17 | 0 | 0\* | 17\* | 18 | 17 | 0 | 33\* | 0\* | - | 40\* | 7 | 0 | 3038 | 28 |
| — | Nemotron 3 Ultra | Unknown | Unknown | on | full | — | — | partial (8/17 suites complete) | 22\* | 25 | 27\* | 25 | - | 25 | 12 | 7\* | 17\* | 45 | 25 | 7 | 17\* | 12\* | - | 60\* | 47 | 0 | 2097 | 61 |
| — | Nemotron 3.5 Bolt | IQ2_XXS + NVFP4 + Q8_0 mixed (NVIDIA ModelOpt) | TensorFold (Zig) | on | full | — | — | partial (8/17 suites complete) | 11\* | 0 | 0\* | 0 | - | 25 | 0 | 0\* | 8\* | 0 | 8 | 7 | 0\* | 0\* | - | 40\* | 7 | 20 | 17151 | 1414 |
| — | Nemotron 3.5 Lightning | NVFP4 | Unknown | on | full | — | — | partial (8/17 suites complete) | 6\* | 0 | 0\* | 0 | - | 8 | 6 | 0\* | 8\* | 0 | 8 | 7 | 0\* | 0\* | - | 0\* | 7 | 0 | 7403 | 233 |
| — | Nemotron 3.5 Super VL | NVFP4 mixed precision (NVIDIA ModelOpt) | TensorFold (Zig) | on | full | — | — | partial (8/17 suites complete) | 11\* | 25 | 9\* | 19 | - | 50 | 0 | 7\* | 25\* | 36 | 17 | 7 | 33\* | 12\* | - | 40\* | 0 | 6 | 12589 | 1092 |
| — | Ornith 1.5 122B | NVFP4 experts, FP8 attention (NVIDIA ModelOpt) | vLLM | on | full | — | — | partial (8/17 suites complete) | 17\* | 0 | 0\* | 6 | - | 0 | 0 | 0\* | 17\* | 18 | 0 | 13 | 8\* | 6\* | - | 0\* | 0 | 26 | 15810 | 1574 |
| — | Qwen3.6 35B-A3B | NVFP4 | vLLM | on | full | — | — | partial (8/17 suites complete) | 6\* | 8 | 0\* | 0 | - | 0 | 6 | 0\* | 8\* | 0 | 0 | 0 | 0\* | 6\* | - | 20\* | 7 | 3 | 7002 | 44 |
| — | Qwen3.8 27B | AWQ-INT4 | vLLM | low | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 17\* | 8 | 0\* | 6 | - | 8 | 0 | 0\* | 29\* | 18 | 8 | 0 | 17\* | 6\* | - | 20\* | 0 | 1 | 3989 | 28 |
| — | Qwen3.8 27B | AWQ-INT4 | vLLM | medium | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 6\* | 12 | 0\* | 3 | - | 4 | 0 | 3\* | 23\* | 5 | 17 | 7 | 8\* | 6\* | - | 20\* | 13 | 3 | 5646 | 40 |
| — | Qwen3.8 27B | AWQ-INT4 | vLLM | xhigh | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 0\* | 8 | 9\* | 0 | - | 0 | 0 | 0\* | 33\* | 9 | 0 | 20 | 0\* | 6\* | - | 20\* | 13 | 32 | 21507 | 170 |
| — | Qwen3.8 27B | MLX 4-bit | MTPLX | low | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 11\* | 0 | 9\* | 12 | - | 8 | 0 | 0\* | 33\* | 18 | 17 | 7 | 8\* | 12\* | - | 20\* | 20 | 0 | 4054 | 89 |
| — | Qwen3.8 27B | MLX 8-bit | MTPLX | low | full | — | — | partial (8/17 suites complete) | 28\* | 17 | 0\* | 12 | - | 8 | 0 | 0\* | 17\* | 0 | 8 | 7 | 25\* | 6\* | - | 10\* | 33 | 0 | 3643 | 101 |
| — | Qwen3.8 27B | Splash 4-bit | Splash | low | full | — | — | partial (8/17 suites complete) | 6\* | 17 | 0\* | 6 | - | 17 | 0 | 0\* | 17\* | 0 | 8 | 0 | 8\* | 6\* | - | 10\* | 13 | 0 | 4102 | 96 |
| — | Qwen3.8 Flash-Next | Unknown | Unknown | on | full | — | — | partial (8/17 suites complete) | 0\* | 8 | 9\* | 6 | - | 17 | 0 | 0\* | 33\* | 18 | 0 | 0 | 17\* | 12\* | - | 40\* | 33 | 44 | 23533 | 431 |
| — | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | full | — | — | partial (8/17 suites complete) | 6\* | 17 | 9\* | 12 | - | 17 | 0 | 0\* | 0\* | 27 | 8 | 13 | 8\* | 6\* | - | 30\* | 40 | 30 | 16418 | 762 |
| — | Qwen3.8 Flash-Next | INT4-AutoRound, 5 of 10 experts | TensorFold (Zig) | medium | full | — | — | partial (8/17 suites complete) | 11\* | 42 | 0\* | 12 | - | 0 | 0 | 0\* | 8\* | 18 | 8 | 0 | 17\* | 12\* | - | 20\* | 27 | 33 | 16214 | 474 |
| — | Qwen3.8 Flash-Next | MLX 4-bit | TensorFold | medium | full | — | — | partial (8/17 suites complete) | 11\* | 17 | 9\* | 12 | - | 8 | 18 | 0\* | 17\* | 55 | 8 | 13 | 33\* | 6\* | - | 70\* | 27 | 19 | 13998 | 608 |
| — | Qwen3.8 Flash-Next | MLX 4-bit | MTPLX | medium | full | — | — | partial (8/17 suites complete, 1 legacy answers) | 22\* | 25 | 9\* | 38 | - | 8 | 12 | 7\* | 12\* | 55 | 17 | 13 | 17\* | 6\* | - | 60\* | 40 | 15 | 11332 | 161 |
| — | Qwen3.8 Flash-Next | NVFP4 | vLLM | medium | full | — | — | partial (8/17 suites complete) | 44\* | 17 | 36\* | 25 | - | 8 | 6 | 7\* | 33\* | 55 | 8 | 7 | 25\* | 6\* | - | 50\* | 53 | 2 | 6063 | 170 |
| — | Claude Haiku 5.5 | Unknown | Unknown | max | lite | — | — | partial (1/17 suites complete) | 0\* | 0\* | 33\* | 100\* | - | 33\* | 0\* | 0\* | 0\* | 0 | 0\* | 33\* | 67\* | 33\* | - | 100\* | 0\* | 64 | 27518 | 112 |
| — | Claude Sonnet 5.5 | Unknown | Unknown | low | lite | — | — | partial (1/17 suites complete) | 50\* | 100\* | 100\* | 100\* | - | 100\* | 0\* | 67\* | 100\* | 100 | 67\* | 100\* | 67\* | 33\* | - | 50\* | 67\* | 0 | 1077 | 7 |
| — | Claude Sonnet 5.5 | Unknown | Unknown | max | lite | — | — | partial (1/17 suites complete) | 0\* | 100\* | 33\* | 100\* | - | 100\* | 0\* | 0\* | 100\* | 25 | 33\* | 67\* | 67\* | 0\* | - | 100\* | 33\* | 51 | 22535 | 155 |
| — | Claude Sonnet 5.5 | Unknown | Unknown | medium | lite | — | — | partial (1/17 suites complete) | 50\* | 100\* | 100\* | 100\* | - | 100\* | 0\* | 67\* | 100\* | 100 | 100\* | 100\* | 67\* | 0\* | - | 50\* | 67\* | 0 | 1186 | 9 |
| — | DeepSeek V4.1 Flash | EXL3 2.9bpw | vLLM + ExLlamaV3 | max | lite | — | — | partial (1/17 suites complete) | 50\* | 100\* | 67\* | 100\* | - | 0\* | 0\* | 0\* | 100\* | 25 | 33\* | 33\* | 67\* | 33\* | - | 100\* | 67\* | 36 | 20212 | 1548 |
| — | DeepSeek V4.1 Flash | Native FP8, FP4 experts | SGLang | max | lite | — | — | partial (1/17 suites complete) | 50\* | 100\* | 0\* | 100\* | - | 67\* | 0\* | 0\* | 100\* | 75 | 67\* | 33\* | 67\* | 33\* | - | 50\* | 67\* | 28 | 17291 | 714 |
| — | Gemma 4 26B-A4B | NVFP4 | vLLM | off | lite | — | — | partial (1/17 suites complete) | 100\* | 0\* | 0\* | 0\* | - | 0\* | 0\* | 0\* | 0\* | 50 | 0\* | 0\* | 0\* | 0\* | - | 0\* | 0\* | 0 | 1316 | 10 |
| — | Gemma 4 31B | QAT W4A16 | vLLM | off | lite | — | — | partial (1/17 suites complete) | 100\* | 0\* | 33\* | 0\* | - | 0\* | 0\* | 0\* | 50\* | 25 | 0\* | 0\* | 0\* | 0\* | - | 100\* | 0\* | 0 | 648 | 10 |
| — | GLM-5.3 | EXL3 2.75bpw experts, 4-bit dense | TensorFold | high | lite | — | — | partial (1/17 suites complete) | 100\* | 0\* | 33\* | 50\* | - | 33\* | 0\* | 33\* | 50\* | 50 | 33\* | 67\* | 33\* | 0\* | - | 100\* | 33\* | 10 | 8924 | 344 |
| — | GLM-5.3 | EXL3 2.75bpw experts, 4-bit dense | TensorFold | low | lite | — | — | partial (1/17 suites complete) | 50\* | 0\* | 33\* | 50\* | - | 33\* | 0\* | 0\* | 50\* | 25 | 0\* | 33\* | 33\* | 0\* | - | 50\* | 67\* | 0 | 1558 | 59 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | low | lite | — | — | partial (1/17 suites complete) | 50\* | 0\* | 0\* | 50\* | - | 33\* | 0\* | 0\* | 0\* | 50 | 0\* | 33\* | 33\* | 0\* | - | 0\* | 33\* | 3 | 1869 | 64 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | max | lite | — | — | partial (1/17 suites complete) | 100\* | 0\* | 67\* | 100\* | - | 33\* | 0\* | 0\* | 0\* | 25 | 33\* | 33\* | 33\* | 0\* | - | 50\* | 0\* | 36 | 17928 | 776 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, 4-bit dense | TensorFold | off | lite | — | — | partial (1/17 suites complete) | 50\* | 0\* | 67\* | 0\* | - | 33\* | 0\* | 0\* | 0\* | 25 | 0\* | 0\* | 33\* | 0\* | - | 0\* | 0\* | 0 | 3590 | 154 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | low | lite | — | — | partial (1/17 suites complete) | 0\* | 0\* | 33\* | 0\* | - | 0\* | 0\* | 0\* | 0\* | 25 | 0\* | 33\* | 67\* | 0\* | - | 100\* | 0\* | 0 | 763 | 45 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | max | lite | — | — | partial (1/17 suites complete) | 50\* | 0\* | 67\* | 100\* | - | 33\* | 0\* | 0\* | 50\* | 50 | 33\* | 33\* | 33\* | 0\* | - | 50\* | 0\* | 33 | 17443 | 1045 |
| — | GLM-5.3 Flash | EXL3 4.0bpw experts, FP8 dense | vLLM + ExLlamaV3 | off | lite | — | — | partial (1/17 suites complete) | 100\* | 0\* | 33\* | 50\* | - | 33\* | 0\* | 0\* | 50\* | 50 | 67\* | 0\* | 33\* | 0\* | - | 0\* | 33\* | 0 | 3128 | 174 |
| — | MiMo V2.6 Flash | FP8 + MXFP4 experts | SGLang | off | lite | — | — | partial (1/17 suites complete) | 50\* | 0\* | 33\* | 50\* | - | 0\* | 0\* | 0\* | 0\* | 0 | 0\* | 0\* | 33\* | 0\* | - | 50\* | 0\* | 0 | 5168 | 485 |
| — | Mistral 5 Nano | MXFP4 experts, MXFP8 (as released) | vLLM (Mistral fork) | high | lite | — | — | partial (1/17 suites complete) | 100\* | 0\* | 33\* | 50\* | - | 33\* | 0\* | 0\* | 100\* | 100 | 0\* | 0\* | 33\* | 0\* | - | 0\* | 67\* | 3 | 9871 | 606 |
| — | Qwen3.6 35B-A3B | NVFP4 | vLLM | off | lite | — | — | partial (1/17 suites complete) | 50\* | 0\* | 0\* | 0\* | - | 0\* | 0\* | 0\* | 0\* | 0 | 0\* | 0\* | 33\* | 0\* | - | 0\* | 0\* | 0 | 2450 | 15 |

Suites: `apex` Apex (32), `api` Salesforce APIs (12), `ci` CI/CD (12), `cli` Salesforce CLI (16), `diagnose` Diagnosis (47), `docs` Salesforce docs (12), `fflib` fflib Enterprise Patterns (17), `flow` Flow (17), `limits` Governor limits & pushback (18), `lwc` Lightning Web Components (11), `npsp` Nonprofit Success Pack (12), `packaging` Packaging (15), `permissions` Permissions & access (14), `scratch-def` Scratch org definitions (18), `security` Security review (45), `soql` SOQL (16), `taf` Trigger Actions Framework (15)
