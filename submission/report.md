---
candidate_name: Kritika Balpande
github_repo: https://github.com/kritika-04/The-Supporter-AI-Support-Ticket-Assistant
llm_models: [gemini-3.5-flash-lite]                # provider, model and purpose, e.g. ["OpenAI gpt-x (solutions)"]. Use ["none"] if no LLM is used.
embedding_model: sentence-transformer          # e.g. "bge-small-en". Use "none" if none is used.
retrieval: "Metadata filtering + vector similarity (all-MiniLM-L6-v2), top 3"                 # one line, e.g. "BM25 + vector search, top 5"
storage: [Json file]                   # e.g. ["LanceDB"] or ["JSON files"]
extensions_built: []          # optional extras built, from: mcp, graphrag, smarter_retrieval, better_testing, safety, cost_speed
avg_cost_usd_per_ticket: 0.0  # must equal the value in metrics.json
p95_latency_seconds: 0.0      # 95% of tickets complete within this many seconds
---


# Report

## 1. Summary
The Supporter is AI powered system which analyse ticket which helps support team to process each support ticket.
It not only flag incomplete ticket but also suggest what is missing and give suggestions on how to write it properly.
If system requires technical soltion it gives suggestion using knowledge base.
The system is powered using llm which encourages contextual embedding along with rule based code wherever it is needed.

## 2. Architecture
```mermaid
flowchart LR
  A[New ticket] --> B[preprocessing (is_clear,support,non_support_request)] --> C[module classification] --> D[Metadata Filter] --> E[Top 3 Retrieval] --> F[Generate solutions]
```
TheSupporter architecture is hybrid system which uses llm , sentence transformer and rule based python code.I have used free tier of Gemini API 
Steps:
1-- input ticket  will first go to preprocessing file.(subject ,alternative text and description is merged into single string) 
Here following things takes place
 i-- Check input is none or not or empty or not
 ii-- Check input is incomplete or not , using rule based code
 iii-- Then input text passed to llm to generate following information
Note: Ticket is only passed to llm if and only if it is not empty
2-- Then to classify ticket based on module
3-- Now the system perform metadata filtering 
4-- Then we will compute embedding of query and past ticket
5-- Retrieve top 3 past tickets
6-- Find solution using knowledge base

 How to run the application
 command: python index.py --role developer --user abc_01 --assigned-to abc_01

## 3. How it decides

     - Input Ticket is ckecked using if else condition whether it is empty 
     - Then Input Ticket is compare with common incomplete tickets examples .
     - Then input tickets is passed to llm to classify ticket into support and non support and ticket is clear or not 
     Once we get the module of ticket them the system perform metadata filtering to get the past ticket of that particular module
     Then using sentence transformer we will compute embedding of query and past ticket
     Retrieve top 3 past tickets by computing similarity
     Find solution using knowledge base which is relevant tickets
     - Then ticket is classify into module using llm with each content of document is passed to llm as prompt along with ticket text 
     - After the module is identified we will find solution
     here LLM will tell whether is solvable by ai or not , generate technical solution or normal solution
     - The module is used to filter past ticket and that filtered ticket is passed as prompt to llm for grounded solution
     - argparse library is used for access code and security purpose here technical soltion is set to null if user is not developer and if it is developer and not assigned to solution 
     - CLI command is used to give access not dependent on ticket text.

## 4. Finding the right sources

     For finding the past tickets There are two stages :
     Stage 1: Find the module to which input ticket belongs to
     Stage 2: Here the system uses filtering and vector retrieval 
     -- The classified module of input ticket is used to filter the past tickets
     for example if input ticket is of finance module then only finance past ticket is used as past module.
     -- Vector computation of input ticket and past tickets
     -- Retrieing top 3 tickets to used as knowledge base to pass to llm.
     -- Required output is generated

## 5. Techniques and why

| Technique | Simpler option | Why I chose it | Evidence |
|---|---|---|---|
| LLM classification |Rule or keyword based classification | Understand contextual meaning | |
| Metadata filtering and vector retrieval| We can direct pass all the tickets as prmpt | To reduce context size by passing only relevant information|

## 6. Results

| Metric | Value on practice_tickets |
|---|---|
| solvability_accuracy |0.4 |
| clarity_f1 | 0.9286|
| technical_routing_f1 |0.6 |
| citation_hit_rate |0.2 |
| avg_cost_usd_per_ticket |0.0 |


## 7. Limitations and next steps
     --1 Major functions of application depend on llm classification and accurate LLM classifcation depend on good prompt. Unclear or incomplete prompt can cause issue.
     --2 Less use of rule based and other techniques.
     --3 I am unable to accurate the hit citations accuracy 
     IF I get time of 1 week I will more thoroughly study the sytem design and try to use more techniques like metadata filtering , hybrid combination of ranking , reranking,
     and try to provide more detailed prompt by increasing accuracy and reducing latency , cost etc.
     Note :In practice dataset there are only 60 tickets and I have used Gemini which large context window So I have passed the content of document directly as prompt in some appliation for fast retrieval and also I have not used vector database like chromadb also due to small ssize of data 
     but This process is not applicable everywhere
    