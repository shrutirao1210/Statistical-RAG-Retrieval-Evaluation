"""Local Hugging Face Transformers judge (no hosted API or API key)."""
from __future__ import annotations

from collections.abc import Sequence
from rag_eval.judges.base import GenerationScores, Judge
from rag_eval.judges.llm import _SYSTEM_PROMPT, build_judge_prompt, parse_scores


class TransformersJudge(Judge):
    """Causal-LM judge loaded locally through Hugging Face Transformers.

    Model weights are downloaded once from Hugging Face on first use and then
    cached. Inference runs on CUDA when available, otherwise CPU.
    """
    def __init__(self, *, model: str = "Qwen/Qwen2.5-3B-Instruct",
                 device: str | None = None, max_new_tokens: int = 160) -> None:
        self.model_name = model
        self._requested_device = device
        self.device = device or "auto"
        self.max_new_tokens = max_new_tokens
        self._tokenizer = None
        self._model = None

    def _load(self) -> None:
        if self._model is not None:
            return
        try:
            from transformers import AutoModelForCausalLM, AutoTokenizer
        except ImportError as exc:
            raise RuntimeError(
                "Transformers judge requires `pip install transformers accelerate`."
            ) from exc
        import torch
        self.device = self._requested_device or ("cuda" if torch.cuda.is_available() else "cpu")
        self._tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        dtype = torch.float16 if self.device == "cuda" else torch.float32
        self._model = AutoModelForCausalLM.from_pretrained(
            self.model_name, torch_dtype=dtype, low_cpu_mem_usage=True
        ).to(self.device)
        self._model.eval()

    def score(self, question: str, answer: str,
              contexts: Sequence[str]) -> GenerationScores:
        # torch is imported inside _load() for optional-dependency handling,
        # but this method also needs the module for inference_mode().
        import torch

        self._load()
        assert self._tokenizer is not None and self._model is not None
        messages = [
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user", "content": build_judge_prompt(question, answer, contexts)},
        ]
        prompt = self._tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        inputs = self._tokenizer(prompt, return_tensors="pt").to(self.device)
        with torch.inference_mode():
            generated = self._model.generate(
                **inputs, max_new_tokens=self.max_new_tokens,
                do_sample=False, pad_token_id=self._tokenizer.eos_token_id,
            )
        new_tokens = generated[0, inputs["input_ids"].shape[1]:]
        content = self._tokenizer.decode(new_tokens, skip_special_tokens=True)
        return parse_scores(content)
