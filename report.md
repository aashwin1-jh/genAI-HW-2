# Workflow Prototype Report

## Business Use Case

The workflow automates converting unstructured notes into structured updates and a concise executive summary email. 
The primary user is a business analyst responsible for communicating progress, blockers, and next steps to managers. 
The input consists of raw, unstructured notes that may include shorthand, incomplete thoughts, and unclear ownership. 
The output requires both clearly categorized structured notes under four defined headers and a professional summary email.

I thought this task valuable because as a business analyst I spend significant time organizing and refining notes into clear updates at work and it is a major pain point. Poorly structured communication leads to missed risks and unclear accountability. Automating this workflow improves consistency and ensures a standardized reporting format across teams.

---

## Model Choice

I used a Google AI Studio with gemini-flash 2.5 for ease of use and because it is free of cost. Since the task is focused on organization, formatting, and handling ambiguity, I felt this model was sufficient. I did not extensively test multiple models as I'm not very tech savvy but I hope to do so when I become more familiar with creating workflows. 
---

## Baseline vs. Final Design

Based on my results with using Gemini, I found that performance was driven more by prompt design than model capability. The model was able to handle normal cases well but the output varied significantly based on the instruction and constraints provided. 

The baseline design used a simple prompt instructing the model to generate structured notes and an email from raw input. It worked well for normal cases. The output was structured and readable and even left the misspelled word ("greenslights") uncorrected. While the output appeared correct for clean inputs, it did not seem reliable. The model was not explicitly told to avoid hallucination, handle unclear notes, or enforce strict formatting. The system would not have been able to work with messy unclear notes. 


The first revision introduced evaluation awareness by referencing the evaluation set and the system improved. The model began to:
- Flag unclear information using “Human Review Needed”  
- Avoid confidently guessing missing details  
- Handle messy inputs more carefully  
For example the raw notes said, “analusts will help testing” but instead of correcting it, the model corrected the spelling with a note - “Analysts to help with testing [Human Review Needed for spelling confirmation]”
This showed better alignment with real-world cases. However, the model still made small inferences by interpreting implied deadlines.


In the final version, I added stricter rules such as,
- “Do NOT infer deadlines, ownership, or intent unless explicitly stated”  
- “Use ‘Unclear’ when information is missing”  
- “Add ‘Human Review Needed’ for ambiguity”  

This made the output much more reliable and closer to what I expected based on the evaluation set. The output became more consistent, avoided hallucinated details, and handled messy inputs more conservatively. However, the model became less capable of addressing implicit context such as the sentiment in the raw notes that said "we're in a good spot...!".

---

## Limitations and Human Review Requirements

Human review is required in several scenarios. 

The model can avoid guessing when instructed to do so, but this also means it cannot fully interpret intent. In real business settings, this context may still be important.

Another limitation is that the model cannot always distinguish between when interpretation is okay and when it would be a risky assumption. Even with strict instructions, small inferences can still occur because the model is trained to produce coherent outputs.

Additionally some minor formatting inconsistencies can still occur if constraints are not strictly enforced.

Errors related to deadlines, ownership, etc could have significant business impact. Therefore, outputs should always be reviewed by a human.

---

## Deployment Recommendation

I would recommend deploying this workflow as a “draft assist” tool rather than a fully automated system. The prototype is effective at generating first-pass structured updates and summary emails which can reduce manual effort for analysts. With a draft, it's easier to fill in missing information and make edits especially when we can view it in an organized format.

I do not recommended complete reliance on this model at this stage due to the risk of incorrect assumptions in critical areas such as deadlines and ownership. Perhaps with further improvements the system could be used with more reliance.