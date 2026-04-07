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
            content="\n(1) GDP: ~$21.0T (nominal) (2) GDP per capita: ~$63,800 \n(3) Trade Volume: 1. Exports: ~$2.48T 2. Imports: ~$3.05T (4) Trade Balance: -$570B (deficit) \n(5) Key Exports Sectors: Aerospace, agricultural products, energy \n(6) Key Import Sectors: Consumer electronics, automotive parts, industrial equipment \n(7) Currency Strength: Strong reserve currency; inflation ~2.3% \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: 25% on $200B goods, new tariffs threatened on additional $300B 2. Non-tariff barriers: Export controls on technology products",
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