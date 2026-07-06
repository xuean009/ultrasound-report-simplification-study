# Prompt, model version and processing workflow

## Model and API settings

- Provider endpoint: DeepSeek API, `https://api.deepseek.com/chat/completions`
- API call period: 15 June 2026 to 27 June 2026, matching the study evaluation period
- API model identifier used in the workflow: `deepseek-chat`
- Mode: non-thinking mode
- Output language: Chinese
- Output format requested in the prompt: plain text, no Markdown
- Explicitly not used: `deepseek-reasoner`, thinking mode, tool calls, JSON output, streaming, fixed seed, retries, repeated generation, or output selection
- Generation parameters: no sampling or output-control parameters were intentionally overridden. DeepSeek official defaults were used, including `temperature=1`, `top_p=1`, and `response_format=text`; other unset parameters followed provider default behavior.

## System prompt

```text
你是一名专业的超声科医生。请将以下超声报告改写成通俗易懂的语言给患者看。
要求：
1. 保留关键测量数据。
2. 解释专业术语（如‘低回声’、‘TI-RADS分类’、‘囊肿’等）。
3. 语气要客观、安抚，减少患者不必要的恐慌。
4. 如果有异常，请务必用‘甲状腺’、‘肝脏’、‘肾脏’等解剖部位作为小标题（格式要求：使用【】包裹，例如【甲状腺】）逐个进行分析。
5. 如果报告完全正常，也要给予肯定的安抚。
6. 【严格禁止】使用Markdown格式（严禁出现 ###, **, - 等符号）。请直接使用纯文本段落。
7. 【重要】直接输出解读内容，不要有开场白（如“您好”、“这是您的报告解读”等）和结束语。
```

## Processing workflow

1. A routine ultrasound report was finalized through the usual clinical workflow.
2. The report text was de-identified before API submission. Direct identifiers such as patient names, hospital identification numbers and telephone numbers were removed.
3. The de-identified report text was submitted as the user message with the system prompt above during 15 June 2026 to 27 June 2026.
4. The generated simplified report was not shown directly to patients.
5. Two ultrasound physicians at the corresponding centre independently reviewed the unmodified AI output against the source report.
6. The reviewers formed a consensus assessment, corrected factual errors, omissions or unsupported additions, and approved the corrected patient-facing version.
7. The standard clinical report remained the authoritative record. The AI-simplified report was a reviewed communication layer and did not alter diagnosis, treatment, referrals, follow-up or medication instructions.

## Random allocation workflow

The local AI allocation software was `Ai报告分析.html`. The software itself is not included in this public repository. Only the randomization logic extracted from that software is documented here and in `randomization_logic_from_ai_software.md`.

The questionnaire workflow used JavaScript `Math.random()` at a 1:1 threshold. Values greater than 0.5 assigned the AI-simplified arm; values of 0.5 or lower assigned the standard-report arm. No blocking, stratification or other restrictions were used.
