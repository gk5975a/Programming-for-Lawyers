from Contract_Reader import read_contract
from clause_extractor import extract_privacy_clauses
from privacy_analyzer import analyze_privacy_clauses

# Location of our sample contract
contract_path = "Capstone/sample_vendor_agreement.txt"
analyzed_contract = "Capstone/ANALYZED_CONTRACT.txt"

with open(analyzed_contract, "w", encoding="utf-8") as f:
 print("=" * 60)
 print("CONTRACT PRIVACY LAW COMPLIANCE ANALYZER AI AGENT")
 print("=" * 60)

 f.write("\nCONTRACT PRIVACY LAW COMPLIANCE ANALYZER AI AGENT\n")
 f.write("=" * 60)

try:
 with open(analyzed_contract, "a", encoding="utf-8") as f:
    # Read the contract
    print("\nStep 1: Reading contract...")

    f.write("\nStep 1: Reading contract...")

    sections = read_contract(contract_path)

    print("\nContract successfully read into AI agent!\n\n")

    f.write("\nContract successfully read into AI agent!\n")
  
    print("\nCONTENT OF CONTRACT AS EXTRACTED IS DISPLAYED AS FOLLOWS\n")
    print("=" * 60)
    f.write("\nCONTENT OF CONTRACT AS EXTRACTED IS DISPLAYED AS FOLLOWS\n")
    f.write("=" * 60)
    f.write("\n")
    
    for section in sections:

        print( section["text"])
        f.write(section["text"]) 
        f.write("\n")
   
 #############################################################################
    print("\n")
    f.write("\n")
    print("=" * 64)
    f.write("=" * 64)
    print("THE AI AGENT WILL NOW EXTRACT CLAUSES RELEVANT TO PRIVACY LAW")
    f.write("\nTHE AI AGENT WILL NOW EXTRACT CLAUSES RELEVANT TO PRIVACY LAW\n")
    print("=" * 64)
    f.write("=" * 64)

    print("\nStep 2: Identifying privacy clauses...")
    f.write("\nStep 2: Identifying privacy clauses...\n")

    privacy_clauses = extract_privacy_clauses(sections)
    
    print("\n Number of privacy-related clauses identified in Contract:",
            len(privacy_clauses)
        )
    f.write("\n Number of privacy-related clauses identified in Contract:{len['privacy_clauses']}\n" )
        
    print("\nSUMMARY OF IDENTIFIED INFORMAITON PRIVACY-RELATED CLAUSES IN THE CONTRACT")
    f.write("\nSUMMARY OF IDENTIFIED INFORMAITON PRIVACY RELATED CLAUSES IN THE CONTRACT\n")
    print("-" * 60)
    f.write("-" * 60)
    
    for clause in privacy_clauses:
    
            print("\nClause number :", clause["clause_number"])
            #f.write("\nClause number :", clause["clause_number"])
            f.write(f"\nClause number: {clause['clause_number']}\n")
            print("\nHeading:", clause["heading"])
           # f.write("\nHeading:", clause["heading"])
            f.write(f"\nHeading: {clause['heading']}\n")
    
            print(
                "\nCategories:",
                ", ".join(clause["categories"])
            )
            f.write(f"\nCategories: {', '.join(clause['categories'])}\n")
    
            print(
                "\nLocation in Contract:",
                clause["source_location"]
            )
            f.write(f"\nLocation in Contract: {', '.join(clause['source_location'])}\n")
    
            print("\nExact contract wording of clause:")
            print(clause["text"])
            f.write(f"\nExact contract wording of clause:{clause ['text']}\n")
            print("\n")
           # f.write("\n")
            #print(clause["text"])
           # f.write(clause["text"])
            
            print("-" * 80)
            f.write("-" * 80)
            
           # print("\nCLAUSE IDENTIFICATION TEST COMPLETED")
   ####################################################################### 
    #print("=" * 80)
    print("\n")
    print("=" * 90)
    print("AI AGENT WILL NOW CONNECT TO OLLAMA AND PASS PRIVACY-RELATED CLAUSES TO IT FOR ANALYSIS")
    print("=" * 90)

    f.write("\n\n")
    f.write("=" * 90)
    f.write("\n AI AGENT WILL NOW CONNECT TO OLLAMA AND PASS PRIVACY-RELATED CLAUSES TO IT FOR ANALYSIS\n")
    f.write("=" * 90)
    f.write("\n")

    # STEP 3: Analyze clauses using Ollama.
    print("\nStep 3: Analyzing clauses using Ollama...")
    print ("\n") 

    f.write("\nStep 3: Analyzing clauses using Ollama...")
    f.write("\n")

    analyses = analyze_privacy_clauses(privacy_clauses)

    print("\n" + "=" * 60)
    print("OLLAMA RETURN ANALYSIS RESULTS TO AI AGENT.")
    print("=" * 60)

    f.write("\n" + "=" * 60)
    f.write("\nOLLAMA RETURN ANALYSIS RESULTS TO AI AGENT.")
    f.write("\n" + "=" * 60)

    for result in analyses:
       
            print("\nClause:", result["clause_number"])
            f.write(f"\nClause:{result["clause_number"]}\n")

            print("Heading:", result["heading"])
            f.write(f"\nHeading:{result["heading"]}\n")

            print("\nOriginal contract wording:")
            print(result["original_text"])
            f.write(f"\nOriginal contract wording:{result["original_text"]}\n")

            print("\nAI explanation:")
            print(result["clause_summary"])
            f.write(f"\nAI explanation:{result["clause_summary"]}\n")

            print("\nPotential risks:")
          
            if result["potential_risks"]:

                for risk in result["potential_risks"]:
    
                    print("-", risk["risk"])
                   
                    print("  Reason:", risk["reason"])
                  
                    print("  Severity:", risk["severity"])
                   
    
            else:
             print("No potential risks identified.")
               
            print("\nMissing or unclear information:")
            
            for item in result["missing_or_unclear_information"]:
                print("-", item)
              
            print("\nQuestions for lawyer:")
          
            for question in result["questions_for_lawyer"]:
             print("-", question)
              
            print("\nPreliminary observation:")
           
            print(result["preliminary_observation"])
           
            print("\n")
           
            print("-" * 85)
         
    
    print("\n AI AGENT HAS ANALYZED YOUR CONTRACT AND PROVIDED EXPLANATION TO YOUR CONTRACTS CLAUSES, RISK OF CLAUSES AND SEVERITY OF RISK WITH REGARDS TO CCPA/CPRA")
   
    print("\n")
  
    print ("COPY OF ANALYZED CONTRACT IS IN PROGRAM FOLDER UNDER THE NAME, ANALYZED_CONTRACT.TXT") 
    print("\n")
    print("\n")
except Exception as error:

  print("\nERROR:", error)

  print ("\nCheck your internet connectivity and run the program again. Ollama is having issues connecting and rendering responses")

  print("\n")
 
