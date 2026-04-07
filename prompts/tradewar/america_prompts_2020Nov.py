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
            content="\n(1) GDP: ~$20.8T (annualized, recovering but slowing) (2) GDP per capita: ~$63,000 \n(3) Trade Volume: 1. Exports: ~$2.2T (annualized) 2. Imports: ~$2.7T (annualized) (4) Trade Balance: -$500B (deficit widening again with imports) \n(5) Key Exports Sectors: Agricultural (strong), semiconductors, pharmaceuticals \n(6) Key Import Sectors: Consumer goods (surge for holidays), electronics, medical supplies \n(7) Currency Strength: Strong reserve currency; equity markets at highs; inflation ~1.2% (low) \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: high tariff on goods 2. Non-tariff barriers: New executive orders banning investments in firms linked to rival military.",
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
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: Low (contested election result; transition of power not assured) \n(3) Trade policy goals: 1. Lock in policy achievements 2. Press for Large-scale purchase commitments deal compliance 3. Take hardline actions before potential transition \n(4) International alliances: Extreme uncertainty; partners unsure of future policy direction \n(5) Domestic lobby influence: Industries frozen by uncertainty; lobbying focused on potential new administration.
                       \nSocial Dimensions: (1) Public opinion: Nation deeply divided; massive protests over election and pandemic restrictions \n(2) Unemployment rate: ~6.9% (recovery stalling as virus surges) \n(3) Standard of living: Economic recovery highly uneven; threat of eviction crisis looming.""",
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
            content="\n(1) Natural resources: Energy sector still weak; agriculture a relative bright spot \n(2) Critical technologies: Vaccine development breakthroughs announced; tech sector facing increased scrutiny and proposed regulation \n(3) Supply chain complexity: Holiday season surge straining logistics; port congestion and shipping container shortages emerging.",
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
            content="\n(1) Top trading partners: 1. Imports: Surge in goods from manufacturing hubs for holiday season 2. Exports: Agricultural sales to partners meeting Large-scale purchase commitments deal targets are a key focus \n(2) Product dependencies: Logistics bottlenecks threatening just-in-time inventory for retailers \n(3) Transport & logistics: Critical shortages of shipping containers and port capacity; freight costs skyrocketing.",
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
            content="\n(1) Tariff setting ability: High (used to maintain maximum pressure) \n(2) Subsidy mechanisms: Fiscal stimulus talks stalled due to political paralysis \n(3) Sanction capabilities: Aggressive use of executive orders to implement new investment bans.",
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
            content="\n(1) Past trade disputes: Large-scale purchase commitments deal far behind purchase targets due to pandemic and political friction \n(2) Existing Trade Agreements: Future of trade policy entirely dependent on unresolved election outcome.",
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
            content="\n(1) Central Goal: Lock in enforcement architecture and resilience initiatives before policy transitions. \n(2) Means: Institutionalize monitoring, standards, and security measures; avoid large new tariff moves absent clear provocation.",
        ),
        NamedVariable(
            refname="trade_policy_political_driver",
            name="Overarching Political Driver",
            content="""Show continuity of purpose and durable policy structures that outlast short-term cycles.""",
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
            content="\n(1) Maintain support for exposed sectors; progress reshoring initiatives with incentives. \n(2) Encourage diversification and redundancy in critical supply chains.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Budget and capacity constraints challenge rapid implementation; businesses seek clarity on long-term tariff paths.""",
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
            content="""\n1. (1) Keep interim commitments on track; document compliance data. \n (2) Signal that future relief depends on sustained performance.\n2. (1) Embed regional rules into domestic practice; tighten enforcement against circumvention. \n (2) Explore plurilateral cooperation on standards.\n3. (1) Prefer stability over fresh escalation; retain legal readiness for targeted actions if necessary.""",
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
            content="""(1) Deal-Making Faction: Seeks to highlight stability and achieved wins. (2) Structural/Hawkish Faction: Focuses on entrenching controls and standards to prevent rollback.""",
        ),
        NamedVariable(
            refname="strategic_ambiguity",
            name="Strategic Ambiguity",
            content="Public calm paired with continued behind-the-scenes tightening in sensitive arenas preserves leverage for future phases.",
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
            content="\n(1) Institutionalize investment screening, export controls, and vendor restrictions. \n(2) Advance allied coordination on supply-chain security frameworks.",
        ),
        NamedVariable(
            refname="national_security_strategy",
            name="National Security as Strategy",
            content="Security architecture becomes a persistent pillar of economic statecraft alongside trade enforcement.",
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
            content="\n(1) Emphasize durable systems to protect jobs, technology, and essential supplies. \n(2) Present policy as tough, smart, and sustainable.",
        ),
        NamedVariable(
            refname="messaging_primacy",
            name="Primacy of Political Messaging",
            content="Reassure stakeholders that the trajectory is stable and strategically anchored.",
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
            content="Enforcement systems mature; selective security measures deepen; businesses plan around a steady but stringent policy environment.",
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