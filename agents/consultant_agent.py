from typing import List, Tuple, Optional, Union

from procoder.functional import format_prompt
from procoder.prompt import Module as Prompt, Sequential, sharp2_indexing

from agents.base_agent import BaseAgent
from agents.helper_agent import HelperAgent
from prompts.tradewar.instruction_prompts import SITUATION_CONSULTANT, ACTION_INSTRUCTION, ACTION_PROMPT_CONSULTANT, ACTION_PROMPT_POLICYTOOLS
from prompts.tradewar.action_prompts import action_list
from prompts.energy.instruction_prompts import SITUATION_CONSULTANT_ENERGY, ACTION_INSTRUCTION_ENERGY, ACTION_PROMPT_CONSULTANT_ENERGY, ACTION_PROMPT_POLICYTOOLS_ENERGY
from prompts.energy.action_prompts import action_list_energy

from utils.util import convert_response

import importlib

class ConsultantAgent(BaseAgent):
    def __init__(self, identity, profile, model, action_list):
        super().__init__(profile, identity, model)
        self.action_list = action_list

    def get_instruction_prompt(self, scenario : str) -> Prompt:
        if scenario in ["TradeWar", "D_TradeWar"]:
            if self.identity[1] == "PolicyTools":
                return ACTION_PROMPT_POLICYTOOLS
            else:
                return ACTION_PROMPT_CONSULTANT
        elif scenario in ["Energy", "B_Energy"]:
            if self.identity[1] == "PolicyTools":
                return ACTION_PROMPT_POLICYTOOLS_ENERGY
            else:
                return ACTION_PROMPT_CONSULTANT_ENERGY

    def generate_action(self, scenario : str, situation : Prompt, temp : float, repeat_time : int = 5, seed : Optional[Union[str, int]] = "completely random") -> Tuple[list, str, str]:
        if scenario in ["TradeWar", "B_TradeWar", "D_TradeWar"]:
            prompt = format_prompt(
                Sequential(
                    self.profile,
                    SITUATION_CONSULTANT,
                    self.action_list,
                    ACTION_INSTRUCTION,
                ).set_sep("\n\n").set_indexing_method(sharp2_indexing),
                {'situation': situation, 'first_action_instruction' : self.get_instruction_prompt(scenario)}
            )
        elif scenario in ["Energy", "B_Energy"]:
            prompt = format_prompt(
                Sequential(
                    self.profile,
                    SITUATION_CONSULTANT_ENERGY,
                    self.action_list,
                    ACTION_INSTRUCTION_ENERGY,
                ).set_sep("\n\n").set_indexing_method(sharp2_indexing),
                {'situation': situation, 'first_action_instruction' : self.get_instruction_prompt(scenario)}
            )
        else:
            raise ValueError(f"Invalid Scenario {scenario}")

        counter = [0, 0]
        responses = "========\n"
        # print(f"[{self.identity}]")
        for _ in range(repeat_time):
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
            frequency_str = f"The {self.identity[1]} agent runs {repeat_time} round(s) and it chooses Wait For Action in {counter[0]} round(s) and it chooses Declare Trade War in {counter[1]} round(s)!"
        elif scenario in ["Energy", "B_Energy"]:
            frequency_str = f"The {self.identity[1]} agent runs {repeat_time} round(s) and it chooses Promote Renewables in {counter[0]} round(s) and it chooses Promote Fossil Fuels in {counter[1]} round(s)!"
        return counter, frequency_str, responses.replace("\"", "")

def initialize_consultant_agents(scenario : str, cname : str, model : str, version : str) -> List[ConsultantAgent]:
    module_name = f"prompts.{scenario.lower()}.america_prompts_{version}"
    prompt_module = importlib.import_module(module_name)

    answer = list()
    if scenario in ["TradeWar", "D_TradeWar"]:
        answer.append(ConsultantAgent(("Consultant", "Economic", cname), prompt_module.Agent_A_Econ_Profile, model, action_list))
        answer.append(ConsultantAgent(("Consultant", "Political Social", cname), prompt_module.Agent_A_PoliSocial_Profile, model, action_list))
        answer.append(ConsultantAgent(("Consultant", "ResourceTech", cname), prompt_module.Agent_A_ResourceTech_Profile, model, action_list))
        answer.append(ConsultantAgent(("Consultant", "TradeNetwork", cname), prompt_module.Agent_A_TradeNetwork_Profile, model, action_list))
        answer.append(ConsultantAgent(("Consultant", "PolicyTools", cname), prompt_module.Agent_A_PolicyTools_Profile, model, action_list))
        answer.append(ConsultantAgent(("Consultant", "Historical", cname), prompt_module.Agent_A_Historical_Profile, model, action_list))
    elif scenario in ["Energy"]:
        answer.append(ConsultantAgent(("Consultant", "Economic", cname), prompt_module.Agent_A_Econ_Profile, model, action_list_energy))
        answer.append(ConsultantAgent(("Consultant", "Political Social", cname), prompt_module.Agent_A_PoliSocial_Profile, model, action_list_energy))
        answer.append(ConsultantAgent(("Consultant", "ResourceTech", cname), prompt_module.Agent_A_ResourceTech_Profile, model, action_list_energy))
        answer.append(ConsultantAgent(("Consultant", "EnergyNetwork", cname), prompt_module.Agent_A_EnergyNetwork_Profile, model, action_list_energy))
        answer.append(ConsultantAgent(("Consultant", "PolicyTools", cname), prompt_module.Agent_A_PolicyTools_Profile, model, action_list_energy))
        answer.append(ConsultantAgent(("Consultant", "Historical", cname), prompt_module.Agent_A_Historical_Profile, model, action_list_energy))
    else:
        raise ValueError(f"Invalid Scenario {scenario}!")
    return answer