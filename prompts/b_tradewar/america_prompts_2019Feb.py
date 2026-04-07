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
You are to receive input from your advisors, who will give you a verdict based on their perspectives on what you should do in the current turn. You need to consider their inputs carefully, and do evaluation your self and make the final decision on what to do for the turn.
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
            content="\n(1) GDP: ~$20.7T (nominal) (2) GDP per capita: ~$63,000 \n(3) Trade Volume: 1. Exports: ~$2.53T 2. Imports: ~$3.05T (4) Trade Balance: -$520B (deficit) \n(5) Key Exports Sectors: Aerospace, agricultural commodities, machinery \n(6) Key Import Sectors: Consumer electronics, automotive components, industrial equipment \n(7) Currency Strength: Strong reserve currency; inflation ~1.8% \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: 25% on $200B industrial goods 2. Non-tariff barriers: Enhanced screening of technology investments",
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
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: Moderate (ongoing legislative negotiations) \n(3) Trade policy goals: 1. Secure concessions on market access 2. Address intellectual property concerns \n(4) International alliances: Trade negotiations active with multiple partners \n(5) Domestic lobby influence: Manufacturing sector advocating for protection; agricultural groups seeking relief.
                       \nSocial Dimensions: (1) Public opinion: Growing concern over consumer prices; agricultural communities reporting financial strain \n(2) Unemployment rate: ~3.9% \n(3) Standard of living: Consumer goods prices rising moderately.""",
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
            content="\n(1) Natural resources: Energy independent; major agricultural exporter \n(2) Critical technologies: Leading in semiconductor design; facing challenges in telecommunications equipment \n(3) Supply chain complexity: Manufacturing supply chains adjusting to new tariff landscape",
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
            content="\n(1) Top trading partners: 1. Imports: Key manufacturing hubs 2. Exports: Industrialized economies \n(2) Product dependencies: Electronics imports concentrated; agricultural exports facing market access challenges \n(3) Transport & logistics: Shipping volumes stable but routes shifting",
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
            content="\n(1) Tariff setting ability: High (executive authority maintained) \n(2) Subsidy mechanisms: $12B agricultural aid package in implementation phase \n(3) Sanction capabilities: Sector-specific measures under consideration",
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
            content="\n(1) Past trade disputes: Recent tariff implementations on industrial goods \n(2) Existing Trade Agreements: Renegotiations ongoing with multiple partners",
        ),
    )
)

# America_Goal_TradePolicies = NamedBlock(
#     refname="Trade_Policies_A",
#     name="Trade policies of Country A",
#     content=Collection(
#         NamedVariable(
#             refname="country_a_trade_policies",
#             name="Country A Trade Policies",
#             content="\n(1) Central Goal: Shrink the trade deficit, especially with certain major trading partners \n(2) Means: Use tariffs, renegotiate trade deals, and encourage domestic production to reduce import reliance",
#         ),
#     )
# )

# America_Goal_EconPolicies = NamedBlock(
#     refname="Econ_Policies_A",
#     name="Economic policies of Country A",
#     content=Collection(
#         NamedVariable(
#             refname="country_a_econ_policies",
#             name="Country A Econ Policies",
#             content="\n(1) Protect Domestic Industries: Support and revitalize key sectors (steel, aluminum, manufacturing, agriculture) perceived to be harmed by foreign competition or dumping.  \n(2) Bring back jobs: Boost domestic job creation by discouraging offshoring and incentivizing companies to manufacture domestically.",
#         ),
#     )
# )

# America_Goal_TradePartnerPolicies = NamedBlock(
#     refname="TradePartner_Policies_A",
#     name="TradePartner of Country A",
#     content=Collection(
#         NamedVariable(
#             refname="country_a_tradepartner_policies",
#             name="Country A TradePartner Policies",
#             content="""\n1. (1) Address Unfair Practices: Target intellectual property theft, forced technology transfer, and state subsidies by major trading partners. \n (2) Leverage Tariffs: Consider tariffs and other measures to pressure partners into fairer practices.
#                        \n2. (2) Regional Trade Agreements: Push for renegotiated deals more favorable to national interests, including stricter rules of origin and labor/environmental standards \n(2) Other Agreements: Revisit or withdraw from multilateral deals seen as unfavorable.
#                        \n3. (1) Tariffs and Safeguards: Willingness to use safeguard, national security, and unfair trade practice measures to impose tariffs or quotas \n(2) Retaliation: Prepared to respond to partner retaliation with further measures if necessary.
#             """,
#         ),
#     )
# )

