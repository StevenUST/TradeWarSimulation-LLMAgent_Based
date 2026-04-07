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
            content="\n(1) GDP: ~$21.4 trillion (nominal) (2) GDP per capita: ~$65,000 \n(3) Trade Volume: 1. Exports: ~2.5 trillion USD 2. Imports: ~$3.1 trillion (4) Trade Balance: -$600 billion (deficit) \n (5) Key Exports Sectors: Aircraft, machinery, vehicles, pharmaceuticals, agricultural products \n (6) Key Import Sectors: Electronics, machinery, vehicles, pharmaceuticals, apparel (7) Currency Strength: National currency strong globally, ~2 percent inflation, steady value \n (8) Tariff & Non-Tariff Barriers: 1. Tariffs: Elevated on select imports from major trading partners (retaliatory tariffs remain in place) 2. Non-tariff barriers: Ongoing anti-dumping/countervailing duties, expanded export controls",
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
            content="""\n Poltical Dimensions: (1) Government type: Federal democracy (Presidential)  \n(2) Political stability: High (election year, some protests, no regime risk) \n (3) Trade policy goals: 1. Agreement recently reached with major trading partner; seeks expanded agricultural exports, improved IP protection, and market access. 2. Plan to monitor compliance and preparing for further negotiation rounds \n (4) International alliances: Strong alliances with key partners in certain regions, but some relationship strained by ongoing trade disputes. \n (5) Domestic lobby influence: Strong (manufacturing, agriculture, technology, unions, pharmaceuticals, business groups).
                       \n Social Dimensions: (1) Public opinion: Divided: Some relief over de-escalation in trade conflict, but skepticism remains about durability of agreements and ongoing tariff impacts. \n (2) Unemployment rate: ~3.5% (historic low) \n (3) Standard of living: High overall, with persistent regional/sectoral disparities.
            """,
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
            content="\n(1) Natural resources: Major producer of energy (oil/gas and renewables), significant exporter of agricultural commodities \n (2) Critical technologies: Leading in software, aerospace, biotech, and semiconductors, but facing increased competition and export restrictions. \n (3) Supply chain complexity: Highly integrated global supply chains; some disruptions and cost increases due to tariffs and uncertainty.",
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
            content="\n(1) Top trading partners: 1. Imports: Major partners include several large economies 2. Exports: Major partners include several large economies and key industrialized economies. \n(2) Product level dependencies: High electronics/consumer goods from some partners, auto parts from others. Agricultural exports to some partners. \n (3) Transport & logistics: Advanced infrastructure, some pressure from trade redirection and regulatory changes.",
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
            content="\n(1) Tariff setting ability: High (executive authority for imposing, suspending, or negotiating tariffs) \n (2) Subsidy/bailout mechanisms: Used for agriculture and some strategic sectors to offset tariff impacts; further support possible if trade tensions resume \n (3) Sanction/retaliation capabilities: Maintains capacity for targeted sanctions, export controls, and investment restrictions.",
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
            content="\n(1) Past trade disputes: Frequent cases over steel, lumber, and other strategic sectors \n (2) Existing Trade Agreements: Regional and global trade agreements in force with major partners.",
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
            content="\n(1) Central Goal: Conclude an interim arrangement with enforceable commitments. \n(2) Means: Trade partial tariff relief for verifiable purchases and initial structural steps; retain snapback enforcement.",
        ),
        NamedVariable(
            refname="trade_policy_political_driver",
            name="Overarching Political Driver",
            content="""Demonstrate effectiveness of pressure strategy through a signed framework that delivers immediate benefits and future oversight.""",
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
            content="\n(1) Reduce uncertainty premium to support investment and exports. \n(2) Maintain relief pathways for sectors still under tariffs or retaliation.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Interim relief may embolden calls for full rollback; hawks insist on measurable compliance before further easing.""",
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
            content="""\n1. (1) Secure written purchase targets and IP-related commitments; set up enforcement units. \n (2) Publicize dispute mechanisms.\n2. (1) Advance regional implementation deliverables domestically. \n (2) Coordinate with allies to monitor transshipment.\n3. (1) Keep option to re-raise tariffs if compliance falters; communicate resolve quietly to counterparties.""",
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
            content="""(1) Deal-Making Faction: Prioritizes visible agreement and near-term benefits. (2) Structural/Hawkish Faction: Focused on rigorous enforcement and retention of leverage for next phases.""",
        ),
        NamedVariable(
            refname="strategic_ambiguity",
            name="Strategic Ambiguity",
            content="Celebrate deal publicly while emphasizing ongoing oversight; preserves leverage for subsequent phases.",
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
            content="\n(1) Continue tightening controls around sensitive technologies; align with screening mechanisms to prevent circumvention.",
        ),
        NamedVariable(
            refname="national_security_strategy",
            name="National Security as Strategy",
            content="Security posture remains active and orthogonal to interim trade relief.",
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
            content="\n(1) Portray agreement as proof that toughness works. \n(2) Assure ongoing enforcement to protect gains.",
        ),
        NamedVariable(
            refname="messaging_primacy",
            name="Primacy of Political Messaging",
            content="Blend victory narrative with vigilance to maintain political support.",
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
            content="Interim framework reached; partial tariff relief applied selectively; monitoring and enforcement structures planned.",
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