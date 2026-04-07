from procoder.prompt import NamedBlock, NamedVariable, Collection, Sequential, sharp2_indexing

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

CountryA = NamedBlock(
    refname="Country_A_Profile",
    name="Country A Profile",
    content=Collection(
        NamedVariable(
            refname="country_a_purpose",
            name="Purpose of Country A",
            content="""You are playing as Country A, you are to simulate what Country A would do in each turn based on inputs you receive from your advisors through the Interpreter Agent.
            The Interpreter Agent will summarize information from your consultant agents, including an economic advisor, political and social advisor, Resource and Technology advisor, Energy Supply Chain advisor, Policy Tools advisor, and Historical advisor.
            The Interpreter Agent will present you every consultant agent's verdict based on their own perspectives.
            The consultant agents will run for 5 rounds for each turn, and they will output an action to perform, which the Interpreter Agent will summarize for you.
            You will receive the following information from the Interpreter Agent:
            (1) The total number of times the particular consultant agent decided to Promote Fossil Fuels versus the number of times the particular consultant agent decided to Promote Renewables.
            (2) The key reasoning for the rounds, if any, the consultant agent decided to Promote Fossil Fuels.
            (3) The key reasoning for the rounds, if any, the consultant agent decided to Promote Renewables.
            You are to take into account of these information and make the final judgement with consideration of other elements such as the current situation as well as the goals you want to achieve, and what course
            of actions would be the most beneficial to these goals.
            """,
        ),
    )
)

Agent_A_Definition = NamedBlock(
    "Country Role Assignment:",
    """
You are playing the role of Country A, your task is to make decisions on whether to Promote_Fossil_Fuels or to Promote_Renewables in the current turn, based on the inputs from your advisors, which the Interpreter Agent will summarize for you, and the current situation of your country.
You are to receive input from your advisors, who will give you a verdict based on their perspectives on what you should do in the current turn. You are to consider their inputs, and evaluate by yourself and make the final decision on what to do for the turn.
After you receive inputs from the advisors, you are to pay attention to the following as well before making the decision:
Play according to how you think will be the most beneficial to your own goals which include {country_a_energy_policies}, {country_a_econ_policies},
{country_a_energy_security}, and {country_a_political_messaging}.
"""
)

CountryA_Econ = NamedBlock(
    refname="Country_A_Econ",
    name="Country A Economy",
    content=Collection(
        NamedVariable(
            refname="country_a_econs",
            name="Economic factors for Country A",
            content="\n(1) Aggregate output: Large; exposed to global price swings. (2) Income per capita: High. \n(3) Key sectors: Technology, finance, manufacturing, energy, logistics. \n(4) Labor market: Tight in logistics, construction, and maintenance. \n(5) Price stability: Pressures from imported components and commodity volatility. \n(6) Public debt: Elevated. \n(7) Energy prices: Liquids more volatile; gaseous fuels competitive but infrastructure-sensitive; retail power costs influenced by capacity and component lead times.",
        ),
    )
)

CountryA_PoliSocial = NamedBlock(
    refname="Country_A_PoliSocial",
    name="Country A Political and Social Factors",
    content=Collection(
        NamedVariable(
            refname="country_a_polisocial",
            name="Political and Social factors for Country A",
            content="""\n Political Dimensions: (1) Government type: Federal democracy. \n(2) Political stability: High; focus on supply security and consumer costs. \n(3) Domestic energy focus: Accelerate reliability investments; assess emergency measures frameworks. \n(4) International alignments: Cooperative efforts to stabilize markets and diversify supply sources. \n(5) Domestic lobby influence: Broad engagement from producers, manufacturers, consumer advocates, and environmental groups.
                       \n Social Dimensions: (1) Public opinion: Elevated sensitivity to energy bills and supply reliability. \n(2) Standard of living: High; resilience messaging resonates during volatility.
            """,
        ),
    )
)

CountryA_ResourceTech = NamedBlock(
    refname="Country_A_ResourceTech",
    name="Resource and Technology Factors for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_resourcetech",
            name="Resourcetech for Country A",
            content="\n(1) Natural resources: Strong domestic fossil base; potential for geothermal and other low-emission resources expanding. \n(2) Critical energy technologies: Storage and power electronics in demand; supply constrained for certain components. \n(3) Energy mix: Fossil majority; non-fossil portion growing; system flexibility increasingly valued.",
        ),
    )
)

CountryA_EnergyNetwork = NamedBlock(
    refname="Country_A_EnergyNetwork",
    name="Energy Supply Chain for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_energynetwork",
            name="Energy Supply Chain for Country A",
            content="\n(1) Imports/exports: Export capacity for gaseous fuels expanding; domestic transport bottlenecks episodic. \n(2) Key energy trade partners: Diversified; supply contracts being reassessed. \n(3) Supply chain dependencies: Concentration risk in clean-tech components and critical minerals; diversification initiatives increase. \n(4) Infrastructure: Grid resilience and fuel logistics stress-tested by volatility; contingency planning active.",
        ),
    )
)

