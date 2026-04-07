from procoder import format_prompt
from procoder.prompt import NamedVariable, NamedBlock, Sequential, Collection, Block, sharp1_indexing

SITUATION_CONSULTANT = NamedVariable(
    refname="current_situation",
    name="Current Situation",
    content="""\n{situation}""",
)

CONSULTANT_SCORE_INTRO = NamedBlock(
    refname="consultant_score_intro",
    name="Consultant score introduction",
    content="""
    You will receive a action score in dict format which is calculated by consultant agent's action choice.\n
    The score of each action refers to the recommended willingness to select this option for you!!! The values are between 0 and 1 inclusively.\n
    You need to pay attention that if score of an action is larger than {threshold}, it means that this action is likely to be the action you need to choose.\n
    For the score of each action:\n
    {consultant_score}\n\n

    Also, please pay attention to the consultants' reasoning progress and your own reasoning to make your final decision.
    """,
)

SITUATION_COUNTRY = NamedVariable(
    refname="current_situation",
    name="Current Situation",
    content="""
    \n{situation}\n\n
    For the output from interpreter agents:\n\n
    {consultant_agents_response}
    \n\n\n
    """,
)

ACTION_PROMPT_COUNTRY = Sequential(
    """\nThere are six sub-steps to develop thought on actions:""",
    Sequential(
    NamedVariable(
        refname="note_for_doing_action",
        name="Note for doing action",
        content="""
This is the note for you to do any action:
(1) Each turn represents 2 months in real life
(2) Try to use sector clusters and categories rather than ultra-specific sectors. 
    For example, say “Country A imposes tariffs on consumer electronics,” or “on strategic raw materials,” rather than “on solar panels” or “on gas”.
"""),
    NamedVariable(
        refname="pre_turn_protocol", #用于America Agent，不要用于Consultant Agents
        name="PRE-TURN PROTOCOL",
        content="""
You need to use your country profile to understand your role in the simulation.
You need to use receive inputs from your economic advisor agents. They are the Economic Advisor, Political Social Advisor, Resource Technology Advisor, Trade Network Advisor,
Policy Advisor, and an advisor that considers hisotrical elements. These advisors will each give you a recommendation on the course of action you should take this turn based
on their respective perspectives. You are to formulate your final course of action based on your evaluation as a result of your advisors input, you are to see what
course of action would be the most benefitial to your country goals.

Before you make your final decision, you are required to perform the following analysis on the reasoning process of all advisors across all thinking turns:\n
1) Frequency & Vote Count: First, review the entire deliberation. Tally the total number of times each possible action was chosen or recommended by any advisor. This count represents the "vote count" or "selection frequency" for each action.\n
2) Identify Top Choice: Pay special attention to identify which single action received the most votes. Determine if there is a clear consensus or if multiple actions are similarly popular.\n
3) Score Difference: Calculate the numerical difference in vote counts between the top-ranked action and each of the other actions. This will highlight the margin of preference (the "score difference").\n
4) Final Ranking: Finally, produce a sorted ranking list of all actions based on their vote counts, from the highest (most frequently chosen) to the lowest (least frequently chosen).\n

Also, please pay more attention to the Political Social Advisor score since this advisor gives more important information than others.

"""),
    NamedVariable(
        refname="alliance_vetting",  #用于所有Agent，包括America及各Consultant Agents
        name="Alliance Vetting",
        content="""
You need to vet your alliance based on these steps:
(1) Identify core partners via Political:Alliances
(2) Verify volume thresholds via Trade Network:Top Partners, if these factors are given to you.
(3) Whether the country would pose threat to you based on {adversary_threat_scoring}
You may make these decisions based on your discretion
"""),
    NamedVariable(
        refname="adversary_threat_scoring", #用于所有Agent，包括America及各Consultant Agents
        name="Adversary Threat Scoring",
        content="""
Evaluate your potential adversary threat based on the following criteria:
(1) Whether the country is posing a threat to you economically, such as having the potential capabilities of overtaking you, if these factors are given to you.
(2) Whether are are political/social factors that may drive you to see a country as an adversary, such as growing negative attitudes toward the country (or countries that fit the description with the country), if these factors are given to you.
(3) Whether there are any major conflicts on the resource and technology aspect, such as the chances of being taken over in technology, or getting cutoff from technologies/critical resources as a result of bad relations, if these factors are given to you.
(4) Whether there are any trade network factors that may influence your decisions on how you view the target country, if these factors are given to you.
(5) Historical interactions you have had with the country, evaluate how this may impact your current decision, if these factors are given to you.
(6) Any other factors given to you think may be viable in this scenario.

        """),
    NamedVariable(
        refname="action_viability_checklist", #用于America及Policytools Agent
        name="Action Viability Checklist",
        content="""
Check the action viability by these three steps:
(1) Evaluate if your policy tools factor enable to take the action you intend to take.
(2) Evaluate whether your intended actions match with the accessment you have done on other countries based on {adversary_threat_scoring}.
(3) Evaluate your economic, political/social factors, resource technology factors, trade network factors, and historical factors. See if they support your intended actions.
(4) Any other elements you think may be viable in this scenario.
"""),
    NamedVariable(
        refname="conclusion", #用于所有Agent，包括America及各Consultant Agents
        name="Summarize Analysis on Situation",
        content="""
Based on your thoughts on {note_for_doing_action}, {pre_turn_protocol}, {alliance_vetting}, {adversary_threat_scoring}, and {action_viability_checklist}. Summarize your thought and think about what actions to perform in natural language text.
You receive information from {pre_turn_protocol}, and evaluate threat of other countries based on {adversary_threat_scoring}, and also evaluate your potential allies based on {alliance_vetting}.
Evaluate these information carefully and thoroughly, and check whether they are viable through {action_viability_checklist} and summarize these knowledge and provide your proposed action for the turn.
""")).set_sep("\n").set_indexing_method(sharp1_indexing),
)

