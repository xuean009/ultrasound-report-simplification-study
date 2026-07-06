# Randomization logic

The local allocation interface itself is **not** included in this public repository. This document records only the randomization-relevant JavaScript logic.

## Allocation rule

The allocation workflow generated a random value with JavaScript `Math.random()` for each imported report.

```javascript
const isAiGroup = Math.random() > 0.5;
```

Allocation mapping: values greater than 0.5 assigned the AI-simplified report arm; values of 0.5 or lower assigned the standard-report arm.

## Notes for reproducibility

- The randomization was simple 1:1 allocation.
- No blocking, stratification, or minimization was implemented.
- The public repository does not contain the software interface, API key handling code, local storage code, report-code generation logic, or any real report text.
