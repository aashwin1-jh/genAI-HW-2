## Prompts

### Prompt 1

- I need you to build a prototype for my workflow. use google ai studio to make llm call. - You can find the workflow task in README.MD
- Please generate the complete code in app.py file - code should be simple - the script should run from command line. - outputs should be in clear sections and saved to an output.txt file. - Also include clear comments and instructions to run the script

#### Thoughts on output for prompt 1

- The model understood the workflow correctly.
- Gave correct instructions to run the file
- It gave the structure as outlined with 4 headers and organized the notes under each
- A concise professional email was generated
- It stayed honest to the input including keeping the misspelled word "greenslighted
- It did not mark anything as needs information or unclear or take into consideration any of the inputs from the evaluation set. 

### Revision 1 

- Please build a python prototype in app.py for the workflow described in README.md
- The script should run from command line
- Consider the evaluations in eval_set.md - Outputs should be in clear sections and saved to a output-prompt-2.txt file. - Include clear comments and instructions to run the script 


#### Thoughts on output for Revision 1 

- Structure and organization remaind the same
- It added clear expectations around handling ambiguity (e.g., using “Human Review Needed”). This is because I clearly stated in the prompt to reference the eval_set.md. It followed the stricter rules outlined in the evaluation set.
- The output improved in identifying dependencies and risks, but slightly worsened by introducing mild over-inference (e.g., assuming deadlines or expectations not clearly stated)
- The output became more operationally useful with clearer next steps 
- The strict “no hallucination” rules still needs improvement.

### Revision 2

- Please build a python prototype in app.py for the workflow described in README.md
- The script should run from command line
- Consider the evaluations in eval_set.md
- Do not hallucinate or add information not present in input
- Do not infer deadlines, ownership, or intent unless explicitly stated in input
- If information is unclear or missing, explicitly and simply write “Unclear”
- If ownership or wording is ambiguous, add “Human Review Needed”
- Keep bullet points concise and consistent
- Executive summary email should be professional, concise, and under 120 words
- Outputs should be in clear sections and saved to a output.txt file
- Include clear comments and instructions to run the script

#### Thoughts on output for Revision 2
- Seems like the model did better with stricter constraints and got more cautious in the output by being better at flagging notes needed for human review. 
- It improved in avoiding hallucinations but the formatting seems different. It used "-" for bullets which now uses "*". Formatting should be specified. 
- There is some minor inference where the email states "client approved demo" when notes say "client liked demo". The prompt limits inference to deadlines. 
- It is not context aware, it did not include positive sentiments from "we're in a good spot..." so it became less insightful