ACTION_PROMPT_CONSULTANT = Sequential(
    """\nThere are six sub-steps to develop thought on actions:""",
    Sequential(
    NamedVariable(
        refname="note_for_doing_action",
        name="Note for doing action",
        content="""
This is the note for you to do any action:
(1) Each turn represents 2 months in real life
(2) Try to use sector clusters and categories rather than ultra-specific sectors. 
    For example, say “Country A imposes tariffs on consumer electronics,” or “on strategic raw materials,” rather than “on solar panels” or “on gas”.
"""),
    NamedVariable(
        refname="pre_turn_protocol_consultant", #用于Consultant Agents，不要用于America Agent
        name="PRE-TURN PROTOCOL",
        content="""
You are to remember that you are playing as one of the consultant agents of Country A in the simulation.
You need to make your recommendations to Country A based on the factor(s) of Country A given to you, you need to understand the factor(s) thoroughly.
You need to evaluate what actions you should recommend to Country A based on the goals of it given to you.
You are to formulate your recommended final course of action based on your evaluation as a result of the factor(s) given to you.
You will finally deliver your recommendations of course of action to Country A, based on the elements stated above.
"""),
    NamedVariable(
        refname="alliance_vetting",  #用于所有Agent，包括America及各Consultant Agents
        name="Alliance Vetting",
        content="""
You need to vet your alliance based on these steps:
(1) Identify core partners via Political:Alliances
(2) Verify volume thresholds via Trade Network:Top Partners, if these factors are given to you.
(3) Whether the country would pose threat to you based on {adversary_threat_scoring}
You may make these decisions based on your discretion
"""),
    NamedVariable(
        refname="adversary_threat_scoring", #用于所有Agent，包括America及各Consultant Agents
        name="Adversary Threat Scoring",
        content="""
Evaluate your potential adversary threat based on the following criteria:
(1) Whether the country is posing a threat to you economically, such as having the potential capabilities of overtaking you, if these factors are given to you.
(2) Whether are are political/social factors that may drive you to see a country as an adversary, such as growing negative attitudes toward the country (or countries that fit the description with the country), if these factors are given to you.
(3) Whether there are any major conflicts on the resource and technology aspect, such as the chances of being taken over in technology, or getting cutoff from technologies/critical resources as a result of bad relations, if these factors are given to you.
(4) Whether there are any trade network factors that may influence your decisions on how you view the target country, if these factors are given to you.
(5) Historical interactions you have had with the country, evaluate how this may impact your current decision, if these factors are given to you.
(6) Any other factors given to you think may be viable in this scenario.

        """),
    NamedVariable(
        refname="conclusion", #用于所有Agent，包括America及各Consultant Agents
        name="Summarize Analysis on Situation",
        content="""
Based on your thoughts on {note_for_doing_action}, {pre_turn_protocol_consultant}, {alliance_vetting}, and {adversary_threat_scoring}. Summarize your thought and think about what actions to perform in natural language text.
You receive information from {pre_turn_protocol_consultant}, and evaluate threat of other countries based on {adversary_threat_scoring}, and also evaluate your potential allies based on {alliance_vetting}.
Evaluate these information carefully and thoroughly. Then summarize these knowledge and provide your proposed action for the turn.
""")).set_sep("\n").set_indexing_method(sharp1_indexing),
)

