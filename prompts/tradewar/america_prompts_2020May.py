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
            content="\n(1) GDP: Sharp contraction underway; Q2 forecast -30% to -40% (annualized) (2) GDP per capita: Falling rapidly \n(3) Trade Volume: 1. Exports: Collapsing (~$2.0T annualized) 2. Imports: Plummeting (~$2.4T annualized) (4) Trade Balance: -$400B (deficit narrowing due to import collapse) \n(5) Key Exports Sectors: Energy (prices crashed), aerospace (demand vanished), agricultural (logistics challenged) \n(6) Key Import Sectors: Medical supplies (surge demand), electronics, consumer goods \n(7) Currency Strength: Strong reserve currency status; extreme volatility; deflationary pressures emerging \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: high tariff on goods (some medical exemptions) 2. Non-tariff barriers: Intense focus on medical supply chain security; export controls on PPE.",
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
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: High (crisis mode) but increasingly polarized over response \n(3) Trade policy goals: 1. Onshore production of essential medical and pharmaceutical goods 2. Ensure large-scale purchase commitments under a recently signed bilateral trade agreement are fulfilled, even amid economic or political crises. 3. Prevent foreign acquisition of distressed assets \n(4) International alliances: Tensions over access to medical supplies; accusations of hoarding and export bans \n(5) Domestic lobby influence: Unprecedented pressure from all sectors for federal aid; "reshoring" lobby gaining significant traction.
                       \nSocial Dimensions: (1) Public opinion: Overwhelmed by health and unemployment crisis; trade policy a distant concern \n(2) Unemployment rate: ~14.7% (post-war record high) \n(3) Standard of living: Widespread economic pain; record numbers relying on food aid and unemployment benefits.""",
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
            content="\n(1) Natural resources: Energy sector in crisis with negative prices; strategic petroleum reserve nearing capacity \n(2) Critical technologies: Medical supply chain fragility exposed as a national security risk; biotech sector mobilized for vaccine development \n(3) Supply chain complexity: Globalized model under severe criticism; massive push for domestic production of essential goods.",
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
            content="\n(1) Top trading partners: 1. Imports: Scrambling for reliable medical supply sources 2. Exports: Energy market evaporated; agricultural exports face logistical hurdles \n(2) Product dependencies: Total dependence on imports for key PPE and pharmaceuticals deemed a critical vulnerability \n(3) Transport & logistics: Global air and sea freight networks severely disrupted; passenger airline belly cargo capacity gone.",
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
            content="\n(1) Tariff setting ability: High (used as leverage in medical supply negotiations) \n(2) Subsidy mechanisms: Multi-trillion dollar fiscal stimulus enacted; Fed programs backstopping corporate debt \n(3) Sanction capabilities: Secondary; new tools include invoking Defense Production Act to force domestic manufacturing.",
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
            content="\n(1) Past trade disputes: Large-scale purchase commitments deal implementation severely challenged by economic collapse \n(2) Existing Trade Agreements: All agreements stress-tested by pandemic; new focus on supply chain resilience over efficiency.",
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
            content="\n(1) Central Goal: Sustain commitments framework while addressing acute domestic disruptions. \n(2) Means: Maintain enforcement architecture; allow targeted deferrals; prioritize critical goods exemptions and facilitation.",
        ),
        NamedVariable(
            refname="trade_policy_political_driver",
            name="Overarching Political Driver",
            content="""Project competence in crisis management without abandoning strategic trade objectives.""",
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
            content="\n(1) Deploy support for workers and firms; stabilize critical supply chains. \n(2) Encourage retooling and onshoring for essential inputs.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Emergency relief increases fiscal pressures; rapid reshoring may face cost and capacity constraints.""",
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
            content="""\n1. (1) Maintain dialogue on critical goods trade lanes. \n (2) Press for transparency on commitments despite disruptions.\n2. (1) Continue regional rules implementation; adjust timelines collaboratively. \n (2) Guard against opportunistic circumvention.\n3. (1) Avoid escalations that could jeopardize medical and food supply; reserve enforcement actions for later phases.""",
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
            content="""(1) Deal-Making Faction: Favors flexibility to stabilize economy. (2) Structural/Hawkish Faction: Argues for accelerating strategic decoupling in critical sectors.""",
        ),
        NamedVariable(
            refname="strategic_ambiguity",
            name="Strategic Ambiguity",
            content="Narrative emphasizes both resilience and accountability, leaving room for future tightening.",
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
            content="\n(1) Expand strategic stockpiles and domestic capacity initiatives. \n(2) Prioritize supply-chain mapping in health, electronics, and logistics.",
        ),
        NamedVariable(
            refname="national_security_strategy",
            name="National Security as Strategy",
            content="Resilience agenda reframes industrial strategy as a security imperative.",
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
            content="\n(1) Emphasize protecting communities and rebuilding secure supply chains. \n(2) Reiterate that commitments remain enforceable post-crisis peak.",
        ),
        NamedVariable(
            refname="messaging_primacy",
            name="Primacy of Political Messaging",
            content="Link trade, jobs, and health security under a unified resilience theme.",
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
            content="Crisis persists; relief and resilience programs expand; enforcement timelines moderated but intact.",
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