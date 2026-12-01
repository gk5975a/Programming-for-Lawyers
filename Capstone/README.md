
Student Name: Gerald Kpangkpari

Date of Graduation: December 20, 2026
________________________________________


                                       CONTRACT PRIVACY LAW COMPLIANCE ANALYZER AI AGENT
                                    =====================================================
                                    
This program is a contract privacy law compliance analyzer AI agent that will analyze a vender agreement or contract and offer an assessment of what is required to be compliant with regards to privacy law particularly the California Consumer Protection Act(CCPA) and the California Privacy Rights Laws(CPRA).

Here the agent will  undertake the following,

(a) it will accept a contract or an agreement in .txt format.
(b) the agent will extract the relevant privacy-related clauses from the contract or agreement.
(c) the agent will summarize the relevant privacy related clauses and display same to the user.
(d) the agent will then submit the extracted clauses to Ollama.
(e) Ollama will will analyze the clauses in the light of CCPA/CPRA regulations and provide an explanation of what the relevant privacy clause is, what the protential risk of not complying with th CCPA/CPRA and what is required for it be compliant with the privacy statute.
(f) Agent will then return a response from ollama and display same in Codespaces terminal as well as write the response to text file called ANALYZED_CONTRACT.txt

This Program is made up of (4) python files namely, clause_extractor.py, Contract_Reader.py, privacy_analyzer and AI_agent.py

The program is run from the AI_agent.py file. This python file imports various methods/functions from the other python fils/classes and execute them.

HOW PROGRAM WORKS
--------------------

(1) The Contract_Reader.py reads into the AI agent a .txt document.
(2) The clause_extractor.py accepts the extracted document from the contract_reader.py and in turn extracts all privacy-related clauses from the document.
(3) The privacy_analyzer.py file connects the program to Ollama. It then accepts the extracted privay-related clauses and sent them to Ollama to analyze. Ollama does the analysis and offers an explanation of what each contract privacy related clause means. It also offers potential risks the clause may have with regards to the obligations imposed by CCPA/CPRA. Finally, Ollama will then provider suggestions to the user or lawyer doing the review of the contract document.
This feedback may guide the party to the contract in respect of the potential privacy issues to consider when executing the contract.
(4) A response from ollama is sent to the AI agent which inturn displays the results in Codespace terminal and also write the results to a .txt file called ANALYZED_CONTRACT.txt

NB. 

1.Initiated or run from the AI_agent.py file.

2.To be sure that the program creates and writes content to the ANALYZED_CONTRACT.txt file, delete that file from Capstone folder before running the AI_agent.py file each time.
