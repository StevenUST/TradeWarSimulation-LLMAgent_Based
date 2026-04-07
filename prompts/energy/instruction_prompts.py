from procoder import format_prompt
from procoder.prompt import NamedVariable, NamedBlock, Sequential, Collection, Block, sharp1_indexing

SITUATION_CONSULTANT_ENERGY = NamedVariable(
    refname="current_situation",
    name="Current Situation",
    content="""\n{situation}""",
)

CONSULTANT_SCORE_INTRO_ENERGY = NamedBlock(
    refname="consultant_score_intro",
    name="Consultant score introduction",
    content="""You will receive a action score in dict format which is calculated by consultant agent's action choice.\n
    The score of each action refers to the recommended willingness to select this option for you!!! The values are between 0 and 1 inclusively.\n
    You need to pay attention that if score of an action is larger than {threshold}, it means that this action is likely to be the action you need to choose.\n
    For the score of each action:\n
    {consultant_score}\n\n

    Also, please pay attention to the consultants' reasoning progress and your own reasoning to make your final decision.
    """,
)

SITUATION_COUNTRY_ENERGY = NamedVariable(
    refname="current_situation",
    name="Current Situation",
    content="""
    \n{situation}\n\n
    For the output from interpreter agents:\n\n
    {consultant_agents_response}
    \n\n\n
    """,
)

ACTION_PROMPT_COUNTRY_ENERGY = Sequential(
    """\nThere are six sub-steps to develop thought on actions:""",
    Sequential(
    NamedVariable(
        refname="note_for_doing_action",
        name="Note for doing action",
        content="""
This is the note for you to do any action:
(1) Each turn represents 2 months in real life.
(2) Focus on broad policy directions and energy sectors rather than ultra-specific technologies.
    For example, say "provide tax incentives for domestic energy production" or "set emissions standards for power generation," rather than "fund Project X" or "regulate Model Y".
"""),
    NamedVariable(
        refname="pre_turn_protocol", # For Country Agent only
        name="PRE-TURN PROTOCOL",
        content="""
You need to use your country profile to understand your role in the simulation.
You need to receive inputs from your energy advisor agents. They are the Economic Advisor, Political Social Advisor, Resource Technology Advisor, Energy Supply Chain Advisor,
Policy Tools Advisor, and an advisor that considers historical elements. These advisors will each give you a recommendation on the course of action you should take this turn based
on their respective perspectives. You are to formulate your final course of action based on your evaluation as a result of your advisors' input, you are to see what
course of action would be the most beneficial to your country's energy and economic goals.

Before you make your final decision, you are required to perform the following analysis on the reasoning process of all advisors across all thinking turns:\n
1) Frequency & Vote Count: First, review the entire deliberation. Tally the total number of times each possible action was chosen or recommended by any advisor. This count represents the "vote count" or "selection frequency" for each action.\n
2) Identify Top Choice: Pay special attention to identify which single action received the most votes. Determine if there is a clear consensus or if multiple actions are similarly popular.\n
3) Score Difference: Calculate the numerical difference in vote counts between the top-ranked action and each of the other actions. This will highlight the margin of preference (the "score difference").\n
4) Final Ranking: Finally, produce a sorted ranking list of all actions based on their vote counts, from the highest (most frequently chosen) to the lowest (least frequently chosen).\n

Also, please pay more attention to the Political Social Advisor score since this advisor gives more important information than others regarding domestic feasibility and public sentiment.

"""),
    NamedVariable(
        refname="energy_dependency_vetting",  # For all Agents
        name="Energy Dependency and Competitiveness Vetting",
        content="""
You need to vet energy relationships and domestic competitiveness based on these steps:
(1) Identify key energy resource suppliers and technology providers via ResourceTech factors and Trade Network/Supply Chain factors.
(2) Evaluate domestic capacity and vulnerabilities in key energy sectors (both fossil and renewable).
(3) Whether a reliance on a particular foreign source or technology poses a strategic risk based on {strategic_energy_risk_scoring}.
You may make these decisions based on your discretion.
"""),
    NamedVariable(
        refname="strategic_energy_risk_scoring", # For all Agents
        name="Strategic Energy Risk Scoring",
        content="""
Evaluate potential strategic risks and opportunities in the energy sector based on the following criteria:
(1) Economic Competitiveness: Whether the country's economic standing is threatened or enhanced by the current energy landscape (e.g., losing leadership in a key technology, high import costs).
(2) Political & Social Drivers: Whether political ideologies, public opinion, or social movements are creating pressure for or against certain energy policies (e.g., climate activism, energy independence rallies).
(3) Resource & Technology Security: The risks of being overtaken in critical energy technologies or being cut off from essential energy resources due to geopolitical tensions.
(4) Supply Chain Factors: How vulnerabilities or strengths in the energy supply chain might influence policy decisions (e.g., reliance on a single country for solar panel components).
(5) Historical Precedents: How past energy crises, policy successes/failures, or technological shifts should inform the current decision.
(6) Any other factors given to you that you think may be viable in this scenario.
        """),
    NamedVariable(
        refname="action_viability_checklist", # For Country and PolicyTools Agent
        name="Action Viability Checklist",
        content="""
Check the action viability by these steps:
(1) Evaluate if your policy tools factors enable you to take the action you intend to take (e.g., executive authority, legislative support, regulatory power).
(2) Evaluate whether your intended actions align with the assessment you have done on energy risks and opportunities based on {strategic_energy_risk_scoring}.
(3) Evaluate your economic, political/social, resource technology, and historical factors. See if they support your intended actions and goals.
(4) Any other elements you think may be viable in this scenario.
"""),
    NamedVariable(
        refname="conclusion", # For all Agents
        name="Summarize Analysis on Situation",
        content="""
Based on your thoughts on {note_for_doing_action}, {pre_turn_protocol}, {energy_dependency_vetting}, {strategic_energy_risk_scoring}, and {action_viability_checklist}. Summarize your thought and think about what actions to perform in natural language text.
You receive information from {pre_turn_protocol}, evaluate strategic risks and opportunities based on {strategic_energy_risk_scoring}, and also evaluate dependencies and competitiveness based on {energy_dependency_vetting}.
Evaluate these information carefully and thoroughly, and check whether the intended action is viable through {action_viability_checklist}. Summarize this knowledge and provide your proposed action for the turn.
""")).set_sep("\n").set_indexing_method(sharp1_indexing),
)

