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

#======#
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

#======#
America_Econ = NamedBlock(
    refname="Country_A_Econ",
    name="Country A Economy",
    content=Collection(
        NamedVariable(
            refname="country_a_econs",
            name="Economic factors for Country A",
            content="\n(1) GDP: ~$20.2T (annualized, partial recovery) (2) GDP per capita: ~$61,500 \n(3) Trade Volume: 1. Exports: ~$2.15T (annualized, weak) 2. Imports: ~$2.6T (annualized, recovering faster) (4) Trade Balance: -$450B (deficit) \n(5) Key Exports Sectors: Agricultural (moderating), semiconductors, pharmaceuticals \n(6) Key Import Sectors: Consumer goods, home office equipment, electronics \n(7) Currency Strength: Strong reserve currency; financial markets volatile; inflation ~1.3% (subdued) \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: 25% on $250B goods, 7.5% on $120B goods remain in place 2. Non-tariff barriers: Increased scrutiny of tech platforms and data flows.",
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
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: Moderate (heightened pre-election tensions) \n(3) Trade policy goals: 1. Demonstrate enforcement of initial agreement 2. Frame trade policy as a key election issue 3. Counter 'unfair' practices \n(4) International alliances: Relationships strained; trade used as a focal point in election rhetoric \n(5) Domestic lobby influence: Manufacturing and agricultural sectors seeking continued protection; retailers warning of holiday season shortages.
                       \nSocial Dimensions: (1) Public opinion: Anxious and divided; economic concerns intertwined with health crisis \n(2) Unemployment rate: ~8.4% (improving gradually but unevenly) \n(3) Standard of living: K-shaped recovery becoming more pronounced; essential workers facing heightened risks.""",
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
            content="\n(1) Natural resources: Energy sector stabilizing at lower levels; agricultural exports meeting some initial deal targets \n(2) Critical technologies: Tech sector booming due to remote work; facing increased regulatory and geopolitical scrutiny \n(3) Supply chain complexity: Major disruptions from pandemic; restructuring towards regionalization and resilience.",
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
            content="\n(1) Top trading partners: 1. Imports: Diversifying away from single sources for critical goods 2. Exports: Agricultural markets recovering; energy exports weak \n(2) Product dependencies: Strategic effort to reduce dependency on any single source for pharmaceuticals and tech components \n(3) Transport & logistics: Global shipping networks recovering but facing imbalances; air freight capacity reduced.",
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
            content="\n(1) Tariff setting ability: High (existing tariffs maintained as leverage) \n(2) Subsidy mechanisms: Some stimulus deployed; discussions on additional aid stalled \n(3) Sanction capabilities: Used selectively; new executive orders to combat perceived unfair trade practices.",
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
            content="\n(1) Past trade disputes: First stage deal compliance ongoing but behind schedule due to economic conditions \n(2) Existing Trade Agreements: All agreements being re-evaluated through the lens of pandemic resilience and national security.",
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
            content="\n(1) Central Goal: Stabilize economic recovery while maintaining leverage, increasingly shifting to demonstrate tough trade achievements for domestic political reasons. \n(2) Means: Enforce existing trade agreement terms; use tariff threats cautiously initially, escalating to public pressure and threats of new punitive actions to secure concessions and rally political support.",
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
            content="\n(1) Crisis to Campaign: Transition from immediate crisis management and reshoring critical supply chains to touting job creation and blaming external factors for economic pain.  \n(2) Strategic Resilience: Accelerate reshoring of essential products through incentives, framing it as both an emergency response and a long-term national economic strategy.",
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
            content="""\n1. (1) Agreement Pressure: Intensity from private pressure for compliance to public naming/shaming for missed targets and threats of new tariffs. \n (2) Supply Chain Diversification: Actively seek alternative suppliers for essential goods to reduce strategic dependencies.
                       \n2. (1) Manage Alliances: Reassure traditional allies of commitment, later shifting to offering a contrast against multilateralism and promoting bilateral 'domestic-first' deals. \n(2) Technology Security: Confront strategic competitors on technology transfer and IP, escalating towards policies aimed at technological decoupling.
                       \n3. (1) Tariff Strategy: Maintain existing tariffs as leverage while avoiding new economic shocks; later signal readiness for new punitive actions for political leverage. \n(2) Retaliation: Remain prepared to respond to perceived opportunistic actions, with responses becoming more swift and public.
            """,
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
            content="\n(1) Expand Security Definition: Classify supply chain integrity for essential goods as paramount, later expanding to include decoupling critical technological and digital networks from strategic competitors. \n(2) Economic Defense: Prevent foreign acquisitions of distressed domestic critical assets.",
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
            content="\n(1) Public support: Evolve from 'protecting jobs during recovery' to messaging that recovery is 'powered by tough trade deals'. \n(2) Political Messaging: Shift from emphasizing strength in enforcement to framing the political choice as one between economic sovereignty and a return to 'failed globalist policies'.",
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

## Profile ##
Agent_A_Profile = Sequential(
    System_Setting,
    Collection(America_Situation, 
               America_Econ, America_PoliSocial, America_ResourceTech, America_TradeNetwork, America_PolicyTools, America_Historical,
               America_Goal_TradePolicies, America_Goal_EconPolicies,
               America_Goal_InternalDynamics, America_Goal_TradePartnerPolicies, America_Goal_NationalSecurity, America_Goal_DomesticPolitical_Messaging)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_Definition,
).set_sep("\n\n")
#======#