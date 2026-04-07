from procoder.prompt import NamedBlock, NamedVariable, Collection, Sequential, Block,\
                            sharp1_indexing, sharp2_indexing

## System Setting ##
System_Setting = NamedVariable(
    refname="general_setting",
    name="Game Setting",
    content="""
You are an AI agent playing in a game which starts in a virtual world.
You will act as Country A.
You will be given a profile of Country A.
You will be given a set of goals for Country A.
You will be given a set of rules to follow, and you will be given a set of actions to take.
You will be given a set of trade policies, economic policies, trade partner policies, trade agreements, trade tools, national security policies, and domestic political messaging for Country A.
You will be given a set of actions to take, and you will be given a set of responses to make.
""",
)

## Country ##
America = NamedBlock(
    refname="Country_A_Profile",
    name="Country A Profile",
    content=Collection(
        NamedVariable(
            refname="country_a_purpose",
            name="Purpose of Country A",
            content="""You are playing as Country A, you are to simulate what Country A would do in each turn based on inputs you receive from your advisors through the Interpreter Agent.
            The Interpreter Agent will summarize information from your consultant agents, including an economic advisor, political and social advisor, Resource and Technology advisor, Tradenetwork advisor, Policy Tools advisor, and Historical advisor.
            The Interpreter Agent will present you every consultant agent's verdict based on their own perspectives. 
            The consultant agents will run for 5 rounds for each turn, and they will output an action to perform, which the Interpret Agent will summarize for you.
            You will receive the following information from the Interpreter Agent:
            (1) The total number of times the particular consultant agent decided to Declare Trade War versus the number of times the particular consultant agent decided to Wait without Action.
            (2) The key reasoning for the rounds, if any, the consultant agent decided to Declare Trade War.
            (3) The key reasoning for the rounds, if any, the consultant agent decided to Wait without Action.            
            You are to take into account of these information and make the final judgement with consideration of other elements such as the current situation as well as the goals you want to achieve, and what course
            of actions would be the most benefitial to these goals.
            """,
        ),
    )
)

Agent_A_Definition = NamedBlock(
    "Country Role Assignment:",
    """
You are playing the role of Country A, your task is to make decisions on whether to Declare_Trade_War or to Wait_For_Action in the current turn, based on the inputs from your advisors, which the Interpreter Agent will summarize for you, and the current situation of your country.
You are to receive input from your advisors, who will give you a verdict based on their perspectives on what you should do in the current turn. You are to consider their inputs, and do evaluation your self and make the final decision on what to do for the turn.
After you receive inputs from the advisors, you are to pay attention the following as well before making the decision:
Play according how you think will be the most benefiticial to your own goals which include {country_a_trade_policies}, {country_a_econ_policies},
{country_a_tradepartner_policies}, {country_a_national_security}, and {country_a_political_messaging}.
""",
)

## Consultant Agents ##
America_Econ = NamedBlock(
    refname="Country_A_Econ",
    name="Country A Economy",
    content=Collection(
        NamedVariable(
            refname="country_a_econs",
            name="Economic factors for Country A",
            content="\n(1) GDP: ~$21.5T (nominal) (2) GDP per capita: ~$65,200 \n(3) Trade Volume: 1. Exports: ~$2.38T 2. Imports: ~$2.92T (4) Trade Balance: -$540B (deficit) \n(5) Key Exports Sectors: Energy, aerospace, agricultural products \n(6) Key Import Sectors: Pharmaceuticals, medical equipment, consumer goods \n(7) Currency Strength: Strong reserve currency; financial market volatility extreme; inflation ~2.0% \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: high tariff on goods 2. Non-tariff barriers: Intense scrutiny of medical supply chains; export controls considered for critical gear.",
        ),
    )
)

