from typing import Tuple, Optional, Union
from openai import OpenAI

import os

class BaseAgent:

    def __init__(self, profile, identity : Tuple[str], model : str):
        self.profile = profile
        self.identity : Tuple[str] = identity
        self.model : str = model

    @staticmethod
    def run_gpt(text_prompt, temperature: float = 0.25, model = "gpt-4-1106-preview", seed : Optional[Union[str, int]] = "completely random"):
        open_ai_key = os.environ["OPENAI_API_KEY"]
        if seed == "completely random":
            client = OpenAI(api_key=open_ai_key,
                base_url="https://yunwu.ai/v1", timeout=300.0, max_retries=3)
            response = client.chat.completions.create(
                model = model, 
                messages=[
                    {"role": "user", "content": text_prompt},
                ],
                temperature=temperature,
                )
            resp = response.choices[0].message.content   
            resp = resp.replace("""```json""", '').replace("""```""", '')
        elif isinstance(seed, int) or seed == None:
            client = OpenAI(api_key=open_ai_key,
                base_url="https://yunwu.ai/v1", timeout=300.0, max_retries=3)
            response = client.chat.completions.create(
                model = model, 
                messages=[
                    {"role": "user", "content": text_prompt},
                ],
                temperature=temperature,
                seed=seed
                )
            resp = response.choices[0].message.content   
            resp = resp.replace("""```json""", '').replace("""```""", '')
        return resp
    
    @staticmethod
    def run_gpt5(text_prompt, model = "gpt-5-mini-2025-08-07", seed : Optional[Union[str, int]] = "completely random"):
        open_ai_key = os.environ["OPENAI_API_KEY"]
        if seed == "completely random":
            client = OpenAI(api_key=open_ai_key,
                base_url="https://yunwu.ai/v1", timeout=300.0, max_retries=3)
            response = client.chat.completions.create(
            model = model, 
            messages=[
                {"role": "user", "content": text_prompt},
            ],
            )
            resp = response.choices[0].message.content   
            resp = resp.replace("""```json""", '').replace("""```""", '')
        elif isinstance(seed, int) or seed == None:
            client = OpenAI(api_key=open_ai_key,
                base_url="https://yunwu.ai/v1", timeout=300.0, max_retries=3)
            response = client.chat.completions.create(
            model = model, 
            messages=[
                {"role": "user", "content": text_prompt},
            ],
            seed=seed
            )
            resp = response.choices[0].message.content   
            resp = resp.replace("""```json""", '').replace("""```""", '')
        return resp