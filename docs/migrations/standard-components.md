# Moving components out of swarmauri_standard

**Breaking change.** The previous Standard imports are deprecated and removed in the same change. No compatibility aliases are provided. Importing a removed family raises `ModuleNotFoundError` and emits `DeprecationWarning`. Readability components are removed individually because other tools still live in Standard.

## Upgrade an application

1. Add each distribution in the table that your application imports. Keep `swarmauri_standard` if you still import its conversations, messages, general tools or utilities. The facade's `full` extra includes the new components. The `llms` extra includes model providers.
2. Until the wheels are released, run examples from the SDK checkout. From `pkgs`, run `uv run --package swarmauri_agent_qa python -c "from swarmauri_agent_qa import QAAgent; print(QAAgent.__name__)"`. After release, run `uv add swarmauri_agent_qa` in the consuming project.
3. Replace direct imports and dotted paths in plugin configuration, serialized module references and mock targets. For example, change `swarmauri_standard.agents.QAAgent.QAAgent` to `swarmauri_agent_qa.QAAgent.QAAgent`. Import the owner before resolving a serialized type through the component registry.
4. Rebuild environments and test tool dispatch, conversation history, schema conversion and provider configuration. The six duplicate tool models now use the tool-specific implementation and the `swarmauri.tool_llms` entry point. Code expecting a plain LLM should select the provider's chat model.
5. For LlamaGuard with a Groq key, install `swarmauri_middleware_llamaguard[groq]`. Injected models do not require that extra.

The seven VLM implementations already belong to provider packages. Their Standard forwarding modules have been removed. The Play.ht and Hyperbolic audio integrations remain retired and reject execution. Follow the [speech migration guide](playht.md) to choose a live service. The historical Play.ht distributions are unchanged.

## Import map

