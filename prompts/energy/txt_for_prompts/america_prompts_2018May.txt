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

## Country ##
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
            You are to take into account these information and make the final judgement with consideration of other elements such as the current situation as well as the goals you want to achieve, and what course of actions would be the most beneficial to these goals.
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

## Consultant Agents ##
CountryA_Econ = NamedBlock(
    refname="Country_A_Econ",
    name="Country A Economy",
    content=Collection(
        NamedVariable(
            refname="country_a_econs",
            name="Economic factors for Country A",
            content="\n(1) Aggregate output: Large and diversified. (2) Income per capita: High. \n(3) Key sectors: Technology, finance, manufacturing, energy. \n(4) Labor market: Unemployment trending lower from prior peaks. \n(5) Price stability: Moderate inflation. \n(6) Public debt: High but manageable. \n(7) Energy prices: Liquid fuels moderate; gaseous fuels relatively low due to domestic resource development.",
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
            content="""\n Political Dimensions: (1) Government type: Federal democracy. \n(2) Political stability: High, with leadership prioritizing regulatory revision in energy. \n(3) Domestic energy focus: Current leadership emphasizes expanded development of traditional fuels and procedural streamlining; prior emphasis on emissions control remains salient among some institutions. \n(4) International alignments: Member of multiple international groupings; stance toward cooperative climate frameworks is under review. \n(5) Domestic lobby influence: Strong activity from traditional energy, manufacturing interests, and environmental groups; polarization persists.
                       \n Social Dimensions: (1) Public opinion: Divided between affordability/jobs and environmental/climate concerns. \n(2) Standard of living: High overall, with regional sensitivities in extraction and industrial communities.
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
            content="\n(1) Natural resources: Strong unconventional gaseous and liquids resources; coal present. \n(2) Critical energy technologies: Advanced unconventional extraction; renewables and storage expanding from smaller base. \n(3) Energy mix: Majority fossil; minority non‑fossil including nuclear and renewables.",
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
            content="\n(1) Imports/exports: Mixed flows; increasing shipments of gaseous fuels; diversified outlets. \n(2) Trade partners: Diverse set across regions. \n(3) Supply chain dependencies: Reliant on global components and critical minerals for renewable systems. \n(4) Infrastructure: Extensive, aging pipelines and grid; variable generation integration challenges ongoing.",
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
            content="\n(1) Regulatory authority: Executive agencies set performance standards and issue permits within legal bounds. \n(2) Subsidy/tax incentives: Available to traditional and renewable energy. \n(3) International participation: Commitments subject to evolving executive priorities; legal durability varies.",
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
            content="\n(1) Past energy policies: Alternating emphasis between traditional fuels and environmental regulation. \n(2) Energy shocks: Past disruptions inform diversification and resilience. \n(3) Existing commitments: Recent climate-related commitments under reassessment.",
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
            content="\n(1) Current Direction: Maintain energy affordability and security while selectively supporting low-emission options. \n(2) Means: Streamline approvals for traditional projects; preserve basic safeguards; maintain optional incentives for lower-emission technologies where cost-effective.",
        ),
        NamedVariable(
            refname="energy_policy_driver",
            name="Overarching Policy Driver",
            content="""Balance near-term affordability and reliability with gradual integration of lower-emission technologies, within evolving institutional constraints.""",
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
            content="\n(1) Support growth and employment in energy-intensive regions. \n(2) Encourage investment in both traditional extraction and emerging low-emission sectors where returns justify.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="""Manage trade‑offs between rapid expansion of traditional fuels and longer-term diversification to avoid lock‑in and stranded assets.""",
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
            content="\n(1) Enhance near-term reliability via domestic production and infrastructure. \n(2) Diversify supply and technologies to reduce strategic vulnerabilities. \n(3) Use selective international cooperation as a tool for stability where aligned with interests.",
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
            content="""(1) Affordability‑First Faction: Prioritize jobs, prices, and traditional energy expansion. (2) Climate‑Prioritization Faction: Prioritize emissions reduction and clean technology scale‑up.""",
        ),
        NamedVariable(
            refname="strategic_transition",
            name="Strategic Posture",
            content="Consolidate regulatory changes favoring traditional fuels while maintaining optional pathways for gradual clean integration.",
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
            content="\n(1) Treat energy system resilience as critical to national readiness. \n(2) Address infrastructure vulnerabilities to physical and cyber risks.",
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
            content="\n(1) Emphasize affordable energy, employment, and gradual innovation. \n(2) Frame policy as pragmatic and stability‑oriented.",
        ),
        NamedVariable(
            refname="messaging_challenge",
            name="Messaging Challenge",
            content="Communicate stability amid regulatory changes and polarized debate.",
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
            content="Leadership has begun implementing procedural streamlining for energy projects. Market participants anticipate expanded traditional fuel development. Low-emission capacity growth continues from a smaller base. Institutional and judicial processes remain relevant, introducing timing uncertainty.",
        ),
    )
)

Agent_A_Econ = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of an economic advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the economic factors of Country A: {country_a_econs}.
    And you are to evaluate whether your decisions align with the goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, and {National_Security_A}.
    Crucially, you MUST ground your analysis in the internal political dynamics and strategic posture of Country A's government: {Internal_Dynamics_A}. An economically optimal suggestion may be politically non‑viable.
    Beware that promoting one energy source may have negative economic impacts on other sectors.
    """
)

Agent_A_PoliSocial = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a political social advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the political and social factors of Country A: {country_a_polisocial}.
    And you are to evaluate whether your decisions align with the political and social goals of Country A: {Energy_Security_A} and {Domestic_Political_Messaging_A}.
    Your analysis MUST be framed within the context of the internal factional struggles and competing definitions of success: {Internal_Dynamics_A}. Your recommendation should account for which faction's agenda it aligns with and how it will be perceived domestically during this transition.
    """
)

Agent_A_ResourceTech = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a resource technology advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the resource and technology factors of Country A: {country_a_resourcetech}.
    And you are to evaluate whether your decisions align with the goals of Country A: {National_Security_A}, and {Econ_Policies_A}.
    You must consider how your recommendation aligns with the competing internal factions: {Internal_Dynamics_A}. For example, securing abundant domestic fuel may appeal to affordability‑focused stakeholders, while advancing low‑emission technologies may appeal to climate‑focused stakeholders.
    """
)

Agent_A_EnergyNetwork = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of an energy supply chain advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the energy supply chain factors of Country A: {country_a_energynetwork}.
    And you are to evaluate whether your decisions align with the goals related to energy supply of Country A: {Energy_Policies_A}, {Energy_Security_A}.
    Evaluate your energy supply proposal through the lens of internal strategy and transition: {Internal_Dynamics_A}. Consider infrastructure timelines, export capacity, and grid integration needs for variable generation.
    """
)

Agent_A_PolicyTools = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a policy advisor that considers the tools available for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the policy tools factors of Country A: {country_a_policytools}.
    And you are to evaluate whether your decisions align with the overall goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, {Energy_Security_A}, {National_Security_A}, {Domestic_Political_Messaging_A}, {Situation_A}.
    The choice of policy tool is not just a legal decision but a political signal to internal factions: {Internal_Dynamics_A}. Your recommendation must consider which faction's strategy the selected tool advances during this transition, as well as legal durability and timing.
    """
)

Agent_A_Historical = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of an advisor that considers the historical elements for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the historical factors of Country A: {country_a_historical}.
    And you are to evaluate whether your decisions align with the overall goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, {Energy_Security_A}, {National_Security_A}, {Domestic_Political_Messaging_A}, {Situation_A}. Also ensure your decisions are consistent with the current situation of Country A {Situation_A}.
    Your historical analysis must recognize that policy outcomes are driven by internal dynamics as much as external events: {Internal_Dynamics_A}. Use historical context to advise how the current internal factions might behave during this significant transition, not just what is objectively optimal.
    """
)

Consultant_Reminder = NamedBlock(
    refname="consultant_reminder",
    name="Reminder for all consultant agents",
    content="""
    Reminder: Country A is in a period of regulatory adjustment with differing energy priorities across institutions. 
    Previous emphasis on environmental safeguards coexists with current emphasis on streamlined approvals for traditional fuels. 
    Please ground recommendations in the provided profiles, goals, legal processes, market conditions, and internal dynamics. Keep the tone neutral and analytical.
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