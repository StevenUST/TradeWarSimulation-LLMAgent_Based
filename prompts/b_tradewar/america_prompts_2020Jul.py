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
            content="\n(1) GDP: ~$19.8T (annualized, post-crash) (2) GDP per capita: ~$60,000 \n(3) Trade Volume: 1. Exports: ~$2.1T (annualized, severely depressed) 2. Imports: ~$2.5T (annualized, weak recovery) (4) Trade Balance: -$400B (deficit) \n(5) Key Exports Sectors: Agricultural (rebounding), semiconductors, pharmaceuticals \n(6) Key Import Sectors: Medical supplies (ongoing demand), consumer electronics, home goods \n(7) Currency Strength: Strong reserve currency; volatile financial markets; inflation ~0.6% (low) \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: 25% on $250B goods, 7.5% on $120B goods remain 2. Non-tariff barriers: Aggressive scrutiny of foreign investments; 'reshoring' incentives announced.",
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
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: Moderate-High (crisis unity fading into election-year politicization) \n(3) Trade policy goals: 1. Enforce Large-scale purchase commitments agreement terms despite economic turmoil 2. Secure supply chains for critical goods 3. Use policy to incentivize domestic job return \n(4) International alliances: Significant tensions over pandemic response and trade; relations strained \n(5) Domestic lobby influence: Intense pressure from industries seeking permanent protectionism and those reliant on global supply chains.
                       \nSocial Dimensions: (1) Public opinion: Overwhelming focus on health and economic recovery; deep anxiety about the future \n(2) Unemployment rate: ~11.1% (improving from peak but historically catastrophic) \n(3) Standard of living: K-shaped recovery emerging; low-wage workers disproportionately affected.""",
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
            content="\n(1) Natural resources: Energy sector remains deeply depressed; agricultural exports recovering \n(2) Critical technologies: Biotech sector at forefront of vaccine race; semiconductor dominance seen as key national security issue \n(3) Supply chain complexity: Active, government-incentivized reshoring of medical and tech manufacturing; just-in-time model widely questioned.",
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
            content="\n(1) Top trading partners: 1. Imports: Diversifying away from single sources for critical goods 2. Exports: Agricultural markets slowly reopening; energy exports weak \n(2) Product dependencies: Strategic effort to reduce dependency on any single source for pharmaceuticals and tech components \n(3) Transport & logistics: Port activity recovering unevenly; air freight costs remain elevated.",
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
            content="\n(1) Tariff setting ability: High (existing tariffs maintained as leverage) \n(2) Subsidy mechanisms: Trillions in stimulus deployed; new federal incentives for domestic manufacturing \n(3) Sanction capabilities: Used selectively; new executive orders to combat perceived unfair trade practices.",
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
            content="\n(1) Past trade disputes: Large-scale purchase commitments deal compliance is a major bilateral sticking point due to economic collapse \n(2) Existing Trade Agreements: All agreements being re-evaluated through the lens of pandemic resilience and national security.",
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