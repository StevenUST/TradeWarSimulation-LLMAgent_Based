from procoder.prompt import NamedBlock, Collection, NamedVariable, Single

action_list_energy = NamedBlock(
    refname="action_list",
    name="Action List and corresponding definitions",
    content=Collection(
        NamedVariable(
            refname="Promote_Fossil_Fuels",
            name="Promote Fossil Fuels",
            content=Single("""
Required action input: "null"
Definition: To take executive, legislative, or regulatory actions to encourage domestic fossil fuel production and use. This reflects a policy priority on energy independence, affordability, and supporting traditional energy sectors.
Some factors to consider when deciding to Promote Fossil Fuels:
(1) You believe, based on the current situation and your consultants' opinions, that ensuring low energy prices, maximizing domestic resource extraction, and securing energy independence in the short-to-medium term are paramount.
(2) The economic and political costs of transitioning to renewables are currently deemed too high, or the technological readiness is insufficient to meet baseload demand.
(3) There is strong domestic political pressure from key constituencies, industries, or lobbying groups to support the fossil fuel sector.
(4) Geopolitical concerns (e.g., reliance on foreign energy) necessitate a focus on domestic fossil fuel security.
(5) You have evaluated the potential impacts, such as economic gains in traditional sectors, lower short-term energy costs, but also potential environmental degradation and long-term climate risks.
(6) You have decided that the potential benefits of promoting fossil fuels outweigh the risks and costs for the current 60-day window.
Action effects:
(1) Take actions such as opening federal lands/offshore areas for drilling leases, streamlining permits for pipelines/refineries, rolling back emissions regulations, or providing subsidies/tax breaks to fossil fuel companies.
(2) Likely leads to increased domestic production of oil, gas, and/or coal.
(3) May stabilize or lower energy prices in the short term.
(4) Will likely be praised by fossil fuel industries and their political allies but criticized by environmental groups and international partners on climate issues.
(5) Could potentially slow down investment in the renewable energy sector.
        """),
        ),
        NamedVariable(
            refname="Promote_Renewables",
            name="Promote New and Renewable Energy",
            content=Single("""
Required action input: "null"
Definition: To take actions to encourage the development, adoption, and integration of renewable energy sources. This reflects a policy priority on long-term sustainability, technological leadership, and addressing climate change.
Some factors to consider when deciding to Promote Renewables:
(1) You believe, based on the current situation and your consultants' opinions, that investing in the future energy grid, mitigating climate change, and establishing leadership in green technology are critical national interests.
(2) The long-term economic, environmental, and geopolitical benefits of a renewable transition outweigh the short-term costs and disruptions.
(3) There is significant public, political, or international pressure to act on climate change or to seize the economic opportunity presented by green technology.
(4) Technological advancements have made renewables more cost-competitive and reliable.
(5) You have evaluated the potential impacts, such as job creation in new "green" sectors, technological innovation, and long-term environmental benefits, but also higher upfront costs and potential disruptions to traditional energy communities.
(6) You have decided that the potential benefits of promoting renewables are crucial for the country's future and should be initiated in the next 60 days.
Action effects:
(1) Take actions such as extending or introducing tax credits for solar/wind/batteries, setting national clean electricity standards, investing in grid modernization for renewables, funding R&D for green tech, or blocking new fossil fuel infrastructure.
(2) Likely leads to increased investment, deployment, and capacity of renewable energy sources.
(3) May create jobs in manufacturing, installation, and maintenance of renewable energy systems.
(4) Will likely be praised by environmental groups, the renewable energy industry, and climate-conscious allies but criticized by traditional energy sectors and their political allies as costly or impractical.
(5) Positions the country for long-term leadership in the global green economy but may involve higher initial costs.
        """),
        ),
    ),
)