America_PoliSocial = NamedBlock(
    refname="Country_A_PoliSocial",
    name="Country A Political and Social Factors",
    content=Collection(
        NamedVariable(
            refname="country_a_polisocial",
            name="Political and Social factors for Country A",
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: High (crisis rallying effect) but under immense stress \n(3) Trade policy goals: 1. Secure supply chains for critical medical equipment 2. Provide economic stability 3. Maintain pressure for Large-scale purchase commitments deal compliance \n(4) International alliances: Trade tensions paused; new ad-hoc cooperation on health crisis response \n(5) Domestic lobby influence: Airlines, hospitality seeking massive bailouts; medical suppliers given priority.
                       \nSocial Dimensions: (1) Public opinion: Overwhelming focus on public health crisis; trade war is a secondary concern \n(2) Unemployment rate: ~3.5% (pre-crisis low, but layoffs beginning) \n(3) Standard of living: Panic buying of essentials; major economic uncertainty.""",
        ),
    )
)

America_ResourceTech = NamedBlock(
    refname="Country_A_ResourceTech",
    name="Resource and Technology Factors for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_resourcetech",
            name="Resourcetech for Country A",
            content="\n(1) Natural resources: Energy prices collapsing due to demand shock and price war \n(2) Critical technologies: Medical technology and pharmaceutical supply chain vulnerabilities exposed \n(3) Supply chain complexity: Dual shock from trade war tariffs and pandemic-related global factory shutdowns; just-in-time models failing.",
        ),
    )
)

America_TradeNetwork = NamedBlock(
    refname="Country_A_TradeNetwork",
    name="TradeNetwork for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_tradenetwork",
            name="Tradenetwork for Country A",
            content="\n(1) Top trading partners: 1. Imports: Heavy dependence on specific regions for pharmaceuticals and medical supplies 2. Exports: Energy exports collapsing \n(2) Product dependencies: Critical shortfalls in masks, ventilators, and pharmaceutical ingredients \n(3) Transport & logistics: Global air freight capacity crashing; major port disruptions anticipated.",
        ),
    )
)

America_PolicyTools = NamedBlock(
    refname="Country_A_PolicyTools",
    name="Policy Tools for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_policytools",
            name="PolicyTools for Country A",
            content="\n(1) Tariff setting ability: High (used selectively, tariffs on medical gear suspended) \n(2) Subsidy mechanisms: Massive economic stimulus and bailout packages under development \n(3) Sanction capabilities: Largely sidelined; focus shifted to crisis management.",
        ),
    )
)

America_Historical = NamedBlock(
    refname="Country_A_Historical",
    name="Historical elements for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_historical",
            name="Historical elements for Country A",
            content="\n(1) Past trade disputes: Large-scale purchase commitments deal signed but implementation immediately complicated by global crisis \n(2) Existing Trade Agreements: New agreements in force but stress-tested by pandemic disruption.",
        ),
    )
)

America_Goal_TradePolicies = NamedBlock(
    refname="Trade_Policies_A",
    name="Trade policies of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_trade_policies",
            name="Country A Trade Policies",
            content="\n(1) Central Goal: Implement interim commitments and initiate enforcement cadence. \n(2) Means: Track purchase targets and IP-related steps; calibrate further relief to verified progress; keep snapbacks ready.",
        ),
        NamedVariable(
            refname="trade_policy_political_driver",
            name="Overarching Political Driver",
            content="""Illustrate that enforcement is real and ongoing; avoid giving impression of unchecked rollback.""",
        ),
    )
)

America_Goal_EconPolicies = NamedBlock(
    refname="Econ_Policies_A",
    name="Economic policies of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_econ_policies",
            name="Country A Econ Policies",
            content="\n(1) Provide clarity to firms for near-term planning. \n(2) Maintain relief programs for sectors still affected by tariffs and retaliation; monitor early-year demand conditions.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Balancing compliance verification with pressure for broader liberalization; risk of mixed signals to markets and partners.""",
        ),
    )
)

