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
            content="\n(1) GDP: ~$21.0T (nominal) (2) GDP per capita: ~$63,800 \n(3) Trade Volume: 1. Exports: ~$2.48T 2. Imports: ~$3.05T (4) Trade Balance: -$570B (deficit) \n(5) Key Exports Sectors: Aerospace, agricultural products, energy \n(6) Key Import Sectors: Consumer electronics, automotive parts, industrial equipment \n(7) Currency Strength: Strong reserve currency; inflation ~2.3% \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: high tariffs on goods, new tariffs threatened on additional goods 2. Non-tariff barriers: Export controls on technology products",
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
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: Moderate (trade tensions creating legislative pressure) \n(3) Trade policy goals: 1. Secure comprehensive agreement 2. Address structural trade issues 3. Maintain negotiation leverage \n(4) International alliances: Relationships strained; retaliatory measures implemented by partners \n(5) Domestic lobby influence: Agriculture sector demanding relief; manufacturers facing input cost increases.
                       \nSocial Dimensions: (1) Public opinion: Growing concern over economic impacts; rural communities particularly affected \n(2) Unemployment rate: ~3.6% \n(3) Standard of living: Consumer prices rising; uncertainty affecting business investment""",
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
            content="\n(1) Natural resources: Energy exports growing; agricultural markets facing continued challenges \n(2) Critical technologies: Advanced technology sector facing export restrictions; R&D investments continuing \n(3) Supply chain complexity: Significant disruption in manufacturing supply chains; inventory building occurring",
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
            content="\n(1) Top trading partners: 1. Imports: Diversification efforts ongoing 2. Exports: Markets facing new trade barriers \n(2) Product dependencies: Technology supply chain vulnerabilities; agricultural export markets shrinking \n(3) Transport & logistics: Trade volatility affecting shipping patterns; inventory costs rising",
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
            content="\n(1) Tariff setting ability: High (additional tariff threats as negotiation tool) \n(2) Subsidy mechanisms: Expanded agricultural aid packages under consideration \n(3) Sanction capabilities: Technology export controls implemented",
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
            content="\n(1) Past trade disputes: Negotiation breakdown followed by renewed tariff threats \n(2) Existing Trade Agreements: Some negotiations paused; others continuing under tension",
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
            content="\n(1) Central Goal: Enforce interim understandings with credible deadlines; escalate if progress stalls. \n(2) Means: Announce clear benchmarks; expand tariff coverage or rates upon slippage; keep limited off-ramps conditioned on verification.",
        ),
        NamedVariable(
            refname="trade_policy_political_driver",
            name="Overarching Political Driver",
            content="""Reinforce credibility of prior pressure strategy by showing consequences for missed milestones while preserving a path to agreement.""",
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
            content="\n(1) Prepare targeted support for sectors facing renewed tariff exposure and retaliation. \n(2) Encourage supply-chain diversification and contingency planning to reduce vulnerability.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Escalation reinforces leverage but risks higher consumer prices and volatility; relief measures can cushion but add fiscal and administrative complexity.""",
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
            content="""\n1. (1) Link tariff relief to verifiable steps on IP, market access, and purchases. \n (2) Publicize enforcement ladders and timelines.\n2. (1) Advance domestic implementation of regional rules and origin enforcement. \n (2) Coordinate with like-minded partners to limit transshipment and circumvention.\n3. (1) Prepare calibrated counter-retaliation and sectoral assistance; maintain diplomatic channels to manage escalation risks.""",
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
            content="""(1) Deal-Making Faction: Supports deadline extensions to land a framework deal. (2) Structural/Hawkish Faction: Favors immediate broadened coverage to prevent backsliding and signal resolve.""",
        ),
        NamedVariable(
            refname="strategic_ambiguity",
            name="Strategic Ambiguity",
            content="Publicly firm deadlines with private flexibility maintain pressure while preserving space for last-minute concessions.",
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
            content="\n(1) Expand entity listings and procurement guardrails in sensitive tech and telecom. \n(2) Tighten licensing to reduce leakage through third jurisdictions.",
        ),
        NamedVariable(
            refname="national_security_strategy",
            name="National Security as Strategy",
            content="Security tools operate alongside tariffs, reinforcing leverage independent of commercial negotiations.",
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
            content="\n(1) Communicate that accountability is non-negotiable and timelines matter. \n(2) Highlight support for affected workers and firms as evidence of responsible stewardship.",
        ),
        NamedVariable(
            refname="messaging_primacy",
            name="Primacy of Political Messaging",
            content="Frame firmness as necessary to secure lasting reforms while caring for domestic stakeholders.",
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
            content="Negotiations encounter friction on verification; tariff parameters are adjusted; companies reassess exposure and accelerate diversification strategies.",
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
    # And you are to evaluate whether your decisions allign with the overall goals of Country A: {Trade_Policies_A}, {Econ_Policies_A}, {TradePartner_Policies_A}, {National_Security_A}, {DomesticPolitical_Messaging_A}, {Situation_A}.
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