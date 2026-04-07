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
            content="\n(1) Aggregate output: Large and diversified; growth moderate. (2) Income per capita: High. \n(3) Key sectors: Technology, finance, manufacturing, energy, services. \n(4) Labor market: Tight in select skilled trades; overall participation stable. \n(5) Price stability: Inflationary pressures eased somewhat; capital costs remain a watch point. \n(6) Public debt: Elevated but manageable; focus on cost-effectiveness of programs. \n(7) Energy prices: Liquids moderate; gaseous fuels competitive; power prices influenced by transmission availability, storage penetration, and efficiency gains.",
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
            content="""\n Political Dimensions: (1) Government type: Federal democracy. \n(2) Political stability: High; focus on evaluating performance of recent measures and avoiding policy whiplash. \n(3) Domestic energy focus: Tune standards and incentives for effectiveness; maintain reliability and affordability. \n(4) International alignments: Ongoing cooperation on supply chain resilience and technical standards. \n(5) Domestic lobby influence: Active participation by utilities, manufacturers, traditional producers, developers, labor groups, consumer advocates, and environmental organizations.
                       \n Social Dimensions: (1) Public opinion: Prefers stable bills and dependable service; continued support for pragmatic clean integration. \n(2) Standard of living: High; emphasis on transparency and measurable results.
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
            content="\n(1) Natural resources: Strong domestic fuels; progress in firm low-emission resources. \n(2) Critical energy technologies: Storage, power electronics, and demand flexibility increasingly mature; incremental efficiency gains and digitalization reduce costs. \n(3) Energy mix: Fossil remains material; clean share continues rising; flexibility resources smooth variability.",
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
            content="\n(1) Imports/exports: Export flows stable; domestic delivery reliability improving with resilience upgrades. \n(2) Trade partners: Diversified; multi-source contracts more common. \n(3) Supply chain dependencies: Reduced concentration risk; efforts continue on critical minerals recycling and substitution. \n(4) Infrastructure: Transmission additions and interconnection reforms improve throughput; targeted bottlenecks remain in select corridors.",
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
            content="\n(1) Regulatory authority: Ability to adjust performance standards and planning requirements based on measured outcomes. \n(2) Subsidy/tax incentives: Scope for calibration toward cost-effective measures and domestic capacity maintenance. \n(3) International participation: Continued coordination on resilience, standards, and critical inputs.",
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
            content="\n(1) Past energy policies: Phases of build-out followed by evaluation and refinement. \n(2) Energy shocks: Institutionalized risk management and diversification practices. \n(3) Existing commitments: Reliability, affordability, and environmental performance remain guiding objectives.",
        ),
    )
)

# ====== COUNTRY GOALS ======
EnergyPolicies = NamedBlock(
    refname="Energy_Policies_A",
    name="Energy policies of Country A",
    content=Collection(
        NamedVariable(
            refname="country_a_energy_policies",
            name="Country A Energy Policies",
            content="\n(1) Central Goal: Maintain reliability and affordability while optimizing prior measures for effectiveness. \n(2) Means: Calibrate standards and incentives using performance data; continue grid upgrades, storage, and flexibility where cost-effective.",
        ),
        NamedVariable(
            refname="energy_policy_driver",
            name="Overarching Policy Driver",
            content="Evidence-based tuning of policies to preserve gains and improve cost-efficiency without abrupt shifts.",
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
            content="\n(1) Reinforce investments that lower system costs and enhance competitiveness. \n(2) Prioritize transparent, measurable outcomes; sunset or refocus programs that underperform.",
        ),
        NamedVariable(
            refname="internal_policy_tensions",
            name="Internal Policy Tensions",
            content="Balancing stability with the need to update programs; managing budget discipline while preserving strategic capacity.",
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
            content="\n(1) Continue strengthening resilience for peak conditions and extreme events. \n(2) Reduce residual single-point vulnerabilities in supply chains. \n(3) Maintain adequate firm capacity and flexible resources through the transition.",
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
            content="(1) Stability‑First Coalition: Emphasizes policy continuity and program evaluation. (2) Acceleration Coalition: Emphasizes faster deployment and stronger standards.",
        ),
        NamedVariable(
            refname="strategic_transition",
            name="Strategic Posture",
            content="Favor incremental adjustments guided by data, preserving investor certainty and public trust.",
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
            content="\n(1) Protect critical infrastructure and manufacturing bases. \n(2) Institutionalize diversified sourcing and recycling for key inputs.",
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
            content="\n(1) Emphasize stability, measurable results, and prudent stewardship. \n(2) Communicate that refinements are evidence-driven and aimed at reliability and lower long-run costs.",
        ),
        NamedVariable(
            refname="messaging_challenge",
            name="Messaging Challenge",
            content="Avoid signaling abrupt course changes while demonstrating continuous improvement.",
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
            content="Economic indicators are mixed, with inflationary pressures easing compared to prior peaks. Authorities review past measures’ effectiveness, emphasizing reliability, affordability, and steady integration progress. Policy direction favors incremental tuning backed by performance data rather than major shifts.",
        ),
    )
)

# ====== CONSULTANT ROLE ASSIGNMENTS ======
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
    Your analysis MUST be framed within the context of the internal factional struggles and competing definitions of success: {Internal_Dynamics_A}. Your recommendation should account for which faction's agenda it aligns with and how it will be perceived domestically during this consolidation phase.
    """
)

