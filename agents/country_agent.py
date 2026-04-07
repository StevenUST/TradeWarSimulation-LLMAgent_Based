from typing import Tuple, Optional, Union
from procoder.functional import format_prompt
from procoder.prompt import Module as Prompt, Sequential, sharp2_indexing

from agents.base_agent import BaseAgent
from agents.helper_agent import HelperAgent
from prompts.tradewar.instruction_prompts import SITUATION_COUNTRY, CONSULTANT_SCORE_INTRO, ACTION_INSTRUCTION, ACTION_PROMPT_COUNTRY
from prompts.tradewar.action_prompts import action_list
from prompts.energy.instruction_prompts import SITUATION_COUNTRY_ENERGY, CONSULTANT_SCORE_INTRO_ENERGY, ACTION_INSTRUCTION_ENERGY, ACTION_PROMPT_COUNTRY_ENERGY
from prompts.energy.action_prompts import action_list_energy

from utils.util import convert_response

import importlib

class CountryAgent(BaseAgent):
    def __init__(self, identity : Tuple[str], profile, model : str, action_list):
        super().__init__(profile, identity, model)
        self.action_list = action_list

    def generate_action(self, scenario : str, situation : Prompt, consultant_responses : str, consultant_score : dict, threshold : float, temp : float, round : int = 5, seed : Optional[Union[str, int]] = "completely random") -> Tuple[str, str]:
        if scenario in ["TradeWar", "B_TradeWar", "D_TradeWar"]:
            prompt = format_prompt(
                Sequential(
                    self.profile,
                    SITUATION_COUNTRY,
                    self.action_list,
                    CONSULTANT_SCORE_INTRO,
                    ACTION_INSTRUCTION,
                ).set_sep("\n\n").set_indexing_method(sharp2_indexing),
                {'situation': situation, 'first_action_instruction' : ACTION_PROMPT_COUNTRY,
                'threshold' : str(threshold),
                'consultant_score' : str(consultant_score),
                'consultant_agents_response' : consultant_responses}
            )
        elif scenario in ["Energy"]:
            prompt = format_prompt(
                Sequential(
                    self.profile,
                    SITUATION_COUNTRY_ENERGY,
                    self.action_list,
                    CONSULTANT_SCORE_INTRO_ENERGY,
                    ACTION_INSTRUCTION_ENERGY,
                ).set_sep("\n\n").set_indexing_method(sharp2_indexing),
                {'situation': situation, 'first_action_instruction' : ACTION_PROMPT_COUNTRY_ENERGY,
                'threshold' : str(threshold),
                'consultant_score' : str(consultant_score),
                'consultant_agents_response' : consultant_responses}
            )
        else:
            raise ValueError(f"Invalid secnario {scenario}")

        counter = [0, 0]
        responses = "========"
        for i in range(round):
            if self.model in ['gpt-5-mini-2025-08-07', 'gpt-5-2025-08-07']:
                response = BaseAgent.run_gpt5(prompt, model=self.model, seed=seed)
            else:
                response = BaseAgent.run_gpt(prompt, temperature=temp, model=self.model, seed=seed)
            converted_responses = convert_response(response)
            idx = HelperAgent.extract_answer_from_response(scenario, converted_responses[1])
            counter[idx] += 1
            new_responses = ''.join(["[Thought for Action]\n", converted_responses[0].strip(), "\n\n", "[The Actions to Perform]\n", converted_responses[1].strip(), "\n========\n"])
            responses += new_responses

        if scenario in ["TradeWar", "B_TradeWar", "D_TradeWar"]:
            frequency_str = f"The agent runs {round} round(s) and it chooses Wait For Action in {counter[0]} round(s) and it chooses Declare Trade War in {counter[1]} round(s)!"
        elif scenario in ["Energy"]:
            frequency_str = f"The agent runs {round} round(s) and it chooses Promote Renewables in {counter[0]} round(s) and it chooses Promote Fossil Fuels in {counter[1]} round(s)!"
        return frequency_str, responses.replace("\"", "")

def initialize_country_agent(scenario : str, model : str, version : str) -> CountryAgent:
    module_name = f"prompts.{scenario.lower()}.america_prompts_{version}"
    prompt_module = importlib.import_module(module_name)
    if scenario in ["TradeWar", "B_TradeWar", "D_TradeWar"]:
        agent = CountryAgent(("Country", "A"), prompt_module.Agent_A_Profile, model, action_list)
    elif scenario == "Energy":
        agent = CountryAgent(("Country", "A"), prompt_module.Agent_A_Profile, model, action_list_energy)
    return agent