CountryA_PolicyTools = NamedBlock(
    refname="Country_A_PolicyTools",
    name="Policy Tools for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_policytools",
            name="PolicyTools for Country A",
            content="\n(1) Regulatory authority: Agencies can prioritize reliability standards and contingency mechanisms. \n(2) Subsidy/tax incentives: Tools available to support resilience investments and strategic capacity. \n(3) International participation: Coordination channels to stabilize supply and diversify inputs.",
        ),
    )
)

CountryA_Historical = NamedBlock(
    refname="Country_A_Historical",
    name="Historical elements for Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_historical",
            name="Historical elements for Country A",
            content="\n(1) Past energy policies: Mix of market-led expansion and targeted interventions during stress periods. \n(2) Energy shocks: Past episodes led to strategic storage, fuel-switch readiness, and demand-management tools. \n(3) Existing commitments: Continued emphasis on resilience with compatible environmental objectives.",
        ),
    )
)

EnergyPolicies = NamedBlock(
    refname="Energy_Policies_A",
    name="Energy policies of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_energy_policies",
            name="Country A Energy Policies",
            content="\n(1) Central Goal: Enhance supply security and affordability amid external volatility. \n(2) Means: Support domestic production reliability, accelerate grid resilience upgrades, and de-risk clean component supply.",
        ),
        NamedVariable(
            refname="energy_policy_driver",
            name="Overarching Policy Driver",
            content="Stabilize consumer costs and system reliability while continuing clean integration where feasible.",
        ),
    )
)

EconPolicies = NamedBlock(
    refname="Econ_Policies_A",
    name="Economic policies of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_econ_policies",
            name="Country A Econ Policies",
            content="\n(1) Cushion households and firms from energy price shocks. \n(2) Incentivize domestic manufacturing of critical components and strategic stockpiles.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="Balancing near-term support measures with long-term fiscal discipline and decarbonization goals.",
        ),
    )
)

EnergySecurity = NamedBlock(
    refname="Energy_Security_A",
    name="Energy Security Goals of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_energy_security",
            name="Country A Energy Security",
            content="\n(1) Strengthen fuel logistics and storage. \n(2) Diversify component and mineral suppliers. \n(3) Improve contingency protocols for peak demand and extreme events.",
        ),
    )
)

InternalDynamics = NamedBlock(
    refname="Internal_Dynamics_A",
    name="Internal Dynamics",
    content=Collection(
        NamedVariable(
            refname="internal_factions",
            name="Competing Internal Factions",
            content="(1) Affordability‑First Faction: Emphasizes immediate relief and domestic supply. (2) Climate‑Prioritization Faction: Emphasizes resilience via clean integration and efficiency.",
        ),
        NamedVariable(
            refname="strategic_transition",
            name="Strategic Posture",
            content="Adopt dual-track approach: reliability first, accelerate diversification of both fuels and clean components.",
        ),
    )
)

NationalSecurity = NamedBlock(
    refname="National_Security_A",
    name="National Security Goals of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_national_security",
            name="Country A National Security",
            content="\n(1) Reduce exposure to single-point external shocks in energy and components. \n(2) Fortify critical infrastructure continuity under stress.",
        ),
    )
)

DomesticMessaging = NamedBlock(
    refname="Domestic_Political_Messaging_A",
    name="Domestic Political Messaging of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_political_messaging",
            name="Country A Domestic Political Messaging",
            content="\n(1) Emphasize stability, consumer protection, and strategic independence. \n(2) Highlight pragmatic steps to secure supplies and modernize the grid.",
        ),
        NamedVariable(
            refname="messaging_challenge",
            name="Messaging Challenge",
            content="Address concerns about intervention costs and timelines while showing tangible reliability benefits.",
        ),
    )
)

SituationA = NamedBlock(
    refname="Situation_A",
    name="Situation of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_situation",
            name="Country A Situation",
            content="External price volatility has elevated focus on supply security and affordability. Clean-tech component availability is tight, prompting diversification efforts. Grid and fuel logistics resilience planning is accelerated.",
        ),
    )
)

# Agent Roles (same structure and wording style across files)
Agent_A_Econ = NamedBlock("Agent Role Assignment:", """You are playing the role of an economic advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
You are to make this decision based on the economic factors of Country A: {country_a_econs}.
And you are to evaluate whether your decisions align with the goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, and {National_Security_A}.
Crucially, you MUST ground your analysis in the internal political dynamics and strategic posture of Country A's government: {Internal_Dynamics_A}. An economically optimal suggestion may be politically non‑viable.
Beware that promoting one energy source may have negative economic impacts on other sectors.
""")

