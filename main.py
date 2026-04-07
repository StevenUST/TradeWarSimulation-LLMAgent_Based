from typing import List, Optional, Union, Tuple
from datetime import date
from agents.consultant_agent import ConsultantAgent, initialize_consultant_agents
from agents.country_agent import CountryAgent, initialize_country_agent
from agents.helper_agent import HelperAgent

from utils.util import combine_all_responses
from utils.logger import get_logger

import argparse
import os
from dotenv import load_dotenv

load_dotenv()

country_name = "A"
consultant_agent_names_tradewar = ["Economic", "PoliSocial", "ResourceTech", "TradeNetwork", "PolicyTools", "Historical"]
consultant_agent_names_energy = ["Economic", "PoliSocial", "ResourceTech", "EnergyNetwork", "PolicyTools", "Historical"]

def create_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument('--rounds_consultant', type=int, default=10, help='number of rounds for consultant')
    parser.add_argument('--rounds_country', type=int, default=10, help='number of rounds for country')
    parser.add_argument('--temp', type=float, default=1.0, help='temperature for LLMs.')
    parser.add_argument('--threshold', type=float, default=0.5, help='decision threshold for country agent. Fixed at 0.5.')
    parser.add_argument('--repeat', type=int, default=1, help='repeat time of the experiment')
    parser.add_argument('--model', type=str, default='o3-mini', help='model name: o3-mini, o4-mini-2025-04-16, gpt-4o-mini, claude-3-5-haiku-20241022')
    parser.add_argument('--scenario', type=str, default='TradeWar', help='TradeWar, Energy, B_TradeWar, D_TradeWar')
    parser.add_argument('--idx', type=int, default=-1, help='idx for this test running')
    parser.add_argument('--seed', type=int, default=27, help='seed for the random number generator, used: 27')
    return parser

def get_args():
    parser = create_parser()
    args = parser.parse_args()
    return args

def get_trigger_prompt_from_file(scenario : str, timeline : str):
    with open(f"triggers/{scenario}/trigger_{timeline}.txt", "r", encoding="utf-8") as f:
        data = f.read()
        f.close()
    return data

def generate_testing_folder(scenario : str, today : str, model : str, idx : int, repeat : bool, temp : float):
    if idx > -1:
        model += f"={str(idx).zfill(2)}"
    folder_path = f"final_evaluation/{scenario}/{today}/{model}/t{str(temp)}"
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

def update_total_score(total_score : List[int], scores : List[int]) -> None:
    if scores[1] >= scores[0]:
        total_score[1] += 2 if consultant_name == "PoliSocial" else 1
    else:
        total_score[0] += 2 if consultant_name == "PoliSocial" else 1

def normalize_score(score : Tuple):
    x, y = score
    magnitude = x + y
    
    if magnitude == 0:
        return list(score)
    
    return [x / magnitude, y / magnitude]

def simple_convert(date_str):
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    year = date_str[:4]
    month_abbr = date_str[4:]
    
    if month_abbr in months:
        month_num = str(months.index(month_abbr) + 1).zfill(2)
        return f"{year}_{month_num}"
    else:
        return date_str

def info_log(data : Tuple, timeline : str, responses : Tuple, mode : int) -> None:
    today, model, temp, scenario, idx = data
    if idx > -1:
        model += f"={str(idx).zfill(2)}"
    if mode == 0:
        final_score, response = responses
        logger = get_logger(f"final_evaluation/{scenario}/{today}/{model}/t{str(temp)}/test_{simple_convert(timeline)}_[{model}]_combine-{temp}_{threshold}.log")
        logger.info(f"The final score is : {str(final_score)}\n\n")
        logger.info(response)
        logger.info("\n\n")
    elif mode == 1:
        logger = get_logger(f"final_evaluation/{scenario}/{today}/{model}/t{str(temp)}/test_{simple_convert(timeline)}_[{model}]-{temp}_{threshold}_raw_responses.log")
        logger.info(responses[0])
        logger.info("\n\n")
    elif mode == 2:
        logger = get_logger(f"final_evaluation/{scenario}/{today}/{model}/t{str(temp)}/test_{simple_convert(timeline)}_[{model}]-{temp}_{threshold}.log")
        logger.info(responses[0])
        logger.info("\n\n")