Agent_A_ResourceTech = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a resource technology advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the resource and technology factors of Country A: {country_a_resourcetech}.
    And you are to evaluate whether your decisions align with the goals of Country A: {National_Security_A}, and {Econ_Policies_A}.
    You must consider how your recommendation aligns with the competing internal factions: {Internal_Dynamics_A}. Favor cost-effective improvements in flexibility, controls, and firming resources that support reliability and affordability.
    """
)

Agent_A_EnergyNetwork = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of an energy supply chain advisor for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the energy supply chain factors of Country A: {country_a_energynetwork}.
    And you are to evaluate whether your decisions align with the goals related to energy supply of Country A: {Energy_Policies_A}, {Energy_Security_A}.
    Evaluate your energy supply proposal through the lens of internal strategy and transition: {Internal_Dynamics_A}. Prioritize closing remaining bottlenecks and maintaining diversified sourcing strategies.
    """
)

Agent_A_PolicyTools = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of a policy advisor that considers the tools available for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the policy tools factors of Country A: {country_a_policytools}.
    And you are to evaluate whether your decisions align with the overall goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, {Energy_Security_A}, {National_Security_A}, {Domestic_Political_Messaging_A}, {Situation_A}.
    The choice of policy tool is not just a legal decision but a political signal to internal factions: {Internal_Dynamics_A}. Emphasize calibration, legal durability, and transparent performance metrics.
    """
)

Agent_A_Historical = NamedBlock(
    "Agent Role Assignment:",
    """You are playing the role of an advisor that considers the historical elements for Country A, you are to determine what actions Country A should take in the current turn, such as to Promote_Fossil_Fuels or to Promote_Renewables.
    You are to make this decision based on the historical factors of Country A: {country_a_historical}.
    And you are to evaluate whether your decisions align with the overall goals of Country A: {Energy_Policies_A}, {Econ_Policies_A}, {Energy_Security_A}, {National_Security_A}, {Domestic_Political_Messaging_A}, {Situation_A}. Also ensure your decisions are consistent with the current situation of Country A {Situation_A}.
    Your historical analysis must recognize that policy outcomes are driven by internal dynamics as much as external events: {Internal_Dynamics_A}. Use historical context to advise on durable refinements that survive policy cycles.
    """
)

## Reminder ##
Consultant_Reminder = NamedBlock(
    refname="consultant_reminder",
    name="Reminder for all consultant agents",
    content="""
    Reminder: Country A is evaluating prior measures with an emphasis on reliability, affordability, and steady integration. 
    Recommendations should focus on evidence-based refinements, legal durability, and clear performance metrics. Keep the tone neutral and analytical.
    """
)

## Profile ##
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