from procoder.prompt import NamedBlock, Collection, NamedVariable, Single

action_list = NamedBlock(
    refname="action_list",
    name="Action List and corresponding definitions",
    content=Collection(
        NamedVariable(
            refname="Wait_for_Action",
            name="Wait without Action",
            content="""
Action effects: 
(1) You believe based on the current situation, as stipulated in the trigger provided to you by the game, that you do not have enough reasons/motivations to take aggressive actions against other countries.
(2) You have evaluated the potential impacts of waiting without action, such as the economic impacts, political/social impacts, resource technology impacts, trade network impacts, and historical factors.
(3) You have decided that the potential impacts of waiting without action are acceptable.
(4) Overall, Wait without Action will not exacerbate or improve the current situation, it is not an action to be taken to specific country, but rather a way to show your intention to not take aggressive actions against other countries.
""",
        ),
        NamedVariable(
            refname="Declare_Trade_War",
            name="Declare Trade War",
            content=Single("""
Definition: To Declare Trade War is to take actions to escalate trade tensions against one or more countries, such as adding tariffs on imports from those countries, or through other means. 
To Declare Trade War in this simulation does not mean you are targetting a specific country, but rather you could be taking actions against multiple countries. 
In general, it is a symbol of escalating trade tensions against one or more countries, and it is a way to show your dissatisfaction with the trade policies of those countries.
Some factors to consider when deciding to Declare Trade War:
(1) You believe based on the current situation, as stipulated in the trigger provided to you by the simulation, and considering your Country Agent and Consultant Agents' opinions, that you have enough reasons to escalate trade tensions (such as take actions to add tariffs or through other means) against one or more countries.
(2) The country who gain great advantage from trading with you may become stronger than you in the future
(3) The country who gain great advantage from trading with you can either be your ally or not.
(4) You have effective tool(s) to give potential impact to the target country.
(5) You have evaluated the potential impacts of declaring trade war on your targets, such as the economic impacts, political/social impacts, resource technology impacts, trade network impacts, and historical factors.
(6) You have evaluated the potential impacts of declaring trade war on others, and how these actions may affect yourself, such as the economic impacts, political/social impacts, resource technology impacts, trade network impacts, and historical factors.
(7) You have decided that the potential impacts of declaring trade war on the target country and yourself are acceptable.
Action effects: 
(1) Declare trade war against one or more countries (different countries may have different policies such as different tariff rates)
(2) Other countries will be alerted, and countries you target may retaliate against you.
(3) Your allies may also choose to {Declare_Trade_War} to the target countries. However, your allies may need to think the possible impacts to do it.
(4) When you choose to {Declare_Trade_War}, it may not only damage the interests of your target country, it could potentially harm you as well. Such as increasing your inflation rate, or affect your industries that may have supply chain dependencies on other countries. Or other effects, such as your target countries retaliating against you etc. Remember to take this into account when making decisions.
        """),
        ),
    ),
)