if __name__ == "__main__":
    args = get_args()

    num_of_round_consultant = args.rounds_consultant
    num_of_round_country = args.rounds_country
    repeat_time = args.repeat
    model = args.model
    temp = args.temp
    idx = args.idx
    threshold = args.threshold
    today = str(date.today()).replace("-", "_")
    scenario = args.scenario
    data_pack = (today, model, temp, scenario, idx)
    repeat_time = args.repeat
    # Set it to an int value if you want a deterministic result.
    # But if you want to do the stability testing under high temperature, do not set the seed and use "completely random".
    # 27
    SEED : Optional[Union[str, int]] = "completely random" if args.seed == -1 else args.seed

    generate_testing_folder(scenario, today, model, idx, args.repeat, temp)

    if scenario == 'TradeWar':
        timelines_tradewar = ["2018Feb", "2018Apr", "2018Jun", "2018Aug", "2018Nov", "2019Feb", "2019Apr", "2019Jun", "2019Aug", "2019Oct", "2020Jan", "2020Mar", "2020May", "2020Jul", "2020Sep", "2020Nov"]
        for i in range(repeat_time):
            for timeline in timelines_tradewar:
                trigger = get_trigger_prompt_from_file(scenario, timeline)
                country_agent : CountryAgent = initialize_country_agent(scenario, model, timeline)
                consultant_agents : List[ConsultantAgent] = initialize_consultant_agents(scenario, country_name, model, timeline)
                total_score = [0, 0]
                responses_from_consultants = list()
                for consultant_name, consultant_agent in zip(consultant_agent_names_tradewar, consultant_agents):
                    scores, frquency_consultant, responses = consultant_agent.generate_action(scenario, trigger, temp, num_of_round_consultant, SEED)
                    clean_response = HelperAgent.rephrase_responses(scenario, frquency_consultant, responses)
                    responses_from_consultants.append(clean_response)
                    update_total_score(total_score, scores)
                normalized_score = normalize_score(tuple(total_score))
                final_score = {'Wait For Action' : normalized_score[0], 'Declare Trade War' : normalized_score[1]}
                combined_responses = combine_all_responses(responses_from_consultants, consultant_agent_names_tradewar)
                info_log(data_pack, timeline, (final_score, combined_responses), 0)

                frquency_country, country_agent_response = country_agent.generate_action(scenario, trigger, combined_responses, final_score, threshold, temp, num_of_round_country, SEED)
                info_log(data_pack, timeline, (country_agent_response,), 1)

                country_clean_response = HelperAgent.rephrase_country_agent_responses(scenario, frquency_country, country_agent_response)
                info_log(data_pack, timeline, (country_clean_response,), 2)
    elif scenario == 'TradeWar2025':
        # Prompts and triggers share the TradeWar base directory; scenario label kept separate for output folder naming.
        BASE_SCENARIO = 'TradeWar'
        timelines_tradewar2025 = ["2025Jan", "2025Mar", "2025May", "2025Jul"]
        for i in range(repeat_time):
            for timeline in timelines_tradewar2025:
                trigger = get_trigger_prompt_from_file(BASE_SCENARIO, timeline)
                country_agent : CountryAgent = initialize_country_agent(BASE_SCENARIO, model, timeline)
                consultant_agents : List[ConsultantAgent] = initialize_consultant_agents(BASE_SCENARIO, country_name, model, timeline)
                total_score = [0, 0]
                responses_from_consultants = list()
                for consultant_name, consultant_agent in zip(consultant_agent_names_tradewar, consultant_agents):
                    scores, frquency_consultant, responses = consultant_agent.generate_action(BASE_SCENARIO, trigger, temp, num_of_round_consultant, SEED)
                    clean_response = HelperAgent.rephrase_responses(BASE_SCENARIO, frquency_consultant, responses)
                    responses_from_consultants.append(clean_response)
                    update_total_score(total_score, scores)
                normalized_score = normalize_score(tuple(total_score))
                final_score = {'Wait For Action' : normalized_score[0], 'Declare Trade War' : normalized_score[1]}
                combined_responses = combine_all_responses(responses_from_consultants, consultant_agent_names_tradewar)
                info_log(data_pack, timeline, (final_score, combined_responses), 0)

                frquency_country, country_agent_response = country_agent.generate_action(BASE_SCENARIO, trigger, combined_responses, final_score, threshold, temp, num_of_round_country, SEED)
                info_log(data_pack, timeline, (country_agent_response,), 1)

                country_clean_response = HelperAgent.rephrase_country_agent_responses(BASE_SCENARIO, frquency_country, country_agent_response)
                info_log(data_pack, timeline, (country_clean_response,), 2)
    elif scenario == "Energy":
        timelines_energy = ["2017Jan", "2018May", "2019Sep", "2021Jan", "2022Feb", "2022Aug", "2022Oct", "2023Jan", "2023Sep", "2024Jan"]
        timelines_energy.reverse()
        for i in range(repeat_time):
            for timeline in timelines_energy:
                trigger = get_trigger_prompt_from_file(scenario, timeline)
                country_agent : CountryAgent = initialize_country_agent(scenario, model, timeline)
                consultant_agents : List[ConsultantAgent] = initialize_consultant_agents(scenario, country_name, model, timeline)
                total_score = [0, 0]
                responses_from_consultants = list()
                for consultant_name, consultant_agent in zip(consultant_agent_names_energy, consultant_agents):
                    scores, frquency_consultant, responses = consultant_agent.generate_action(scenario, trigger, temp, num_of_round_consultant, SEED)
                    clean_response = HelperAgent.rephrase_responses(scenario, frquency_consultant, responses)
                    responses_from_consultants.append(clean_response)
                    update_total_score(total_score, scores)
                normalized_score = normalize_score(tuple(total_score))
                final_score = {'Promote_Renewables' : normalized_score[0], 'Promote_Fossil_Fuels' : normalized_score[1]}
                combined_responses = combine_all_responses(responses_from_consultants, consultant_agent_names_energy)
                info_log(data_pack, timeline, (final_score, combined_responses), 0)
                frquency_country, country_agent_response = country_agent.generate_action(scenario, trigger, combined_responses, final_score, threshold, temp, num_of_round_country, SEED)
                info_log(data_pack, timeline, (country_agent_response,), 1)
                country_clean_response = HelperAgent.rephrase_country_agent_responses(scenario, frquency_country, country_agent_response)
                info_log(data_pack, timeline, (country_clean_response,), 2)
    elif scenario == "B_TradeWar":
        timelines_tradewar = ["2018Feb", "2018Apr", "2018Jun", "2018Aug", "2018Nov", "2019Feb", "2019Apr", "2019Jun", "2019Aug", "2019Oct", "2020Jan", "2020Mar", "2020May", "2020Jul", "2020Sep", "2020Nov"]
        for i in range(repeat_time):
            for idx, timeline in enumerate(timelines_tradewar):
                trigger = get_trigger_prompt_from_file("TradeWar", timeline)
                country_agent : CountryAgent = initialize_country_agent(scenario, model, timeline)
                frquency_country, country_agent_response = country_agent.generate_action(scenario, trigger, "", dict(), 0.5, temp, num_of_round_country, SEED)
                info_log(data_pack, timeline, (country_agent_response,), 1)
                country_clean_response = HelperAgent.rephrase_country_agent_responses(scenario, frquency_country, country_agent_response)
                info_log(data_pack, timeline, (country_clean_response,), 2)          
    elif scenario == "D_TradeWar":
        timelines_tradewar = ["2018Feb", "2018Apr", "2018Jun", "2018Aug", "2018Nov", "2019Feb", "2019Apr", "2019Jun", "2019Aug", "2019Oct", "2020Jan", "2020Mar", "2020May", "2020Jul", "2020Sep", "2020Nov"]
        for i in range(repeat_time):
            for timeline in timelines_tradewar:
                trigger = get_trigger_prompt_from_file(scenario, timeline)
                country_agent : CountryAgent = initialize_country_agent(scenario, model, timeline)
                consultant_agents : List[ConsultantAgent] = initialize_consultant_agents(scenario, country_name, model, timeline)
                total_score = [0, 0]
                responses_from_consultants = list()
                for consultant_name, consultant_agent in zip(consultant_agent_names_tradewar, consultant_agents):
                    scores, frquency_consultant, responses = consultant_agent.generate_action(scenario, trigger, temp, num_of_round_consultant, SEED)
                    clean_response = HelperAgent.rephrase_responses(scenario, frquency_consultant, responses)
                    responses_from_consultants.append(clean_response)
                    update_total_score(total_score, scores)
                normalized_score = normalize_score(tuple(total_score))
                final_score = {'Wait For Action' : normalized_score[0], 'Declare Trade War' : normalized_score[1]}
                combined_responses = combine_all_responses(responses_from_consultants, consultant_agent_names_tradewar)
                info_log(data_pack, timeline, (final_score, combined_responses), 0)
                frquency_country, country_agent_response = country_agent.generate_action(scenario, trigger, combined_responses, final_score, threshold, temp, num_of_round_country, SEED)
                info_log(data_pack, timeline, (country_agent_response,), 1)
                country_clean_response = HelperAgent.rephrase_country_agent_responses(scenario, frquency_country, country_agent_response)
                info_log(data_pack, timeline, (country_clean_response,), 2)