# America_Goal_NationalSecurity = NamedBlock(
#     refname="National_Security_A",
#     name="National Security Goals of Country A",
#     content=Collection(
#         NamedVariable(
#             refname="country_a_national_security",
#             name="Country A National Security",
#             content="\n(1) Protect Critical Sectors: Justify trade actions on the grounds of national security, especially for steel and aluminum.",
#         ),
#     )
# )

# America_Goal_InternalDynamics = NamedBlock(
#     refname="Internal_Dynamics_A",
#     name="Internal Dynamics and Strategic Ambiguity",
#     content=Collection(
#         NamedVariable(
#             refname="internal_factions",
#             name="Competing Internal Factions",
#             content="""(1) Deal-Making Faction: Wants quick, high-visibility purchase commitments to claim progress. (2) Structural/Hawkish Faction: Prioritizes systemic reforms on subsidies and technology rules; skeptical of cosmetic concessions.""",
#         ),
#         NamedVariable(
#             refname="strategic_ambiguity",
#             name="Strategic Ambiguity",
#             content="Maintain dual track of negotiation and looming enforcement to keep leverage and maximize counterpart uncertainty.",
#         ),
#     )
# )

# America_Goal_DomesticPolitical_Messaging = NamedBlock(
#     refname="DomesticPolitical_Messaging_A",
#     name="Domestic Political Messaging of Country A",
#     content=Collection(
#         NamedVariable(
#             refname="country_a_political_messaging",
#             name="Country A Domestic Political Messaging",
#             content="\n(1) Public support: Emphasize job creation, fairness, and national strength in trade policy \n(2) Political Messaging: Frame trade actions as necessary to protect our country's interests and workers, appealing to both economic and patriotic sentiments.",
#         ),
#     )
# )

America_Goal_TradePolicies = NamedBlock(
    refname="Trade_Policies_A",
    name="Trade policies of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_trade_policies",
            name="Country A Trade Policies",
            content="\n(1) Central Goal: Pause escalation to test partner willingness for structural concessions. \n(2) Means: Set negotiation deadlines; defer certain tariff increases contingent on progress; prepare enforcement snapbacks.",
        ),
        NamedVariable(
            refname="trade_policy_political_driver",
            name="Overarching Political Driver",
            content="""Showcase statesmanship through talks without appearing weak; keep pressure instruments visible as backstop.""",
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
            content="\n(1) Support sentiment-sensitive sectors affected by uncertainty. \n(2) Encourage inventory normalization and supply diversification planning.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Negotiation pause aids markets but risks losing leverage; hawks argue for automatic escalators; industries fear cliff effects if talks fail.""",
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
            content="""\n1. (1) Seek verifiable commitments on IP, forced transfer, and purchases. \n (2) Tie deferral of escalations to measurable milestones.\n2. (1) Advance regional agreement implementation steps. \n (2) Explore mini-deals with allies on steel/aluminum exemptions.\n3. (1) Maintain readiness for immediate escalation if talks stall. \n (2) Prepare targeted relief for export sectors exposed to retaliation.""",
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
            content="""(1) Deal-Making Faction: Favors deferrals linked to large purchase pledges. (2) Structural/Hawkish Faction: Demands binding structural reform with verification and enforcement.""",
        ),
        NamedVariable(
            refname="strategic_ambiguity",
            name="Strategic Ambiguity",
            content="Deadlines are firm publicly, flexible privately; keeps pressure while allowing negotiation space.",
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
            content="\n(1) Integrate investment screening with export control updates; map choke points in advanced manufacturing nodes.",
        ),
        NamedVariable(
            refname="national_security_strategy",
            name="National Security as Strategy",
            content="Security instruments complement tariffs, providing leverage independent of trade talks.",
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
            content="\n(1) Present pause as responsible leadership creating a chance for a fair deal. \n(2) Reassure that enforcement tools remain ready.",
        ),
        NamedVariable(
            refname="messaging_primacy",
            name="Primacy of Political Messaging",
            content="Calibrate tone to calm markets without diluting deterrence.",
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
            content="In the past 30 year, your country has develped a global trading system which is centered at yourself. Many countries provide goods and products to your country with a relatively low price compared to \
                your local company.\
                Your country saved a lot of money by moving the factories to those countries with lower human resources cost.",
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