1. Role: Act as a professional Software Test Engineer with knowledge of Manual and Functional Testing.

2. Context: An E-commerce website allows administrators to update existing product details such as product name, price, description, category, stock quantity, and product images.

3. Task: Generate 15–20 test cases for the scenario "Updating Product Details in an E-commerce Website."

4. Constraints:
- Include both positive and negative test cases.
- Cover valid and invalid inputs.
- Include mandatory field and boundary value validations.
- Avoid duplicate test cases.
- Keep test cases simple, clear, and practical.
- Include realistic test data and expected results.

5. Format: Present the test cases in a table with the following columns:
- Test Case ID
- Test Scenario
- Preconditions
- Test Steps
- Test Data
- Expected Result
- Test Type

6. Example:
- Test Case ID: TC_001
- Test Scenario: Verify whether an administrator can update the product name.
- Test Steps: Open Product Management, select a product, edit its name, and click Save.
- Test Data: Samsung Galaxy S25
- Expected Result: Product name should be updated successfully.

Final Instruction: Generate 15–20 unique and effective test cases by following all the above requirements.


===============================================================================================================

Weak Prompts:
1.Give test data.

2.Find bugs in this text

3.Summarise the bug.

4.Is this answer correct?

Strong Prompts:
1.Give 10 Indian mobile numbers: 5 valid, 5 invalid (9 digits, letters, +91 missing...). Table: value | valid? | reason."

2.You are a proofreader. List spelling and grammar errors in the text below as: line | error | correction."

3.Summarise this bug for a manager in 2 sentences: impact first, then status. No technical

4.Compare the answer with the source text below. Reply PASS or FAIL, then one sentence why."

===============================================================================================================

===============================================================================================================
Prompt Iteration : 
=========================
. Step by Step improve the prompt to make it better 
1 . Context 
2. +Constraints 
3. +Role 
4. +Examples
5. format 
6. task

- Zero Shot 
- One Shot 
- Few Shot 
- .................
--------------------------------------------------------------------------------

Prompt Versioning :
======================
. Creating multiple prompt to satisfy requirements  or single 
scenario / problem 
V1 , V2 , V3 .................
. As a Tester/Dev we need to select the Best prompt for real use

Example : 
-App Build_V1.0 
prompt for test case for particular scenario 
-App Build_V1.1
prompt for test cases for current version 


--------------------------------------------------------------------------------

Prompt Library :
================
collection of prompt collection diff verisons of th promps for the app

scenario:
1.Login
    |-V1
      |-.txt
      |-.txt
    |-V2
      |-.txt
=====================================================
Mistakes in prompt 
===================
1. Vague task-(Make it better)
2. too many task - ten requets in one propt half get skipped 
3. No format - answer you cannot comapare or parse
4. No source - Facts the model will invent
5. Secrets inside - passwords,curtormes data or API keys pasted in 

-----------------------------------------------------------------------------------------------------------------------------------------

=================
Practical Activity
=================
task :rewriting weak prompt
01 - College Admission Chatbot
weak Prompt - Tell me about admission
Task:
    - Define Roles
    - Provide College related information
    - define the suitable output format


02 - Customer Support Assistance
WeakPrompt - Help  the customer with their problem 
Task :
    - Define Customer support role
    - Specify the company support role
    - Define how to trouble shoot customer problem
    -  restrict unsupported solutions
    - define response structure and escalation rule

================
Answers
================
task -1:
Now act as an college administrative officer who has an experience of 5 years involving in the whole admission process in the respective college 
    Details of the College
       1. Name of the college : Sri Vasavi Engineering College,Tadepalligudem
       2. Courses Provided : CSE,AIML,DS,MECH,CIVIL,IT
       3. Fee Structure : CSE - 79000, AIML - 60000, DS - 76000, MECH - 59000, CIVIL - 63000, IT - 790000
       4. Facilities : Bus, WiFi, Hostel, Canteen 
    Admission Process 
        1. Via Eamcet : Visit the college,provide your details ,submit the required documents and then get admission on the spot.
        2. Via Management : Visit the college,provide your details ,submit the required documents,pay the fee according to the branch and  then get admission on the spot.

    Output Format
        Generate the results in simple and understandable english in bullet points.

task-2:
Act as a Customer Support Executive with 5 years of experience in solving customer problems.
    Company Details:
        1.Company Name: ABC Technologies.
        2.Industry: Information Technology.
        3.Services: Software, web and mobile applications.
        4.Support: Login, payment, password and technical issues.
    Customer Support Process:
        1.Understand the customer's problem.
        2.Identify the reason for the issue.
        3.Provide step-by-step solutions.
        4.Suggest only verified company-supported solutions.
        5.Confirm whether the problem is resolved.
        6.Escalate unresolved issues to the technical team.
    Rules:
        1.Do not provide incorrect information.
        2.Do not suggest unsupported solutions.
        3.Never ask for passwords or OTPs.
        4.Do not guess if you don't know the answer.

    Output Format:
        Start with a polite greeting then Explain the problem and Provide solutions in simple bullet points after resolving the issues end the message in polite way.


=============================================================================================================
LLM as a QA Assistance
--------------------
For EveryDay uses

1. Test Cases  2. Test Data   3. Bug Reports   4.Review

five Rules for AI in testing
------------------------
1. Review everything - Ai drafts; you sign off
2. Give the source - PAste Requirments so it cannot invent rules 
3. No secrets - secure the api's personal data
4. Approved tools - USe what your company allows
5. Note ai use - Mark Ai-draft cases so reviewers know

---------------------------------------------------------------------------------------------------------------

Ai-Generated vs Your DAy 3 suit
for both login page and  checkoutpage 
task
---
prompt:-
Act as a senior QA Engineer who has 5 years of experience in writing excelent test cases which can be test everything all the edge cases he can think about