| Removed Standard module | Distribution | Python import |
| --- | --- | --- |
| `swarmauri_standard.agents.QAAgent` | [swarmauri_agent_qa](../../pkgs/40-standards/swarmauri_agent_qa/README.md) | `from swarmauri_agent_qa import QAAgent` |
| `swarmauri_standard.agents.RagAgent` | [swarmauri_agent_rag](../../pkgs/40-standards/swarmauri_agent_rag/README.md) | `from swarmauri_agent_rag import RagAgent` |
| `swarmauri_standard.agents.SimpleConversationAgent` | [swarmauri_agent_simpleconversation](../../pkgs/40-standards/swarmauri_agent_simpleconversation/README.md) | `from swarmauri_agent_simpleconversation import SimpleConversationAgent` |
| `swarmauri_standard.agents.ToolAgent` | [swarmauri_agent_tool](../../pkgs/40-standards/swarmauri_agent_tool/README.md) | `from swarmauri_agent_tool import ToolAgent` |
| `swarmauri_standard.llms.AI21StudioModel` | [swarmauri_llm_ai21](../../pkgs/50-community/swarmauri_llm_ai21/README.md) | `from swarmauri_llm_ai21 import AI21StudioModel` |
| `swarmauri_standard.llms.AnthropicModel` | [swarmauri_llm_anthropic](../../pkgs/50-community/swarmauri_llm_anthropic/README.md) | `from swarmauri_llm_anthropic import AnthropicModel` |
| `swarmauri_standard.llms.AnthropicToolModel` | [swarmauri_llm_anthropic](../../pkgs/50-community/swarmauri_llm_anthropic/README.md) | `from swarmauri_llm_anthropic import AnthropicToolModel` |
| `swarmauri_standard.llms.CerebrasModel` | [swarmauri_llm_cerebras](../../pkgs/50-community/swarmauri_llm_cerebras/README.md) | `from swarmauri_llm_cerebras import CerebrasModel` |
| `swarmauri_standard.llms.CohereModel` | [swarmauri_llm_cohere](../../pkgs/50-community/swarmauri_llm_cohere/README.md) | `from swarmauri_llm_cohere import CohereModel` |
| `swarmauri_standard.llms.CohereToolModel` | [swarmauri_llm_cohere](../../pkgs/50-community/swarmauri_llm_cohere/README.md) | `from swarmauri_llm_cohere import CohereToolModel` |
| `swarmauri_standard.llms.DeepInfraModel` | [swarmauri_llm_deepinfra](../../pkgs/50-community/swarmauri_llm_deepinfra/README.md) | `from swarmauri_llm_deepinfra import DeepInfraModel` |
| `swarmauri_standard.llms.DeepSeekModel` | [swarmauri_llm_deepseek](../../pkgs/50-community/swarmauri_llm_deepseek/README.md) | `from swarmauri_llm_deepseek import DeepSeekModel` |
| `swarmauri_standard.llms.FalAIVisionModel` | [swarmauri_llm_falai](../../pkgs/50-community/swarmauri_llm_falai/README.md) | `from swarmauri_llm_falai import FalAIVisionModel` |
| `swarmauri_standard.llms.GeminiProModel` | [swarmauri_llm_gemini](../../pkgs/50-community/swarmauri_llm_gemini/README.md) | `from swarmauri_llm_gemini import GeminiProModel` |
| `swarmauri_standard.llms.GeminiToolModel` | [swarmauri_llm_gemini](../../pkgs/50-community/swarmauri_llm_gemini/README.md) | `from swarmauri_llm_gemini import GeminiToolModel` |
| `swarmauri_standard.llms.GroqAIAudio` | [swarmauri_llm_groq](../../pkgs/50-community/swarmauri_llm_groq/README.md) | `from swarmauri_llm_groq import GroqAIAudio` |
| `swarmauri_standard.llms.GroqModel` | [swarmauri_llm_groq](../../pkgs/50-community/swarmauri_llm_groq/README.md) | `from swarmauri_llm_groq import GroqModel` |
| `swarmauri_standard.llms.GroqToolModel` | [swarmauri_llm_groq](../../pkgs/50-community/swarmauri_llm_groq/README.md) | `from swarmauri_llm_groq import GroqToolModel` |
| `swarmauri_standard.llms.GroqVisionModel` | [swarmauri_llm_groq](../../pkgs/50-community/swarmauri_llm_groq/README.md) | `from swarmauri_llm_groq import GroqVisionModel` |
| `swarmauri_standard.llms.HyperbolicAudioTTS` | [swarmauri_llm_hyperbolic](../../pkgs/50-community/swarmauri_llm_hyperbolic/README.md) | `from swarmauri_llm_hyperbolic import HyperbolicAudioTTS` |
| `swarmauri_standard.llms.HyperbolicModel` | [swarmauri_llm_hyperbolic](../../pkgs/50-community/swarmauri_llm_hyperbolic/README.md) | `from swarmauri_llm_hyperbolic import HyperbolicModel` |
| `swarmauri_standard.llms.HyperbolicVisionModel` | [swarmauri_llm_hyperbolic](../../pkgs/50-community/swarmauri_llm_hyperbolic/README.md) | `from swarmauri_llm_hyperbolic import HyperbolicVisionModel` |
| `swarmauri_standard.llms.LLM` | [swarmauri_llm_default](../../pkgs/40-standards/swarmauri_llm_default/README.md) | `from swarmauri_llm_default import LLM` |
| `swarmauri_standard.llms.LlamaCppModel` | [swarmauri_llm_llamacpp](../../pkgs/50-community/swarmauri_llm_llamacpp/README.md) | `from swarmauri_llm_llamacpp import LlamaCppModel` |
| `swarmauri_standard.llms.MistralModel` | [swarmauri_llm_mistral](../../pkgs/50-community/swarmauri_llm_mistral/README.md) | `from swarmauri_llm_mistral import MistralModel` |
| `swarmauri_standard.llms.MistralToolModel` | [swarmauri_llm_mistral](../../pkgs/50-community/swarmauri_llm_mistral/README.md) | `from swarmauri_llm_mistral import MistralToolModel` |
| `swarmauri_standard.llms.OpenAIAudio` | [swarmauri_llm_openai](../../pkgs/50-community/swarmauri_llm_openai/README.md) | `from swarmauri_llm_openai import OpenAIAudio` |
| `swarmauri_standard.llms.OpenAIModel` | [swarmauri_llm_openai](../../pkgs/50-community/swarmauri_llm_openai/README.md) | `from swarmauri_llm_openai import OpenAIModel` |
| `swarmauri_standard.llms.OpenAIReasonModel` | [swarmauri_llm_openai](../../pkgs/50-community/swarmauri_llm_openai/README.md) | `from swarmauri_llm_openai import OpenAIReasonModel` |
| `swarmauri_standard.llms.OpenAIToolModel` | [swarmauri_llm_openai](../../pkgs/50-community/swarmauri_llm_openai/README.md) | `from swarmauri_llm_openai import OpenAIToolModel` |
| `swarmauri_standard.llms.PerplexityModel` | [swarmauri_llm_perplexity](../../pkgs/50-community/swarmauri_llm_perplexity/README.md) | `from swarmauri_llm_perplexity import PerplexityModel` |
| `swarmauri_standard.llms.PlayHTModel` | [swarmauri_tts_playht_retired](../../pkgs/40-standards/swarmauri_tts_playht_retired/README.md) | `from swarmauri_tts_playht_retired import PlayHTModel` |
| `swarmauri_standard.llms.WhisperLargeModel` | [swarmauri_llm_whisper](../../pkgs/50-community/swarmauri_llm_whisper/README.md) | `from swarmauri_llm_whisper import WhisperLargeModel` |
| `swarmauri_standard.schema_converters.AnthropicSchemaConverter` | [swarmauri_schemaconverter_anthropic](../../pkgs/40-standards/swarmauri_schemaconverter_anthropic/README.md) | `from swarmauri_schemaconverter_anthropic import AnthropicSchemaConverter` |
| `swarmauri_standard.schema_converters.CohereSchemaConverter` | [swarmauri_schemaconverter_cohere](../../pkgs/40-standards/swarmauri_schemaconverter_cohere/README.md) | `from swarmauri_schemaconverter_cohere import CohereSchemaConverter` |
| `swarmauri_standard.schema_converters.GeminiSchemaConverter` | [swarmauri_schemaconverter_gemini](../../pkgs/40-standards/swarmauri_schemaconverter_gemini/README.md) | `from swarmauri_schemaconverter_gemini import GeminiSchemaConverter` |
| `swarmauri_standard.schema_converters.GroqSchemaConverter` | [swarmauri_schemaconverter_groq](../../pkgs/40-standards/swarmauri_schemaconverter_groq/README.md) | `from swarmauri_schemaconverter_groq import GroqSchemaConverter` |
| `swarmauri_standard.schema_converters.MistralSchemaConverter` | [swarmauri_schemaconverter_mistral](../../pkgs/40-standards/swarmauri_schemaconverter_mistral/README.md) | `from swarmauri_schemaconverter_mistral import MistralSchemaConverter` |
| `swarmauri_standard.schema_converters.OpenAISchemaConverter` | [swarmauri_schemaconverter_openai](../../pkgs/40-standards/swarmauri_schemaconverter_openai/README.md) | `from swarmauri_schemaconverter_openai import OpenAISchemaConverter` |
| `swarmauri_standard.schema_converters.ShuttleAISchemaConverter` | [swarmauri_schemaconverter_shuttleai](../../pkgs/40-standards/swarmauri_schemaconverter_shuttleai/README.md) | `from swarmauri_schemaconverter_shuttleai import ShuttleAISchemaConverter` |
| `swarmauri_standard.stt.GroqSTT` | [swarmauri_stt_groq](../../pkgs/40-standards/swarmauri_stt_groq/README.md) | `from swarmauri_stt_groq import GroqSTT` |
| `swarmauri_standard.stt.OpenaiSTT` | [swarmauri_stt_openai](../../pkgs/40-standards/swarmauri_stt_openai/README.md) | `from swarmauri_stt_openai import OpenaiSTT` |
| `swarmauri_standard.stt.WhisperLargeSTT` | [swarmauri_stt_whisperlarge](../../pkgs/40-standards/swarmauri_stt_whisperlarge/README.md) | `from swarmauri_stt_whisperlarge import WhisperLargeSTT` |
| `swarmauri_standard.tool_llms.AnthropicToolModel` | [swarmauri_llm_anthropic](../../pkgs/50-community/swarmauri_llm_anthropic/README.md) | `from swarmauri_llm_anthropic import AnthropicToolModel` |
| `swarmauri_standard.tool_llms.CohereToolModel` | [swarmauri_llm_cohere](../../pkgs/50-community/swarmauri_llm_cohere/README.md) | `from swarmauri_llm_cohere import CohereToolModel` |
| `swarmauri_standard.tool_llms.DeepInfraToolModel` | [swarmauri_llm_deepinfra](../../pkgs/50-community/swarmauri_llm_deepinfra/README.md) | `from swarmauri_llm_deepinfra import DeepInfraToolModel` |
| `swarmauri_standard.tool_llms.GeminiToolModel` | [swarmauri_llm_gemini](../../pkgs/50-community/swarmauri_llm_gemini/README.md) | `from swarmauri_llm_gemini import GeminiToolModel` |
| `swarmauri_standard.tool_llms.GroqToolModel` | [swarmauri_llm_groq](../../pkgs/50-community/swarmauri_llm_groq/README.md) | `from swarmauri_llm_groq import GroqToolModel` |
| `swarmauri_standard.tool_llms.MistralToolModel` | [swarmauri_llm_mistral](../../pkgs/50-community/swarmauri_llm_mistral/README.md) | `from swarmauri_llm_mistral import MistralToolModel` |
| `swarmauri_standard.tool_llms.OpenAIToolModel` | [swarmauri_llm_openai](../../pkgs/50-community/swarmauri_llm_openai/README.md) | `from swarmauri_llm_openai import OpenAIToolModel` |
| `swarmauri_standard.tool_llms.ToolLLM` | [swarmauri_toolllm_default](../../pkgs/40-standards/swarmauri_toolllm_default/README.md) | `from swarmauri_toolllm_default import ToolLLM` |
| `swarmauri_standard.toolkits.AccessibilityToolkit` | [swarmauri_toolkit_accessibility](../../pkgs/40-standards/swarmauri_toolkit_accessibility/README.md) | `from swarmauri_toolkit_accessibility import AccessibilityToolkit` |
| `swarmauri_standard.tools.AutomatedReadabilityIndexTool` | [swarmauri_tool_automatedreadabilityindex](../../pkgs/40-standards/swarmauri_tool_automatedreadabilityindex/README.md) | `from swarmauri_tool_automatedreadabilityindex import AutomatedReadabilityIndexTool` |
| `swarmauri_standard.tools.ColemanLiauIndexTool` | [swarmauri_tool_colemanliauindex](../../pkgs/40-standards/swarmauri_tool_colemanliauindex/README.md) | `from swarmauri_tool_colemanliauindex import ColemanLiauIndexTool` |
| `swarmauri_standard.tools.FleschKincaidTool` | [swarmauri_tool_fleschkincaid](../../pkgs/40-standards/swarmauri_tool_fleschkincaid/README.md) | `from swarmauri_tool_fleschkincaid import FleschKincaidTool` |
| `swarmauri_standard.tools.FleschReadingEaseTool` | [swarmauri_tool_fleschreadingease](../../pkgs/40-standards/swarmauri_tool_fleschreadingease/README.md) | `from swarmauri_tool_fleschreadingease import FleschReadingEaseTool` |
| `swarmauri_standard.tools.GunningFogTool` | [swarmauri_tool_gunningfog](../../pkgs/40-standards/swarmauri_tool_gunningfog/README.md) | `from swarmauri_tool_gunningfog import GunningFogTool` |
| `swarmauri_standard.tracing.CallableTracer` | [swarmauri_tracing](../../pkgs/40-standards/swarmauri_tracing/README.md) | `from swarmauri_tracing import CallableTracer` |
| `swarmauri_standard.tracing.ChainTracer` | [swarmauri_tracing](../../pkgs/40-standards/swarmauri_tracing/README.md) | `from swarmauri_tracing import ChainTracer` |
| `swarmauri_standard.tracing.SimpleTraceContext` | [swarmauri_tracing](../../pkgs/40-standards/swarmauri_tracing/README.md) | `from swarmauri_tracing import SimpleTraceContext` |
| `swarmauri_standard.tracing.SimpleTracer` | [swarmauri_tracing](../../pkgs/40-standards/swarmauri_tracing/README.md) | `from swarmauri_tracing import SimpleTracer` |
| `swarmauri_standard.tracing.TracedVariable` | [swarmauri_tracing](../../pkgs/40-standards/swarmauri_tracing/README.md) | `from swarmauri_tracing import TracedVariable` |
| `swarmauri_standard.tracing.VariableTracer` | [swarmauri_tracing](../../pkgs/40-standards/swarmauri_tracing/README.md) | `from swarmauri_tracing import VariableTracer` |
| `swarmauri_standard.tts.HyperbolicTTS` | [swarmauri_tts_hyperbolic](../../pkgs/40-standards/swarmauri_tts_hyperbolic/README.md) | `from swarmauri_tts_hyperbolic import HyperbolicTTS` |
| `swarmauri_standard.tts.PlayhtTTS` | [swarmauri_tts_playht_retired](../../pkgs/40-standards/swarmauri_tts_playht_retired/README.md) | `from swarmauri_tts_playht_retired import PlayhtTTS` |
| `swarmauri_standard.vlms.AnthropicVLM` | [swarmauri_llm_anthropic](../../pkgs/50-community/swarmauri_llm_anthropic/README.md) | `from swarmauri_llm_anthropic import AnthropicVLM` |
| `swarmauri_standard.vlms.FalVLM` | [swarmauri_llm_falai](../../pkgs/50-community/swarmauri_llm_falai/README.md) | `from swarmauri_llm_falai import FalVLM` |
| `swarmauri_standard.vlms.GeminiVLM` | [swarmauri_llm_gemini](../../pkgs/50-community/swarmauri_llm_gemini/README.md) | `from swarmauri_llm_gemini import GeminiVLM` |
| `swarmauri_standard.vlms.GroqVLM` | [swarmauri_llm_groq](../../pkgs/50-community/swarmauri_llm_groq/README.md) | `from swarmauri_llm_groq import GroqVLM` |
| `swarmauri_standard.vlms.HyperbolicVLM` | [swarmauri_llm_hyperbolic](../../pkgs/50-community/swarmauri_llm_hyperbolic/README.md) | `from swarmauri_llm_hyperbolic import HyperbolicVLM` |
| `swarmauri_standard.vlms.MistralVLM` | [swarmauri_llm_mistral](../../pkgs/50-community/swarmauri_llm_mistral/README.md) | `from swarmauri_llm_mistral import MistralVLM` |
| `swarmauri_standard.vlms.OpenAIVLM` | [swarmauri_llm_openai](../../pkgs/50-community/swarmauri_llm_openai/README.md) | `from swarmauri_llm_openai import OpenAIVLM` |