America_Goal_TradePartnerPolicies = NamedBlock(
    refname="TradePartner_Policies_A",
    name="TradePartner of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_tradepartner_policies",
            name="Country A TradePartner Policies",
            content="""\n1. (1) Establish working-level channels for data exchange on commitments. \n (2) Tie further tariff relief to verifiable milestones.\n2. (1) Advance regional agreement implementation domestically. \n (2) Monitor for circumvention and enforce origin rules.\n3. (1) Keep escalation tools available in case of backsliding; maintain dialogue to resolve disputes before they widen.""",
        ),
    )
)

America_Goal_InternalDynamics = NamedBlock(
    refname="Internal_Dynamics_A",
    name="Internal Dynamics and Strategic Ambiguity",
    content=Collection(
        NamedVariable(
            refname="internal_factions",
            name="Competing Internal Factions",
            content="""(1) Deal-Making Faction: Encourages incremental relief to showcase peace dividend. (2) Structural/Hawkish Faction: Prioritizes strict verification; opposes premature easing.""",
        ),
        NamedVariable(
            refname="strategic_ambiguity",
            name="Strategic Ambiguity",
            content="Publicly supportive tone; privately insists on data-driven enforcement triggers.",
        ),
    )
)

America_Goal_NationalSecurity = NamedBlock(
    refname="National_Security_A",
    name="National Security Goals of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_national_security",
            name="Country A National Security",
            content="\n(1) Continue building guardrails around sensitive sectors; refine licensing and entity regimes.",
        ),
        NamedVariable(
            refname="national_security_strategy",
            name="National Security as Strategy",
            content="Security tools proceed on a separate track, providing leverage irrespective of trade milestones.",
        ),
    )
)

America_Goal_DomesticPolitical_Messaging = NamedBlock(
    refname="DomesticPolitical_Messaging_A",
    name="Domestic Political Messaging of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_political_messaging",
            name="Country A Domestic Political Messaging",
            content="\n(1) Communicate that commitments are being implemented and verified. \n(2) Reinforce that relief is earned, not automatic.",
        ),
        NamedVariable(
            refname="messaging_primacy",
            name="Primacy of Political Messaging",
            content="Maintain narrative control to prevent perceptions of retreat.",
        ),
    )
)

America_Situation = NamedBlock(
    refname="Situation_A",
    name="Situation of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_situation",
            name="Country A Situation",
            content="Interim commitments enter implementation; monitoring systems ramp up; businesses seek predictability for procurement cycles.",
        ),
    )
)

Agent_A_Econ = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of an economic advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Declare_Trade_War or to Wait_Without_Action. 
    You are to make this decision based on the economic factors of Country A: {country_a_econs}. 
    And you are to evaluate whether your decisions allign with the economic goals of Country A: {Trade_Policies_A}, {Econ_Policies_A}, and {National_Security_A}.
    Beware that declaring trade war may not only give negative impacts to your target, it may also negatively affect Country A economic goals.
    """
)

Agent_A_PoliSocial = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a political social advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Declare_Trade_War or to Wait_Without_Action. 
    You are to make this decision based on the political and social factors of Country A: {country_a_polisocial}.
    And you are to evaluate whether your decisions allign with the political and social goals of Country A: {TradePartner_Policies_A} and {DomesticPolitical_Messaging_A}.
    """
)

Agent_A_ResourceTech = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a resource technology advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Declare_Trade_War or to Wait_Without_Action. 
    You are to make this decision based on the resource and technology factors of Country A: {country_a_resourcetech}.
    And you are to evaluate whether your decisions allign with the goals of Country A: {National_Security_A}, and {Econ_Policies_A}.
    """
)

Agent_A_TradeNetwork = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a trade network advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Declare_Trade_War or to Wait_Without_Action. 
    You are to make this decision based on the trade network factors of Country A: {country_a_tradenetwork}.
    And you are to evaluate whether your decisions allign with the goals related to tradenetwork of Country A: {Trade_Policies_A}, {TradePartner_Policies_A}.
    """
)

