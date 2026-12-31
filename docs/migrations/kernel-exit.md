# Migrating off the standard kernel

Install only the components you use. For existing facade applications, the standard extra selects the standalone distributions. The old kernel distribution and import namespace have been removed. Old serialized Python class paths need migration. Registered type names remain available when their adapters are installed.

## Imports

The following table maps old module suffixes under swarmauri_standard to their owners.

| Former module | New module |
| --- | --- |
| conversations.Conversation | swarmauri_conversation_default.Conversation |
| conversations.MaxSizeConversation | swarmauri_conversation_maxsize.MaxSizeConversation |
| conversations.MaxSystemContextConversation | swarmauri_conversation_maxsystemcontext.MaxSystemContextConversation |
| conversations.SessionCacheConversation | swarmauri_conversation_sessioncache.SessionCacheConversation |
| decorators.deprecate | swarmauri_reflection.deprecate |
| decorators.maybe_async | swarmauri_reflection.maybe_async |
| decorators.tool_decorator | swarmauri_tool_dynamic.tool_decorator |
| exceptions.IndexErrorWithContext | swarmauri_conversation_maxsystemcontext.errors.IndexErrorWithContext |
| factories.AgentFactory | swarmauri_factory_agent.AgentFactory |
| factories.Factory | swarmauri_factory_resource.Factory |
| key_providers | swarmauri_keyprovider_inmemory |
| key_providers.InMemoryKeyProvider | swarmauri_keyprovider_inmemory.InMemoryKeyProvider |
| messages.AgentMessage | swarmauri_message_agent.AgentMessage |
| messages.AnswerMessage | swarmauri_message_answer.AnswerMessage |
| messages.FunctionMessage | swarmauri_message_function.FunctionMessage |
| messages.HumanMessage | swarmauri_message_human.HumanMessage |
| messages.QuestionMessage | swarmauri_message_question.QuestionMessage |
| messages.SystemMessage | swarmauri_message_system.SystemMessage |
| metrics.HammingMetric | swarmauri_metric_hamming.legacy |
| toolkits.Toolkit | swarmauri_toolkit_default.Toolkit |
| tools.AdditionTool | swarmauri_tool_addition.AdditionTool |
| tools.CalculatorTool | swarmauri_tool_calculator.CalculatorTool |
| tools.CodeExtractorTool | swarmauri_tool_codeextractor.CodeExtractorTool |
| tools.CodeInterpreterTool | swarmauri_tool_codeinterpreter.CodeInterpreterTool |
| tools.ImportMemoryModuleTool | swarmauri_tool_importmemorymodule.ImportMemoryModuleTool |
| tools.JSONRequestsTool | swarmauri_tool_jsonrequests.JSONRequestsTool |
| tools.Parameter | swarmauri_parameter_default.Parameter |
| tools.RequestsTool | swarmauri_tool_jsonrequests.JSONRequestsTool |
| tools.TemperatureConverterTool | swarmauri_tool_temperatureconverter.TemperatureConverterTool |
| tools.ToolBase | swarmauri_base.tools.ToolBase |
| tools.ToolExecutor | swarmauri_toolexecutor_default.ToolExecutor |
| utils._get_subclasses | swarmauri_reflection._get_subclasses |
| utils._lazy_import | swarmauri_reflection._lazy_import |
| utils.apply_metaclass | swarmauri_reflection.apply_metaclass |
| utils.base64_encoder | swarmauri_utils_image.base64_encoder |
| utils.base64_to_file_path | swarmauri_utils_image.base64_to_file_path |
| utils.base64_to_in_memory_img | swarmauri_utils_image.base64_to_in_memory_img |
| utils.decorate | swarmauri_reflection.decorate |
| utils.duration_manager | swarmauri_tracing.timing |
| utils.file_path_to_base64 | swarmauri_utils_image.file_path_to_base64 |
| utils.file_path_to_in_memory_img | swarmauri_utils_image.file_path_to_in_memory_img |
| utils.get_class_hash | swarmauri_reflection.get_class_hash |
| utils.img_url_to_base64 | swarmauri_utils_image.img_url_to_base64 |
| utils.img_url_to_file_path | swarmauri_utils_image.img_url_to_file_path |
| utils.img_url_to_in_memory_img | swarmauri_utils_image.img_url_to_in_memory_img |
| utils.in_memory_img_to_base64 | swarmauri_utils_image.in_memory_img_to_base64 |
| utils.in_memory_img_to_file_path | swarmauri_utils_image.in_memory_img_to_file_path |
| utils.json_validator | swarmauri_reflection.json_validator |
| utils.load_documents_from_folder | swarmauri_document_default.load_documents_from_folder |
| utils.load_documents_from_json | swarmauri_document_default.load_documents_from_json |
| utils.memoize | swarmauri_reflection.memoize |
| utils.method_signature_extractor_decorator | swarmauri_reflection.method_signature_extractor_decorator |
| utils.print_notebook_metadata | swarmauri_reflection.print_notebook_metadata |
| utils.provider_chat_transport | swarmauri_inference_chatcompletions.provider for prediction and streaming, swarmauri_schemaconverter_chatcompletions.payloads for message and request conversion |
| utils.sql_log | swarmauri_reflection.sql_log |
| utils.timeout_wrapper | swarmauri_tests_support.timeout_wrapper |
| utils.tool_decorator | swarmauri_tool_dynamic.tool_decorator |

## Behavior changes

Use swarmauri_tool_subprocess for typed subprocess results. Adapt callers expecting plain strings. Both former JSON request paths use the origin-restricted implementation. Supply explicit allowlists. HTTP manifests can reference only previously registered tools. Import trusted tools at startup before hydrating a manifest. Do not load code named by an untrusted manifest.

The weather stub and desktop test launcher are examples without discovery entries. Function decorators share the dynamic tool owner. Explicitly select local attachments with HumanMessage.from_image_file. Message decoding performs no file I/O. Use swarmauri_values.messages for portable transcripts.

Use the concrete ToolExecutor for worker state, cancellation and shutdown. Call close or use its context manager. Use Pipeline and Program from their default packages instead of instantiating the abstract family bases. See values.md for binary encoding and the difference between data and registered compatibility adapters.

Identity provider clients now import `RetryingAsyncClient` from `swarmauri_retry_http`. The base layer no longer selects an HTTP retry implementation.

Use `swarmauri_logger_default.Logger`, `swarmauri_loggerhandler_stream.StreamLoggingHandler` and `swarmauri_loggerformatter_logger.LoggerFormatter` for concrete logging. Logger, handler and formatter bases remain abstract. Their shared ObserveBase avoids recursively constructing a logger in LoggerMixin. Explicitly import configured handlers and formatters before restoring serialized loggers.

Skill tools now consume `swarmauri_core.skills.ISkillCatalog`. Applications can supply their own catalog or import `SkillCatalog` from `swarmauri_toolkit_skillset`. The toolkit owns the in-memory activation state and tool factories.

Browser pages and contexts now inherit `BrowserPageBase` and `BrowserContextBase` from `swarmauri_base.browsers`. Session providers that pass a client and identifier to the context constructor use `SessionBrowserContextBase` from `swarmauri_base.browsers.SessionBrowserBase`. Create live handles through the provider. Serialized component metadata cannot reconnect a session.

The unused `cipher_suites.types.LintIssue` declaration is retired. The public cipher suite lint contract still returns a sequence of strings.
