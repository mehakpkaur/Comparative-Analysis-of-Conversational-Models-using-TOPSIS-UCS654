# Comparative Analysis of Pre-trained Conversational Models using TOPSIS

---

## 📌 Problem Statement

To perform a comparative analysis of pre-trained conversational AI models using the TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) multi-criteria decision-making method.

Since the last digit of the roll number is **4**, the assigned task domain is:

> **Text Conversational Models**

---

## 🤖 Selected HuggingFace Models

1. DialoGPT (microsoft/DialoGPT-medium)
2. BlenderBot (facebook/blenderbot-400M-distill)
3. FLAN-T5 (google/flan-t5-base)
4. GPT-2 (gpt2)
5. OPT-350M (facebook/opt-350m)

---

## 📊 Evaluation Criteria

Five criteria were selected for evaluation:

| Criteria        | Type     | Description |
|---------------|----------|-------------|
| Parameters     | Cost     | Number of model parameters (Millions) |
| Model Size     | Cost     | Storage size in GB |
| Speed          | Benefit  | Relative inference speed score |
| Perplexity     | Cost     | Lower perplexity indicates better fluency |
| Performance    | Benefit  | Overall conversational performance score |

Equal weights were assigned to all criteria:

> Weight = 0.2 for each criterion

---

## 🧮 Methodology: TOPSIS Steps

1. Construct Decision Matrix  
2. Normalize the matrix using vector normalization  
3. Apply equal weights  
4. Determine Ideal Best (A⁺) and Ideal Worst (A⁻)  
5. Compute Euclidean distances  
6. Calculate TOPSIS closeness coefficient  
7. Rank models based on score  

---

## 📈 Results

| Model        | TOPSIS Score | Rank |
|-------------|-------------|------|
| GPT-2       | 0.6048      | 1 |
| FLAN-T5     | 0.5806      | 2 |
| DialoGPT    | 0.4380      | 3 |
| BlenderBot  | 0.3952      | 4 |
| OPT-350M    | 0.3727      | 5 |

---

## 🏆 Conclusion

Based on TOPSIS analysis with equal weights:

> **GPT-2 achieved the highest closeness coefficient (0.6048) and is therefore the best-performing conversational model among the selected alternatives.**

The result shows that GPT-2 provides a strong balance between performance, speed, and computational efficiency when evaluated across multiple criteria.

---

## 📎 Repository Contents

- `topsis_conversational.py` → Python implementation
- Output screenshots
- Result visualization (if included)

---
