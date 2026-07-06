# Randomization logic extracted from the local AI allocation software

The local AI allocation software was `Ai报告分析.html`. The software itself is **not** included in this public repository.

This document records only the randomization-relevant logic from that software.

## Allocation rule

The software generated a random value with JavaScript `Math.random()` for each imported report.

```javascript
const isAiGroup = Math.random() > 0.5;
```

Allocation mapping:

- `isAiGroup === true`: AI-simplified report arm.
- `isAiGroup === false`: standard-report or control arm.

The stored group label was:

```javascript
group: isAiGroup ? 'AI' : 'Control'
```

## Report code generation

The same local software generated a five-digit report code using JavaScript `Math.random()`:

```javascript
Math.floor(10000 + Math.random() * 90000).toString()
```

## Notes for reproducibility

- The randomization was simple 1:1 allocation.
- No blocking, stratification, or minimization was implemented in the local software.
- The public repository does not contain the software interface, API key handling code, local storage code, or any real report text.
