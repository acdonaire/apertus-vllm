"""
BentoML Service para Apertus 8B con vLLM
"""

import bentoml
from vllm import LLM, SamplingParams

MODEL_ID = "swiss-ai/Apertus-8B-Instruct-2509"

@bentoml.service(
    resources={"gpu": 1, "memory": "32Gi"},
    traffic={"timeout": 300},
)
class ApertusService:
    
    def __init__(self):
        self.llm = LLM(
            model=MODEL_ID,
            tensor_parallel_size=1,
            max_model_len=8192,
            gpu_memory_utilization=0.90,
            trust_remote_code=True,
        )
    
    @bentoml.api
    def generate(
        self,
        prompt: str,
        max_tokens: int = 512,
        temperature: float = 0.8,
        top_p: float = 0.9,
    ) -> str:
        """Genera texto a partir de un prompt."""
        sampling_params = SamplingParams(
            temperature=temperature,
            top_p=top_p,
            max_tokens=max_tokens,
        )
        outputs = self.llm.generate([prompt], sampling_params)
        return outputs[0].outputs[0].text
    
    @bentoml.api
    def health(self) -> dict:
        return {"status": "healthy", "model": MODEL_ID}
