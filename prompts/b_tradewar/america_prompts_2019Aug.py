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
            content="\n(1) GDP: ~$21.1T (nominal) (2) GDP per capita: ~$64,100 \n(3) Trade Volume: 1. Exports: ~$2.45T 2. Imports: ~$3.00T (4) Trade Balance: -$550B (deficit) \n(5) Key Exports Sectors: Aerospace, agricultural products, energy \n(6) Key Import Sectors: Consumer electronics, automotive parts, industrial equipment \n(7) Currency Strength: Strong reserve currency; inflation ~2.2% \n(8) Tariff & Non-Tariff Barriers: 1. Tariffs: 25% on $250B goods; additional tariffs paused 2. Non-tariff barriers: Technology export controls remain in place, some licensing exceptions granted.",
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
            content="""\nPolitical Dimensions: (1) Government type: Federal democracy (Presidential) \n(2) Political stability: Moderate (fragile truce in place) \n(3) Trade policy goals: 1. Secure enforceable agreement 2. Resolve structural issues 3. Increase agricultural purchases by partners \n(4) International alliances: In a period of negotiation; retaliatory tariffs paused but not removed \n(5) Domestic lobby influence: Agriculture sector awaiting deal benefits; manufacturers cautious about prolonged uncertainty.
                       \nSocial Dimensions: (1) Public opinion: Cautious hope for a deal; skepticism about negotiation durability \n(2) Unemployment rate: ~3.7% \n(3) Standard of living: Consumer prices elevated; business investment softening due to uncertainty.""",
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
            content="\n(1) Natural resources: Energy exports strong; agricultural sector awaiting market reopening \n(2) Critical technologies: Partial relief for technology sector with limited licensing exceptions; core restrictions remain \n(3) Supply chain complexity: Uncertainty preventing long-term investment; supply chains remain in a state of flux.",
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
            content="\n(1) Top trading partners: 1. Imports: Sourcing diversification continues 2. Exports: Awaiting removal of retaliatory barriers \n(2) Product dependencies: Technology sector navigating new licensing rules; agricultural exports poised for recovery if deal finalized \n(3) Transport & logistics: Trade flows stabilized but at a lower level; waiting for signs of a lasting agreement.",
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
            content="\n(1) Tariff setting ability: High (pause used as incentive for negotiations) \n(2) Subsidy mechanisms: Additional agricultural aid prepared if negotiations fail \n(3) Sanction capabilities: Technology restrictions remain a key leverage point.",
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
            content="\n(1) Past trade disputes: Tariff escalations paused following high-level summit \n(2) Existing Trade Agreements: Negotiations resumed with a stated goal of finalizing a deal.",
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
            content="\n(1) Central Goal: Shrink the trade deficit, especially with certain major trading partners \n(2) Means: Use tariffs, renegotiate trade deals, and encourage domestic production to reduce import reliance",
        ),
        # 新增：明确政治优先级
        NamedVariable(
            refname="trade_policy_political_driver",
            name="Overarching Political Driver",
            content="""Primary objective is to fulfill campaign promises and consolidate political support from key constituencies (e.g., manufacturing, agricultural sectors). Policy success is measured as much by public perception and political victory as by economic metrics.""",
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
            content="\n(1) Protect Domestic Industries: Support and revitalize key sectors (e.g., metals, manufacturing, agriculture) perceived to be harmed by foreign competition or dumping.  \n(2) Bring back jobs: Boost domestic job creation by discouraging offshoring and incentivizing companies to manufacture domestically.",
        ),
        # 新增：指出内在矛盾
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Inherent conflict between protecting upstream producers (e.g., metals) and harming downstream industries (e.g., automotive) that rely on imported inputs. Policy reflects a constant balancing act between these competing domestic interests.""",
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
            content="""\n1. (1) Address Unfair Practices: Target intellectual property theft, forced technology transfer, and state subsidies by major trading partners. \n (2) Leverage Tariffs: Consider tariffs and other measures to pressure partners into fairer practices.
                       \n2. (2) Regional Trade Agreements: Push for renegotiated deals more favorable to national interests, including stricter rules of origin and standards \n(2) Other Agreements: Revisit or withdraw from multilateral deals seen as unfavorable.
                       \n3. (1) Tariffs and Safeguards: Willingness to use safeguard, national security, and unfair trade practice measures to impose tariffs or quotas \n(2) Retaliation: Prepared to respond to partner retaliation with further measures if necessary.
            """,
        ),
    )
)

# 新增一个至关重要的Block：描述内部派系分歧和战略模糊
America_Goal_InternalDynamics = NamedBlock(
    refname="Internal_Dynamics_A",
    name="Internal Dynamics and Strategic Ambiguity",
    content=Collection(
        NamedVariable(
            refname="internal_factions",
            name="Competing Internal Factions",
            content="""
            (1) **Deal-Making Faction**: Prioritizes short-term, measurable wins (e.g., large purchase agreements for commodities) to demonstrate immediate success. Focuses on reducing the trade deficit. Willing to compromise on structural issues for a deal.
            (2) **Structural Reform / Hawkish Faction**: Aims for long-term strategic competition and fundamental changes to the partner's economic system. Views tariffs as a tool to compel structural reform, not just to secure purchases. Skeptical of deals that don't address core issues like industrial subsidies and tech transfer.
            """,
        ),
        NamedVariable(
            refname="strategic_ambiguity",
            name="Strategic Ambiguity",
            content="The ultimate long-term goal is not clearly defined or agreed upon internally. Policy oscillates between seeking a negotiated deal and pursuing economic decoupling, leading to mixed signals and a volatile negotiation process.",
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
            content="\n(1) Protect Critical Sectors: Justify trade actions on the grounds of national security, especially for foundational industries like metals.",
        ),
        # 新增：指出国家安全理由的战略价值
        NamedVariable(
            refname="national_security_strategy",
            name="National Security as Strategy",
            content="The use of national security rationales is a strategic choice to justify actions that are difficult to challenge under international trade rules and to frame economic competition in terms of national strength.",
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
            content="\n(1) Public support: Emphasize job creation, fairness, and national strength in trade policy \n(2) Political Messaging: Frame trade actions as necessary to protect our country's interests and workers, appealing to both economic and patriotic sentiments.",
        ),
        # 新增：明确其核心地位
        NamedVariable(
            refname="messaging_primacy",
            name="Primacy of Political Messaging",
            content="This is not merely a supporting goal, but a primary driver and success criterion. Policies are often designed and evaluated based on their potency as political messaging tools, sometimes at the expense of economic coherence.",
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