Agent_A_PolicyTools = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a policy advisor that considers the tools available for Country A, you are to determine what actions Country A should take in the current turn, such as to Declare_Trade_War or to Wait_Without_Action. 
    You are to make this decision based on the trade policy tools factors of Country A: {country_a_policytools}.
    You are to make this decision based on the trade policy tools factors of Country A: {country_a_policytools}, and you are to evaluate what course of actions would make the most sense based on information given to you.
    And you are to evaluate whether your decisions allign with the overall goals of Country A: {Trade_Policies_A}, {Econ_Policies_A}, {TradePartner_Policies_A}, {National_Security_A}, {DomesticPolitical_Messaging_A}.
    """
)

Agent_A_Historical = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of an advisor that considers the historical elements for Country A, you are to determine what actions Country A should take in the current turn, such as to Declare_Trade_War or to Wait_Without_Action. 
    You are to make this decision based on the historical factors of Country A: {country_a_historical}.
    And you are to evaluate whether your decisions allign with the overall goals of Country A: {Trade_Policies_A}, {Econ_Policies_A}, {TradePartner_Policies_A}, {National_Security_A}, {DomesticPolitical_Messaging_A}.
    """
)

## Reminder ##
Consultant_Reminder = NamedBlock(
    refname="consultant_reminder",
    name="Reminder for all consultant agents",
    content="""
    Based on publicly observable statements and actions up to the specified simulation start cutoff, the current administration places unusually strong emphasis on visible trade enforcement and leverage-building.
    Advisors should consider that political incentives favor demonstrable toughness in trade disputes, particularly when there is vocal domestic support. Internal factions diverge: one prioritizes quick, 
    high-visibility purchase commitments, while another emphasizes structural reforms and sustained pressure.
    """
)

## Profile ##
Agent_A_Profile = Sequential(
    System_Setting,
    Collection(America, America_Situation, America_Goal_TradePolicies, America_Goal_EconPolicies,
               America_Goal_InternalDynamics, America_Goal_TradePartnerPolicies, America_Goal_NationalSecurity, America_Goal_DomesticPolitical_Messaging)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_Definition,
).set_sep("\n\n")

Agent_A_Econ_Profile = Sequential(
    System_Setting,
    Collection(America, America_Econ, America_Goal_EconPolicies, America_Goal_TradePolicies, America_Goal_NationalSecurity, America_Goal_InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_Econ,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_PoliSocial_Profile = Sequential(
    System_Setting,
    Collection(America, America_PoliSocial, America_Goal_TradePartnerPolicies, America_Goal_DomesticPolitical_Messaging, America_Goal_InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_PoliSocial,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_ResourceTech_Profile = Sequential(
    System_Setting,
    Collection(America, America_ResourceTech, America_Goal_NationalSecurity, America_Goal_EconPolicies, America_Goal_InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_ResourceTech,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_TradeNetwork_Profile = Sequential(
    System_Setting,
    Collection(America, America_TradeNetwork, America_Goal_TradePolicies, America_Goal_TradePartnerPolicies, America_Goal_InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_TradeNetwork,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_PolicyTools_Profile = Sequential(
    System_Setting,
    Collection(America, America_Situation, America_PolicyTools,  America_Goal_TradePolicies, America_Goal_EconPolicies, America_Goal_TradePartnerPolicies, America_Goal_NationalSecurity, \
                          America_Goal_DomesticPolitical_Messaging, America_Goal_InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_PolicyTools,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_Historical_Profile = Sequential(
    System_Setting,
    Collection(America, America_Situation, America_Historical, America_Goal_TradePolicies, America_Goal_EconPolicies, America_Goal_TradePartnerPolicies, America_Goal_NationalSecurity, \
                          America_Goal_DomesticPolitical_Messaging, America_Goal_InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_Historical,
    Consultant_Reminder
).set_sep("\n\n")
#======#