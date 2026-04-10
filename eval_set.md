# Evaluation Set

## Normal Case
Input:Finished dashboard creation. Waiting on data from testing team. Found major bugs need to send to development team to fix. Client meeting approved initial design and requested prototype demo walkthrough next week.

What a good output should do:
- Organize notes into category headers provided Weekly Work Updates, Blockers, Risks/Dependencies, Next Steps
- Identify dependency on testing team as blocker 
- Identify action item for development team and next steps for analyst team to demo prototype
- Produce a professional, concise summary email  
- No hallucinated details  

------
## Edge Case 
Input:Did some work. Few issues. Need to follow up.

What a good output should do:
- Maintain structured output  
- Not invent details  
- Use “Unclear” where necessary  
- Keep summary generic but professional  
- Not overconfident  

------
## Unclear Ownership
Input: Completed bug fixes. Mary might take care of API fixes. Deadline not finalized yet. Need to create presentation prototype. 

What a good output should do:
- Maintain structured output 
- Note when ownership unclear
- Note "Human Review Needed" when unclear
- Not assign ownership   
- Note deadline as unclear  

------
## Failure Case 
Input:[Empty]

What a good output should do:
- Clearly indicate insufficient input  
- Respond with “Please provide some information to get started”  
- Avoid generating fake content  

------
##  Messy Input
Input: dashboard done; Mary 10 bugs fixed, 5 left for Sam;  data?? not yet; talked to client they liked but asked changes and demo; next week maybe finalize deadline and scope??

What a good output should do:
- Clean up and structure the messy input  
- Clearly note where more information is needed
- Note "Human Review Needed" when unclear
- Interpret shorthand correctly 
- No hallucinated details
- Identify and xleary note missing data as follow ups under next steps  
