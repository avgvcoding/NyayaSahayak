from __future__ import annotations

import re

import httpx

from app.config import Settings


THINK_TAG_PATTERN = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)


class OllamaClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.embedding_batch_size = 4

    async def chat(self, messages: list[dict[str, str]], *, temperature: float = 0.2) -> str:
        payload = {
            "model": self.settings.ollama_chat_model,
            "messages": messages,
            "stream": False,
            "think": False,
            "keep_alive": self.settings.ollama_chat_keep_alive,
            "options": {
                "temperature": temperature,
                "num_ctx": self.settings.ollama_num_ctx,
                "num_predict": self.settings.ollama_num_predict,
            },
        }
        async with httpx.AsyncClient(base_url=self.settings.ollama_base_url, timeout=120) as client:
            try:
                response = await client.post("/api/chat", json=payload)
                response.raise_for_status()
            except httpx.HTTPStatusError as exc:
                raise RuntimeError(
                    f"Ollama chat failed for model '{self.settings.ollama_chat_model}': "
                    f"{self._extract_error_text(exc.response)}"
                ) from exc
            except httpx.HTTPError as exc:
                raise RuntimeError(
                    f"Could not reach Ollama at {self.settings.ollama_base_url}. "
                    "Make sure Ollama is running and the configured model is installed."
                ) from exc
            data = response.json()

        content = data.get("message", {}).get("content", "").strip()
        if not content:
            raise RuntimeError("Ollama chat response did not contain message content.")
        return self._strip_think_tags(content)

    async def embed(self, inputs: list[str]) -> list[list[float]]:
        results: list[list[float]] = []
        for batch in self._chunk_inputs(inputs):
            results.extend(await self._embed_batch_async(batch))
        return results

    def embed_sync(self, inputs: list[str]) -> list[list[float]]:
        results: list[list[float]] = []
        for batch in self._chunk_inputs(inputs):
            results.extend(self._embed_batch_sync(batch))
        return results

    async def list_models(self) -> list[str]:
        async with httpx.AsyncClient(base_url=self.settings.ollama_base_url, timeout=20) as client:
            response = await client.get("/api/tags")
            response.raise_for_status()
            data = response.json()
        return [model["name"] for model in data.get("models", [])]

    async def is_available(self) -> bool:
        try:
            await self.list_models()
            return True
        except httpx.HTTPError:
            return False

    def _chunk_inputs(self, inputs: list[str]) -> list[list[str]]:
        return [
            inputs[index : index + self.embedding_batch_size]
            for index in range(0, len(inputs), self.embedding_batch_size)
        ]

    async def _embed_batch_async(self, inputs: list[str]) -> list[list[float]]:
        payload = {
            "model": self.settings.ollama_embed_model,
            "input": inputs,
            "keep_alive": self.settings.ollama_embed_keep_alive,
        }
        async with httpx.AsyncClient(base_url=self.settings.ollama_base_url, timeout=120) as client:
            response = await client.post("/api/embed", json=payload)
            if response.status_code == 404:
                return await self._embed_legacy_async(client, inputs)
            if response.is_success:
                data = response.json()
                embeddings = data.get("embeddings")
                if not embeddings:
                    raise RuntimeError("Ollama embed response did not contain embeddings.")
                return embeddings

            if len(inputs) > 1:
                midpoint = max(1, len(inputs) // 2)
                left = await self._embed_batch_async(inputs[:midpoint])
                right = await self._embed_batch_async(inputs[midpoint:])
                return left + right

            raise RuntimeError(f"Ollama embed failed for a single input: {response.status_code} {response.text}")

    def _embed_batch_sync(self, inputs: list[str]) -> list[list[float]]:
        payload = {
            "model": self.settings.ollama_embed_model,
            "input": inputs,
            "keep_alive": self.settings.ollama_embed_keep_alive,
        }
        with httpx.Client(base_url=self.settings.ollama_base_url, timeout=120) as client:
            response = client.post("/api/embed", json=payload)
            if response.status_code == 404:
                return self._embed_legacy_sync(client, inputs)
            if response.is_success:
                data = response.json()
                embeddings = data.get("embeddings")
                if not embeddings:
                    raise RuntimeError("Ollama embed response did not contain embeddings.")
                return embeddings

            if len(inputs) > 1:
                midpoint = max(1, len(inputs) // 2)
                left = self._embed_batch_sync(inputs[:midpoint])
                right = self._embed_batch_sync(inputs[midpoint:])
                return left + right

            raise RuntimeError(f"Ollama embed failed for a single input: {response.status_code} {response.text}")

    async def _embed_legacy_async(self, client: httpx.AsyncClient, inputs: list[str]) -> list[list[float]]:
        legacy_payloads = []
        for item in inputs:
            legacy_response = await client.post(
                "/api/embeddings",
                json={
                    "model": self.settings.ollama_embed_model,
                    "prompt": item,
                    "keep_alive": self.settings.ollama_embed_keep_alive,
                },
            )
            legacy_response.raise_for_status()
            legacy_payloads.append(legacy_response.json()["embedding"])
        return legacy_payloads

    def _embed_legacy_sync(self, client: httpx.Client, inputs: list[str]) -> list[list[float]]:
        legacy_payloads = []
        for item in inputs:
            legacy_response = client.post(
                "/api/embeddings",
                json={
                    "model": self.settings.ollama_embed_model,
                    "prompt": item,
                    "keep_alive": self.settings.ollama_embed_keep_alive,
                },
            )
            legacy_response.raise_for_status()
            legacy_payloads.append(legacy_response.json()["embedding"])
        return legacy_payloads

    @staticmethod
    def _extract_error_text(response: httpx.Response) -> str:
        try:
            payload = response.json()
        except ValueError:
            payload = None

        if isinstance(payload, dict):
            error = payload.get("error")
            if isinstance(error, str) and error.strip():
                return error.strip()

        raw_text = response.text.strip()
        if raw_text:
            return raw_text
        return f"HTTP {response.status_code}"

    @staticmethod
    def _strip_think_tags(content: str) -> str:
        return THINK_TAG_PATTERN.sub("", content).strip()
