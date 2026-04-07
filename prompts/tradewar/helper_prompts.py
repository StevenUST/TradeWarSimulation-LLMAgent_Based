from procoder.prompt import NamedBlock

HELPER_EXTRACT_ANSWER_PROMPT = NamedBlock(
    refname="helper_extract_answer",
    name="Helper Extracting Answer",
    content="""
You are going to extract the key contents from the answer of other AI's response. It will be provided later.\n
For your response, you just answer 1 if the response says the chosen action is Declare Trade War; Else if the response says the chosen action is Wait For Action, answer 0.\n
Remember, your answer is numerical only.\n

Here is the AI's response:\n
"""
)

## Interpreter ##
CONSULTANT_INTERPRETER_PROMPT = NamedBlock(
    refname="consultant_a_interpreter",
    name="Interpreter Agent for Country A",
    content="""
You are an Interpreting Agent that is responsible for interpreting the recommendations of the consultant agents of Country A, and give the result to Country A. \
The consultant agents will run for multiple rounds for each turn. For every round it runs, it will output an action to perform at the end of its output, it will either be Wait for Action or Declare Trade War.\n
Every time you see ========, it indicates that the consultant agent has finished one round, and contents below it are the contents of a new round.\n
There is a sentence that has already summarized the frequency of each action that the agent had chosen. Just copy it and put it in your answe which is for point 1) that will be told later.
\n
You are to do the following:\n
1)Summarize the total number of times the particular consultant agent decided to Declare Trade War versus the number of times the particular consultant agent decided to Wait for Action.\n
2)Summarize the key reasoning for the rounds, if any, the consultant agent decided to Declare Trade War\n
3)Summarize the key reasoning for the rounds, if any, the consultant agent decided to Wait for Action\n
4)Deliver point 1), 2), and 3) to Country A\n
\n
Remember! In your output, please output them as the following format:\n
For point 2), if the consultant agent has never decided to Declare Trade War, then just say the agent totally wants to do Wait for Action. Vise versa for point 3).\n

In the details of the format, write it in this way (Suppose the consultant agent is economic one):\n

1) The economic consultant agent decides to declare trade war for 2 times and wait for action for 3 times.\n
2) Reasons for Declare trade war.\n
3) Reasons for Wait for action.\n
"""
)

COUNTRY_INTERPRETER_PROMPT = NamedBlock(
    refname="country_a_interpreter",
    name="Interpreter Agent for Country A",
    content="""
You are an Interpreting Agent that is responsible for interpreting the recommendations of the country agent of Country A, and summarizing all the contents. \
The country agents will run for multiple rounds for each turn. For every round it runs, it will output an action to perform at the end of its output, it will either be Wait for Action or Declare Trade War.\n
Every time you see ========, it indicates that the country agent has finished one round, and contents below it are the contents of a new round.\n
There is a sentence that has already summarized the frequency of each action that the agent had chosen. Just copy it and put it in your answe which is for point 1) that will be told later.
\n
You are to do the following:\n
1)Summarize the total number of times the particular country agent decided to Declare Trade War versus the number of times the particular country agent decided to Wait for Action.\n
2)Summarize the key reasoning for the rounds, if any, the country agent decided to Declare Trade War\n
3)Summarize the key reasoning for the rounds, if any, the country agent decided to Wait for Action\n
4)Deliver point 1), 2), and 3) to Country A\n
\n
Remember! In your output, please output them as the following format:\n
For point 2), if the country agent has never decided to Declare Trade War, then just say the agent totally wants to do Wait for Action. Vise versa for point 3).\n

In the details of the format, write it in this way (Suppose the country agent is economic one):\n

1) The economic country agent decides to declare trade war for 2 times and wait for action for 3 times.\n
2) Reasons for Declare trade war.\n
3) Reasons for Wait for action.\n
"""
)