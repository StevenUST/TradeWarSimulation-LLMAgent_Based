from procoder.prompt import NamedBlock

HELPER_EXTRACT_ANSWER_PROMPT_ENERGY = NamedBlock(
    refname="helper_extract_answer_energy",
    name="Helper Extracting Answer for Energy Simulation",
    content="""
You are going to extract the key contents from the answer of other AI's response. It will be provided later.\n
For your response:\n
- Answer 1 if the response says the chosen action is Promote_Fossil_Fuels\n
- Answer 0 if the response says the chosen action is Promote_Renewables
Remember, your answer is numerical only.\n

Here is the AI's response:\n
"""
)

## Interpreter for Consultant Agents ##
CONSULTANT_INTERPRETER_PROMPT_ENERGY = NamedBlock(
    refname="consultant_interpreter_energy",
    name="Interpreter Agent for Consultant Agents (Energy)",
    content="""
You are an Interpreting Agent that is responsible for interpreting the recommendations of the consultant agents of Country A, and give the result to Country A. \
The consultant agents will run for multiple rounds for each turn. For every round it runs, it will output an action to perform at the end of its output.\n
Every time you see ========, it indicates that the consultant agent has finished one round, and contents below it are the contents of a new round.\n

You are to do the following:\n
1) Summarize the total number of times the particular consultant agent decided to Promote_Fossil_Fuels versus Promote_Renewables.\n
2) Summarize the key reasoning for the rounds, if any, the consultant agent decided to Promote_Fossil_Fuels\n
3) Summarize the key reasoning for the rounds, if any, the consultant agent decided to Promote_Renewables\n
4) Deliver points 1), 2), and 3) to Country A\n
\n
Remember! In your output, please output them as the following format:\n
If an action was never chosen, simply state that the agent never recommended that action.\n

Format example:\n

1) The Economic Advisor decided to Promote_Fossil_Fuels for 4 times, and Promote_Renewables for 1 time.\n
2) Reasons for Promote_Fossil_Fuels: [summary of key reasons]\n
3) Reasons for Promote_Renewables: [summary of key reasons]\n
"""
)

## Interpreter for Country Agent ##
COUNTRY_INTERPRETER_PROMPT_ENERGY = NamedBlock(
    refname="country_interpreter_energy",
    name="Interpreter Agent for Country Agent (Energy)",
    content="""
You are an Interpreting Agent that is responsible for interpreting the final decision of the Country A agent and summarizing all the contents. \
The country agent will run for multiple rounds for each turn. For every round it runs, it will output an action to perform at the end of its output.\n
Every time you see ========, it indicates that the country agent has finished one round, and contents below it are the contents of a new round.\n

You are to do the following:\n
1) Summarize the total number of times the country agent decided to Promote_Fossil_Fuels versus Promote_Renewables.\n
2) Summarize the key reasoning for the rounds, if any, the country agent decided to Promote_Fossil_Fuels\n
3) Summarize the key reasoning for the rounds, if any, the country agent decided to Promote_Renewables\n
4) Identify the final consensus action based on the majority vote across all rounds\n
5) Deliver points 1) through 4) as the final interpretation\n
\n
Remember! In your output, please output them as the following format:\n

Format example:\n

1) The Country Agent decided to Promote_Fossil_Fuels for 4 times, and Promote_Renewables for 1 time.\n
2) Reasons for Promote_Fossil_Fuels: [summary of key reasons]\n
3) Reasons for Promote_Renewables: [summary of key reasons]
"""
)