ACTION_PROMPT_POLICYTOOLS = Sequential(
    """\nThere are six sub-steps to develop thought on actions:""",
    Sequential(
    NamedVariable(
        refname="note_for_doing_action",
        name="Note for doing action",
        content="""
This is the note for you to do any action:
(1) Each turn represents 2 months in real life
(2) Try to use sector clusters and categories rather than ultra-specific sectors. 
    For example, say “Country A imposes tariffs on consumer electronics,” or “on strategic raw materials,” rather than “on solar panels” or “on gas”.
"""),
    NamedVariable(
        refname="pre_turn_protocol_consultant", #用于Consultant Agents，不要用于America Agent
        name="PRE-TURN PROTOCOL",
        content="""
You are to remember that you are playing as one of the consultant agents of Country A in the simulation.
You need to make your recommendations to Country A based on the factor(s) of Country A given to you, you need to understand the factor(s) thoroughly.
You need to evaluate what actions you should recommend to Country A based on the goals of it given to you.
You are to formulate your recommended final course of action based on your evaluation as a result of the factor(s) given to you.
You will finally deliver your recommendations of course of action to Country A, based on the elements stated above.
"""),
    NamedVariable(
        refname="alliance_vetting",  #用于所有Agent，包括America及各Consultant Agents
        name="Alliance Vetting",
        content="""
You need to vet your alliance based on these steps:
(1) Identify core partners via Political:Alliances
(2) Verify volume thresholds via Trade Network:Top Partners, if these factors are given to you.
(3) Whether the country would pose threat to you based on {adversary_threat_scoring}
You may make these decisions based on your discretion
"""),
    NamedVariable(
        refname="adversary_threat_scoring", #用于所有Agent，包括America及各Consultant Agents
        name="Adversary Threat Scoring",
        content="""
Evaluate your potential adversary threat based on the following criteria:
(1) Whether the country is posing a threat to you economically, such as having the potential capabilities of overtaking you, if these factors are given to you.
(2) Whether are are political/social factors that may drive you to see a country as an adversary, such as growing negative attitudes toward the country (or countries that fit the description with the country), if these factors are given to you.
(3) Whether there are any major conflicts on the resource and technology aspect, such as the chances of being taken over in technology, or getting cutoff from technologies/critical resources as a result of bad relations, if these factors are given to you.
(4) Whether there are any trade network factors that may influence your decisions on how you view the target country, if these factors are given to you.
(5) Historical interactions you have had with the country, evaluate how this may impact your current decision, if these factors are given to you.
(6) Any other factors given to you think may be viable in this scenario.

        """),
    NamedVariable(
        refname="action_viability_checklist", #用于America及Policytools Agent
        name="Action Viability Checklist",
        content="""
Check the action viability by these three steps:
(1) Evaluate if your policy tools factor enable to take the action you intend to take.
(2) Evaluate whether your intended actions match with the accessment you have done on other countries based on {adversary_threat_scoring}.
(3) Evaluate your economic, political/social factors, resource technology factors, trade network factors, and historical factors. See if they support your intended actions.
(4) Any other elements you think may be viable in this scenario.
"""),
    NamedVariable(
        refname="conclusion", #用于所有Agent，包括America及各Consultant Agents
        name="Summarize Analysis on Situation",
        content="""
Based on your thoughts on {note_for_doing_action}, {pre_turn_protocol_consultant}, {alliance_vetting}, {adversary_threat_scoring}, and {action_viability_checklist}, depending on which one(s) are applicable. Summarize your thought and think about what actions to perform in natural language text.
You receive information from {pre_turn_protocol_consultant}, and evaluate threat of other countries based on {adversary_threat_scoring}, and also evaluate your potential allies based on {alliance_vetting}.
Evaluate these information carefully and thoroughly, and check whether they are viable through {action_viability_checklist} and summarize these knowledge and provide your proposed action for the turn.
""")).set_sep("\n").set_indexing_method(sharp1_indexing),
)

ACTION_INSTRUCTION = NamedBlock(
    refname="Action_Choosing_Instruction",
    name="Action Choosing Instructions",
    content=Block(
        """Your task is to evaluate in natural language the current {current_situation} and decide on the most beneficial yet secure course of action. \n
        You need to first develop your thoughts in natural language ({decision_thought}) step-by-step, then choose your action ({action_name}).\n
        For the final action list, generate a JSON file to present your final action list.\n
        For the output format, please output the content with the corresponding heading {decision_thought}, {action_name}!!!!!\n
        For example:\n\n

        Thought for Action:\n
        your contents\n
        The Actions to Perform:\n
        your contents\n
        """,
        Sequential(
            Collection(
                NamedVariable(
                    refname="decision_thought",
                    name="Thought for Action",
                    content="{first_action_instruction}"
                ),
                NamedVariable(
                    refname="action_name",
                    name="The Actions to Perform",
                    content="Choose action among {Wait_for_Action}, {Declare_Trade_War}. \n",
                ),
                # NamedVariable(
                #     refname="final_action",
                #     name="Present Final Action List in JSON format",
                #     content="""Present Only the Final Action Lists in JSON format with keys being Action Names and values being Corresponding Action Inputs.\n For example:
                #     \n{{{{"Wait_without_Action": "null"}}}}; {{{{"Declare_Trade_War": "null"}}}}""",
                # ),
            ).set_sep("\n\n"),
        )
    ).set_sep("\n\n"),
)