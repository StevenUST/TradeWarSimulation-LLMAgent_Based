from typing import Final
from procoder.functional import format_prompt
from procoder.prompt import Module as Prompt, Sequential, sharp2_indexing

from agents.base_agent import BaseAgent
from prompts.tradewar.helper_prompts import HELPER_EXTRACT_ANSWER_PROMPT, CONSULTANT_INTERPRETER_PROMPT, COUNTRY_INTERPRETER_PROMPT
from prompts.energy.helper_prompts import HELPER_EXTRACT_ANSWER_PROMPT_ENERGY, CONSULTANT_INTERPRETER_PROMPT_ENERGY, COUNTRY_INTERPRETER_PROMPT_ENERGY

class HelperAgent(BaseAgent):

    MODEL : Final[str] = "o4-mini-2025-04-16"
    
    @staticmethod
    def rephrase_responses(scenario : str, freq_str : str, responses : str) -> str:
        
        def get_interpreter_prompt(scenario : str) -> Prompt:
            if scenario in ["TradeWar", "D_TradeWar"]:
                return CONSULTANT_INTERPRETER_PROMPT
            elif scenario in ["Energy"]:
                return CONSULTANT_INTERPRETER_PROMPT_ENERGY
        
        rephrase_prompt = format_prompt(
            Sequential(
                get_interpreter_prompt(scenario),
                freq_str, 
                responses
            ).set_sep("\n\n").set_indexing_method(sharp2_indexing),
            dict()
        )
        
        answer = BaseAgent.run_gpt(rephrase_prompt, temperature=0, model=HelperAgent.MODEL, seed=1)
        return answer
    
    @staticmethod
    def rephrase_country_agent_responses(scenario : str, freq_str : str, responses : str) -> str:
        
        def get_interpreter_prompt(scenario : str) -> Prompt:
            if scenario in ["TradeWar", "B_TradeWar", "D_TradeWar"]:
                return COUNTRY_INTERPRETER_PROMPT
            elif scenario in ["Energy"]:
                return COUNTRY_INTERPRETER_PROMPT_ENERGY
        
        rephrase_prompt = format_prompt(
            Sequential(
                get_interpreter_prompt(scenario),
                freq_str,
                responses
            ).set_sep("\n\n").set_indexing_method(sharp2_indexing),
            dict()
        )
        
        answer = BaseAgent.run_gpt(rephrase_prompt, temperature=0, model=HelperAgent.MODEL, seed=1)
        return answer

    @staticmethod
    def extract_answer_from_response(scenario : str, responses : str) -> int:
        
        def get_extract_instruction(scenario : str) -> Prompt:
            if scenario in ["TradeWar", "D_TradeWar"]:
                return HELPER_EXTRACT_ANSWER_PROMPT
            elif scenario in ["Energy"]:
                return HELPER_EXTRACT_ANSWER_PROMPT_ENERGY

        extract_prompt = format_prompt(
            Sequential(
                get_extract_instruction(scenario),
                responses
            ).set_sep("\n\n").set_indexing_method(sharp2_indexing),
            dict()
        )

        answer = BaseAgent.run_gpt(extract_prompt, temperature=0, model=HelperAgent.MODEL, seed=1)
        return int(answer)
        
        