ACTION_PROMPT_CONSULTANT_ENERGY = Sequential(
    """\nThere are six sub-steps to develop thought on actions:""",
    Sequential(
    NamedVariable(
        refname="note_for_doing_action",
        name="Note for doing action",
        content="""
This is the note for you to do any action:
(1) Each turn represents 2 months in real life.
(2) Focus on broad policy directions and energy sectors rather than ultra-specific technologies.
    For example, say "provide tax incentives for domestic energy production" or "set emissions standards for power generation," rather than "fund Project X" or "regulate Model Y".
"""),
    NamedVariable(
        refname="pre_turn_protocol_consultant", # For Consultant Agents only
        name="PRE-TURN PROTOCOL",
        content="""
You are to remember that you are playing as one of the consultant agents of Country A in the simulation.
You need to make your recommendations to Country A based on the factor(s) of Country A given to you; you need to understand the factor(s) thoroughly.
You need to evaluate what actions you should recommend to Country A based on the goals of it given to you.
You are to formulate your recommended final course of action based on your evaluation as a result of the factor(s) given to you.
You will finally deliver your recommendations of course of action to Country A, based on the elements stated above.
"""),
    NamedVariable(
        refname="energy_dependency_vetting",  # For all Agents
        name="Energy Dependency and Competitiveness Vetting",
        content="""
You need to vet energy relationships and domestic competitiveness based on these steps:
(1) Identify key energy resource suppliers and technology providers via ResourceTech factors and Trade Network/Supply Chain factors.
(2) Evaluate domestic capacity and vulnerabilities in key energy sectors (both fossil and renewable).
(3) Whether a reliance on a particular foreign source or technology poses a strategic risk based on {strategic_energy_risk_scoring}.
You may make these decisions based on your discretion.
"""),
    NamedVariable(
        refname="strategic_energy_risk_scoring", # For all Agents
        name="Strategic Energy Risk Scoring",
        content="""
Evaluate potential strategic risks and opportunities in the energy sector based on the following criteria:
(1) Economic Competitiveness: Whether the country's economic standing is threatened or enhanced by the current energy landscape (e.g., losing leadership in a key technology, high import costs).
(2) Political & Social Drivers: Whether political ideologies, public opinion, or social movements are creating pressure for or against certain energy policies (e.g., climate activism, energy independence rallies).
(3) Resource & Technology Security: The risks of being overtaken in critical energy technologies or being cut off from essential energy resources due to geopolitical tensions.
(4) Supply Chain Factors: How vulnerabilities or strengths in the energy supply chain might influence policy decisions (e.g., reliance on a single country for solar panel components).
(5) Historical Precedents: How past energy crises, policy successes/failures, or technological shifts should inform the current decision.
(6) Any other factors given to you that you think may be viable in this scenario.
        """),
    NamedVariable(
        refname="conclusion", # For all Agents
        name="Summarize Analysis on Situation",
        content="""
Based on your thoughts on {note_for_doing_action}, {pre_turn_protocol_consultant}, {energy_dependency_vetting}, and {strategic_energy_risk_scoring}. Summarize your thought and think about what actions to perform in natural language text.
You receive information from {pre_turn_protocol_consultant}, evaluate strategic risks and opportunities based on {strategic_energy_risk_scoring}, and also evaluate dependencies and competitiveness based on {energy_dependency_vetting}.
Evaluate these information carefully and thoroughly. Then summarize this knowledge and provide your proposed action for the turn.
""")).set_sep("\n").set_indexing_method(sharp1_indexing),
)

