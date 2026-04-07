from typing import List
from copy import deepcopy

import re

def convert_response(response : str) -> List[str]:
    keys = ["Thought for Action", "The Actions to Perform"]
    indices = list()
    error = False
    for key in keys:
        try:
            indices.append(response.index(key))
        except:
            error = True
            break
    final_response = list()
    if not error:
        indices.append(len(response))
        for idx in range(2):
            start = indices[idx]
            end = indices[idx + 1]
            data = response[start:end]
            final_response.append(re.sub(r'[\[\]\{\}]', '', data).strip())
    else:
        for _ in range(2):
            final_response.append(re.sub(r'[\[\]\{\}]', '', deepcopy(response)).strip())
    return final_response

# Economic, PoliSocial, ResourceTech, TradeNetwork, PolicyTools, Historical
def combine_all_responses(responses : List[str], names : List[str]) -> str:
    temp = [""]
    for name, response in zip(names, responses):
        temp.append(f"For the response from {name} Agent:\n\
                    {response}\n\n")
    
    return ''.join(temp)