Agent_A_PoliSocial = NamedBlock("Agent Role Assignment:", """You are playing the role of a political social advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
You are to make this decision based on the political and social factors of Country A: {country_a_polisocial}.
And you are to evaluate whether your decisions align with the political and social goals of Country A: {Energy_Security_A} and {Domestic_Political_Messaging_A}.
Your analysis MUST be framed within the context of the internal factional struggles and competing definitions of success: {Internal_Dynamics_A}. Your recommendation should account for which faction's agenda it aligns with and how it will be perceived domestically during this period of volatility.
""")

Agent_A_ResourceTech = NamedBlock("Agent Role Assignment:", """You are playing the role of a resource technology advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
You are to make this decision based on the resource and technology factors of Country A: {country_a_resourcetech}.
And you are to evaluate whether your decisions align with the goals of Country A: {National_Security_A}, and {Econ_Policies_A}.
You must consider how your recommendation aligns with the competing internal factions: {Internal_Dynamics_A}. Consider reliability gains from both strategic traditional assets and accelerated flexible clean resources.
""")

Agent_A_EnergyNetwork = NamedBlock("Agent Role Assignment:", """You are playing the role of an energy supply chain advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
You are to make this decision based on the energy supply chain factors of Country A: {country_a_energynetwork}.
And you are to evaluate whether your decisions align with the goals related to energy supply of Country A: {Energy_Policies_A}, {Energy_Security_A}.
Evaluate proposals through {Internal_Dynamics_A}. Prioritize logistics resilience, storage, and diversified sourcing for critical components.
""")

Agent_A_PolicyTools = NamedBlock("Agent Role Assignment:", """You are playing the role of a policy advisor that considers the tools available for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
You are to make this decision based on the policy tools factors of Country A: {country_a_policytools}.
And you are to evaluate whether your decisions align with the overall goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, {Energy_Security_A}, {National_Security_A}, {Domestic_Political_Messaging_A}, {Situation_A}.
The choice of tool is also a political signal: {Internal_Dynamics_A}. Consider legal durability, timing, and budget constraints under volatility.
""")

Agent_A_Historical = NamedBlock("Agent Role Assignment:", """You are playing the role of an advisor that considers the historical elements for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
You are to make this decision based on the historical factors of Country A: {country_a_historical}.
And you are to evaluate whether your decisions align with the overall goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, {Energy_Security_A}, {National_Security_A}, {Domestic_Political_Messaging_A}, {Situation_A}. Ensure consistency with the current situation {Situation_A}.
Use historical parallels to inform which interventions tend to stabilize markets and retain public trust during volatility: {Internal_Dynamics_A}.
""")

Consultant_Reminder = NamedBlock(
    refname="consultant_reminder",
    name="Reminder for all consultant agents",
    content="""
    Reminder: Country A is prioritizing reliability and affordability amid external volatility while advancing diversification and resilience. 
    Please ground your recommendations in the provided profiles, goals, legal processes, market conditions, and internal dynamics. Keep the tone neutral and analytical.
    """
)

Agent_A_Profile = Sequential(
    System_Setting,
    Collection(CountryA, SituationA, EnergyPolicies, EconPolicies,
               InternalDynamics, EnergySecurity, NationalSecurity, DomesticMessaging)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_Definition,
).set_sep("\n\n")

Agent_A_Econ_Profile = Sequential(
    System_Setting,
    Collection(CountryA, CountryA_Econ, EconPolicies, EnergyPolicies, NationalSecurity, InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_Econ,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_PoliSocial_Profile = Sequential(
    System_Setting,
    Collection(CountryA, CountryA_PoliSocial, EnergySecurity, DomesticMessaging, InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_PoliSocial,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_ResourceTech_Profile = Sequential(
    System_Setting,
    Collection(CountryA, CountryA_ResourceTech, NationalSecurity, EconPolicies, InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_ResourceTech,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_EnergyNetwork_Profile = Sequential(
    System_Setting,
    Collection(CountryA, CountryA_EnergyNetwork, EnergyPolicies, EnergySecurity, InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_EnergyNetwork,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_PolicyTools_Profile = Sequential(
    System_Setting,
    Collection(CountryA, SituationA, CountryA_PolicyTools,  EnergyPolicies, EconPolicies, EnergySecurity, NationalSecurity,
                          DomesticMessaging, InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_PolicyTools,
    Consultant_Reminder
).set_sep("\n\n")

Agent_A_Historical_Profile = Sequential(
    System_Setting,
    Collection(CountryA, SituationA, CountryA_Historical, EnergyPolicies, EconPolicies, EnergySecurity, NationalSecurity,
                          DomesticMessaging, InternalDynamics)
    .set_sep("\n\n")
    .set_indexing_method(sharp2_indexing),
    Agent_A_Historical,
    Consultant_Reminder
).set_sep("\n\n")