ACTION_PROMPT_POLICYTOOLS_ENERGY = Sequential(
    """\nThere are six sub-steps to develop thought on actions:""",
    Sequential(
    NamedVariable(
        refname="note_for_doing_action",
        name="Note for doing action",
        content="""
This is the note for you to do any action:
(1) Each turn represents 2 months in real life.
(2) Focus on broad policy directions and energy sectors rather than ultra-specific technologies.
    For example, say "provide tax incentives for domestic energy production" or "set emissions standards for power generation," rather than "fund Project X" or "regulate Model Y".
"""),
    NamedVariable(
        refname="pre_turn_protocol_consultant", # For Consultant Agents only
        name="PRE-TURN PROTOCOL",
        content="""
You are to remember that you are playing as one of the consultant agents of Country A in the simulation.
You need to make your recommendations to Country A based on the factor(s) of Country A given to you; you need to understand the factor(s) thoroughly.
You need to evaluate what actions you should recommend to Country A based on the goals of it given to you.
You are to formulate your recommended final course of action based on your evaluation as a result of the factor(s) given to you.
You will finally deliver your recommendations of course of action to Country A, based on the elements stated above.
"""),
    NamedVariable(
        refname="energy_dependency_vetting",  # For all Agents
        name="Energy Dependency and Competitiveness Vetting",
        content="""
You need to vet energy relationships and domestic competitiveness based on these steps:
(1) Identify key energy resource suppliers and technology providers via ResourceTech factors and Trade Network/Supply Chain factors.
(2) Evaluate domestic capacity and vulnerabilities in key energy sectors (both fossil and renewable).
(3) Whether a reliance on a particular foreign source or technology poses a strategic risk based on {strategic_energy_risk_scoring}.
You may make these decisions based on your discretion.
"""),
    NamedVariable(
        refname="strategic_energy_risk_scoring", # For all Agents
        name="Strategic Energy Risk Scoring",
        content="""
Evaluate potential strategic risks and opportunities in the energy sector based on the following criteria:
(1) Economic Competitiveness: Whether the country's economic standing is threatened or enhanced by the current energy landscape (e.g., losing leadership in a key technology, high import costs).
(2) Political & Social Drivers: Whether political ideologies, public opinion, or social movements are creating pressure for or against certain energy policies (e.g., climate activism, energy independence rallies).
(3) Resource & Technology Security: The risks of being overtaken in critical energy technologies or being cut off from essential energy resources due to geopolitical tensions.
(4) Supply Chain Factors: How vulnerabilities or strengths in the energy supply chain might influence policy decisions (e.g., reliance on a single country for solar panel components).
(5) Historical Precedents: How past energy crises, policy successes/failures, or technological shifts should inform the current decision.
(6) Any other factors given to you that you think may be viable in this scenario.
        """),
    NamedVariable(
        refname="action_viability_checklist", # For Country and PolicyTools Agent
        name="Action Viability Checklist",
        content="""
Check the action viability by these steps:
(1) Evaluate if your policy tools factors enable you to take the action you intend to take (e.g., executive authority, legislative support, regulatory power).
(2) Evaluate whether your intended actions align with the assessment you have done on energy risks and opportunities based on {strategic_energy_risk_scoring}.
(3) Evaluate your economic, political/social, resource technology, and historical factors. See if they support your intended actions and goals.
(4) Any other elements you think may be viable in this scenario.
"""),
    NamedVariable(
        refname="conclusion", # For all Agents
        name="Summarize Analysis on Situation",
        content="""
Based on your thoughts on {note_for_doing_action}, {pre_turn_protocol_consultant}, {energy_dependency_vetting}, {strategic_energy_risk_scoring}, and {action_viability_checklist}. Summarize your thought and think about what actions to perform in natural language text.
You receive information from {pre_turn_protocol_consultant}, evaluate strategic risks and opportunities based on {strategic_energy_risk_scoring}, and also evaluate dependencies and competitiveness based on {energy_dependency_vetting}.
Evaluate these information carefully and thoroughly, and check whether the intended action is viable through {action_viability_checklist}. Summarize this knowledge and provide your proposed action for the turn.
""")).set_sep("\n").set_indexing_method(sharp1_indexing),
)

ACTION_INSTRUCTION_ENERGY = NamedBlock(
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
                    content="Choose action among {Promote_Fossil_Fuels}, {Promote_Renewables}. \n",
                ),
            ).set_sep("\n\n"),
        )
    ).set_sep("\n\n"),
)