# Migrating standalone components

Install each distribution you use and replace old imports. The kernel no longer re-exports these components. Update configuration strings, mock targets and serialized Python module paths too. Existing pickles that refer to removed modules need migration in their original environment before upgrading.

## From a checkout

From the repository root, run the example in its package environment. The workspace resolves local dependencies before publication.

~~~sh
cd pkgs
uv run --package swarmauri_norm_generallp --directory 40-standards/swarmauri_norm_generallp python -c "from swarmauri_norm_generallp import GeneralLpNorm; print(GeneralLpNorm(p=2))"
~~~

After publication, install the distribution listed below using uv pip install or pip install. Declare it in your own project dependencies.

## Replacing MiscMeasurement

Choose a measurement by the former result key. Call it with a list or pandas Series. Each call returns a scalar and stores it in .value. To rebuild a summary, call each measurement on the same input and assemble the dictionary in the caller. Remove the metric_type argument.

| Former result key | Distribution | Direct import |
| --- | --- | --- |
| `sum` | [swarmauri_measurement_sum](../../40-standards/swarmauri_measurement_sum/README.md) | `from swarmauri_measurement_sum import SumMeasurement` |
| `minimum` | [swarmauri_measurement_minimum](../../40-standards/swarmauri_measurement_minimum/README.md) | `from swarmauri_measurement_minimum import MinimumMeasurement` |
| `maximum` | [swarmauri_measurement_maximum](../../40-standards/swarmauri_measurement_maximum/README.md) | `from swarmauri_measurement_maximum import MaximumMeasurement` |
| `min_length` | [swarmauri_measurement_minimumlength](../../40-standards/swarmauri_measurement_minimumlength/README.md) | `from swarmauri_measurement_minimumlength import MinimumLengthMeasurement` |
| `max_length` | [swarmauri_measurement_maximumlength](../../40-standards/swarmauri_measurement_maximumlength/README.md) | `from swarmauri_measurement_maximumlength import MaximumLengthMeasurement` |

## Import map

| Former module | Distribution | Direct import |
| --- | --- | --- |
| `swarmauri_standard.chains.CallableChain` | [swarmauri_chain_callable](../../40-standards/swarmauri_chain_callable/README.md) | `from swarmauri_chain_callable import CallableChain` |
| `swarmauri_standard.chains.ChainStep` | [swarmauri_chain_chainstep](../../40-standards/swarmauri_chain_chainstep/README.md) | `from swarmauri_chain_chainstep import ChainStep` |
| `swarmauri_standard.chains.ContextChain` | [swarmauri_chain_context](../../40-standards/swarmauri_chain_context/README.md) | `from swarmauri_chain_context import ContextChain` |
| `swarmauri_standard.chains.PromptContextChain` | [swarmauri_chain_promptcontext](../../40-standards/swarmauri_chain_promptcontext/README.md) | `from swarmauri_chain_promptcontext import PromptContextChain` |
| `swarmauri_standard.chunkers.DelimiterBasedChunker` | [swarmauri_chunker_delimiterbased](../../40-standards/swarmauri_chunker_delimiterbased/README.md) | `from swarmauri_chunker_delimiterbased import DelimiterBasedChunker` |
| `swarmauri_standard.chunkers.FixedLengthChunker` | [swarmauri_chunker_fixedlength](../../40-standards/swarmauri_chunker_fixedlength/README.md) | `from swarmauri_chunker_fixedlength import FixedLengthChunker` |
| `swarmauri_standard.chunkers.MdSnippetChunker` | [swarmauri_chunker_mdsnippet](../../40-standards/swarmauri_chunker_mdsnippet/README.md) | `from swarmauri_chunker_mdsnippet import MdSnippetChunker` |
| `swarmauri_standard.chunkers.SentenceChunker` | [swarmauri_chunker_sentence](../../40-standards/swarmauri_chunker_sentence/README.md) | `from swarmauri_chunker_sentence import SentenceChunker` |
| `swarmauri_standard.chunkers.SlidingWindowChunker` | [swarmauri_chunker_slidingwindow](../../40-standards/swarmauri_chunker_slidingwindow/README.md) | `from swarmauri_chunker_slidingwindow import SlidingWindowChunker` |
| `swarmauri_standard.dataconnectors.GoogleDriveDataConnector` | [swarmauri_dataconnector_googledrive](../../40-standards/swarmauri_dataconnector_googledrive/README.md) | `from swarmauri_dataconnector_googledrive import GoogleDriveDataConnector` |
| `swarmauri_standard.documents.Document` | [swarmauri_document_default](../../30-standard-kernel/swarmauri_document_default/README.md) | `from swarmauri_document_default import Document` |
| `swarmauri_standard.embeddings.CohereEmbedding` | [swarmauri_embedding_cohere](../../40-standards/swarmauri_embedding_cohere/README.md) | `from swarmauri_embedding_cohere import CohereEmbedding` |
| `swarmauri_standard.embeddings.GeminiEmbedding` | [swarmauri_embedding_gemini](../../40-standards/swarmauri_embedding_gemini/README.md) | `from swarmauri_embedding_gemini import GeminiEmbedding` |
| `swarmauri_standard.embeddings.MistralEmbedding` | [swarmauri_embedding_mistral](../../40-standards/swarmauri_embedding_mistral/README.md) | `from swarmauri_embedding_mistral import MistralEmbedding` |
| `swarmauri_standard.embeddings.OpenAIEmbedding` | [swarmauri_embedding_openai](../../40-standards/swarmauri_embedding_openai/README.md) | `from swarmauri_embedding_openai import OpenAIEmbedding` |
| `swarmauri_standard.embeddings.TfidfEmbedding` | [swarmauri_embedding_local_tfidf](../../40-standards/swarmauri_embedding_local_tfidf/README.md) | `from swarmauri_embedding_local_tfidf import TfidfEmbedding` |
| `swarmauri_standard.embeddings.VoyageEmbedding` | [swarmauri_embedding_voyage](../../40-standards/swarmauri_embedding_voyage/README.md) | `from swarmauri_embedding_voyage import VoyageEmbedding` |
| `swarmauri_standard.evaluator_pools.EvaluatorPool` | [swarmauri_evaluatorpool_default](../../40-standards/swarmauri_evaluatorpool_default/README.md) | `from swarmauri_evaluatorpool_default import EvaluatorPool` |
| `swarmauri_standard.evaluator_results.EvalResult` | [swarmauri_evaluatorresult_evalresult](../../40-standards/swarmauri_evaluatorresult_evalresult/README.md) | `from swarmauri_evaluatorresult_evalresult import EvalResult` |
| `swarmauri_standard.image_gens.BlackForestImgGenModel` | [swarmauri_imagegen_blackforest](../../40-standards/swarmauri_imagegen_blackforest/README.md) | `from swarmauri_imagegen_blackforest import BlackForestImgGenModel` |
| `swarmauri_standard.image_gens.DeepInfraImgGenModel` | [swarmauri_imagegen_deepinfra](../../40-standards/swarmauri_imagegen_deepinfra/README.md) | `from swarmauri_imagegen_deepinfra import DeepInfraImgGenModel` |
| `swarmauri_standard.image_gens.FalAIImgGenModel` | [swarmauri_imagegen_falai](../../40-standards/swarmauri_imagegen_falai/README.md) | `from swarmauri_imagegen_falai import FalAIImgGenModel` |
| `swarmauri_standard.image_gens.HyperbolicImgGenModel` | [swarmauri_imagegen_hyperbolic](../../40-standards/swarmauri_imagegen_hyperbolic/README.md) | `from swarmauri_imagegen_hyperbolic import HyperbolicImgGenModel` |
| `swarmauri_standard.image_gens.OpenAIImgGenModel` | [swarmauri_imagegen_openai](../../40-standards/swarmauri_imagegen_openai/README.md) | `from swarmauri_imagegen_openai import OpenAIImgGenModel` |
| `swarmauri_standard.inner_products.EuclideanInnerProduct` | [swarmauri_innerproduct_euclidean](../../40-standards/swarmauri_innerproduct_euclidean/README.md) | `from swarmauri_innerproduct_euclidean import EuclideanInnerProduct` |
| `swarmauri_standard.inner_products.FrobeniusComplexInnerProduct` | [swarmauri_innerproduct_frobeniuscomplex](../../40-standards/swarmauri_innerproduct_frobeniuscomplex/README.md) | `from swarmauri_innerproduct_frobeniuscomplex import FrobeniusComplexInnerProduct` |
| `swarmauri_standard.inner_products.FrobeniusRealInnerProduct` | [swarmauri_innerproduct_frobeniusreal](../../40-standards/swarmauri_innerproduct_frobeniusreal/README.md) | `from swarmauri_innerproduct_frobeniusreal import FrobeniusRealInnerProduct` |
| `swarmauri_standard.inner_products.HermitianInnerProduct` | [swarmauri_innerproduct_hermitian](../../40-standards/swarmauri_innerproduct_hermitian/README.md) | `from swarmauri_innerproduct_hermitian import HermitianInnerProduct` |
| `swarmauri_standard.inner_products.RKHSInnerProduct` | [swarmauri_innerproduct_rkhs](../../40-standards/swarmauri_innerproduct_rkhs/README.md) | `from swarmauri_innerproduct_rkhs import RKHSInnerProduct` |
| `swarmauri_standard.inner_products.SobolevH1InnerProduct` | [swarmauri_innerproduct_sobolevh1](../../40-standards/swarmauri_innerproduct_sobolevh1/README.md) | `from swarmauri_innerproduct_sobolevh1 import SobolevH1InnerProduct` |
| `swarmauri_standard.inner_products.TraceFormWeightedInnerProduct` | [swarmauri_innerproduct_traceformweighted](../../40-standards/swarmauri_innerproduct_traceformweighted/README.md) | `from swarmauri_innerproduct_traceformweighted import TraceFormWeightedInnerProduct` |
| `swarmauri_standard.inner_products.WeightedL2InnerProduct` | [swarmauri_innerproduct_weightedl2](../../40-standards/swarmauri_innerproduct_weightedl2/README.md) | `from swarmauri_innerproduct_weightedl2 import WeightedL2InnerProduct` |
| `swarmauri_standard.logger_formatters.BorderFormatter` | [swarmauri_loggerformatter_border](../../40-standards/swarmauri_loggerformatter_border/README.md) | `from swarmauri_loggerformatter_border import BorderFormatter` |
| `swarmauri_standard.logger_formatters.ColorFormatter` | [swarmauri_loggerformatter_color](../../40-standards/swarmauri_loggerformatter_color/README.md) | `from swarmauri_loggerformatter_color import ColorFormatter` |
| `swarmauri_standard.logger_formatters.ContextualFormatter` | [swarmauri_loggerformatter_contextual](../../40-standards/swarmauri_loggerformatter_contextual/README.md) | `from swarmauri_loggerformatter_contextual import ContextualFormatter` |
| `swarmauri_standard.logger_formatters.HTMLFormatter` | [swarmauri_loggerformatter_html](../../40-standards/swarmauri_loggerformatter_html/README.md) | `from swarmauri_loggerformatter_html import HTMLFormatter` |
| `swarmauri_standard.logger_formatters.IndentedFormatter` | [swarmauri_loggerformatter_indented](../../40-standards/swarmauri_loggerformatter_indented/README.md) | `from swarmauri_loggerformatter_indented import IndentedFormatter` |
| `swarmauri_standard.logger_formatters.JSONFormatter` | [swarmauri_loggerformatter_json](../../40-standards/swarmauri_loggerformatter_json/README.md) | `from swarmauri_loggerformatter_json import JSONFormatter` |
| `swarmauri_standard.logger_formatters.KeyValueFormatter` | [swarmauri_loggerformatter_keyvalue](../../40-standards/swarmauri_loggerformatter_keyvalue/README.md) | `from swarmauri_loggerformatter_keyvalue import KeyValueFormatter` |
| `swarmauri_standard.logger_formatters.LoggerFormatter` | [swarmauri_loggerformatter_logger](../../40-standards/swarmauri_loggerformatter_logger/README.md) | `from swarmauri_loggerformatter_logger import LoggerFormatter` |
| `swarmauri_standard.logger_formatters.MultilineFormatter` | [swarmauri_loggerformatter_multiline](../../40-standards/swarmauri_loggerformatter_multiline/README.md) | `from swarmauri_loggerformatter_multiline import MultilineFormatter` |
| `swarmauri_standard.logger_handlers.EmailLoggingHandler` | [swarmauri_loggerhandler_email](../../40-standards/swarmauri_loggerhandler_email/README.md) | `from swarmauri_loggerhandler_email import EmailLoggingHandler` |
| `swarmauri_standard.logger_handlers.FileLoggingHandler` | [swarmauri_loggerhandler_file](../../40-standards/swarmauri_loggerhandler_file/README.md) | `from swarmauri_loggerhandler_file import FileLoggingHandler` |
| `swarmauri_standard.logger_handlers.HTTPLoggingHandler` | [swarmauri_loggerhandler_http](../../40-standards/swarmauri_loggerhandler_http/README.md) | `from swarmauri_loggerhandler_http import HTTPLoggingHandler` |
| `swarmauri_standard.logger_handlers.HTTPSLoggingHandler` | [swarmauri_loggerhandler_https](../../40-standards/swarmauri_loggerhandler_https/README.md) | `from swarmauri_loggerhandler_https import HTTPSLoggingHandler` |
| `swarmauri_standard.logger_handlers.MemoryLoggingHandler` | [swarmauri_loggerhandler_memory](../../40-standards/swarmauri_loggerhandler_memory/README.md) | `from swarmauri_loggerhandler_memory import MemoryLoggingHandler` |
| `swarmauri_standard.logger_handlers.NullLoggingHandler` | [swarmauri_loggerhandler_null](../../40-standards/swarmauri_loggerhandler_null/README.md) | `from swarmauri_loggerhandler_null import NullLoggingHandler` |
| `swarmauri_standard.logger_handlers.QueueLoggingHandler` | [swarmauri_loggerhandler_queue](../../40-standards/swarmauri_loggerhandler_queue/README.md) | `from swarmauri_loggerhandler_queue import QueueLoggingHandler` |
| `swarmauri_standard.logger_handlers.RichLoggingHandler` | [swarmauri_loggerhandler_rich](../../40-standards/swarmauri_loggerhandler_rich/README.md) | `from swarmauri_loggerhandler_rich import RichLoggingHandler` |
| `swarmauri_standard.logger_handlers.RotatingFileLoggingHandler` | [swarmauri_loggerhandler_rotatingfile](../../40-standards/swarmauri_loggerhandler_rotatingfile/README.md) | `from swarmauri_loggerhandler_rotatingfile import RotatingFileLoggingHandler` |
| `swarmauri_standard.logger_handlers.StreamLoggingHandler` | [swarmauri_loggerhandler_stream](../../40-standards/swarmauri_loggerhandler_stream/README.md) | `from swarmauri_loggerhandler_stream import StreamLoggingHandler` |
| `swarmauri_standard.logger_handlers.SysLogLoggingHandler` | [swarmauri_loggerhandler_syslog](../../40-standards/swarmauri_loggerhandler_syslog/README.md) | `from swarmauri_loggerhandler_syslog import SysLogLoggingHandler` |
| `swarmauri_standard.logger_handlers.TimedRotatingFileLoggingHandler` | [swarmauri_loggerhandler_timedrotatingfile](../../40-standards/swarmauri_loggerhandler_timedrotatingfile/README.md) | `from swarmauri_loggerhandler_timedrotatingfile import TimedRotatingFileLoggingHandler` |
| `swarmauri_standard.loggers.Logger` | [swarmauri_logger_default](../../40-standards/swarmauri_logger_default/README.md) | `from swarmauri_logger_default import Logger` |
| `swarmauri_standard.measurements.CompletenessMeasurement` | [swarmauri_measurement_completeness](../../40-standards/swarmauri_measurement_completeness/README.md) | `from swarmauri_measurement_completeness import CompletenessMeasurement` |
| `swarmauri_standard.measurements.DistinctivenessMeasurement` | [swarmauri_measurement_distinctiveness](../../40-standards/swarmauri_measurement_distinctiveness/README.md) | `from swarmauri_measurement_distinctiveness import DistinctivenessMeasurement` |
| `swarmauri_standard.measurements.FirstImpressionMeasurement` | [swarmauri_measurement_firstimpression](../../40-standards/swarmauri_measurement_firstimpression/README.md) | `from swarmauri_measurement_firstimpression import FirstImpressionMeasurement` |
| `swarmauri_standard.measurements.MeanMeasurement` | [swarmauri_measurement_mean](../../40-standards/swarmauri_measurement_mean/README.md) | `from swarmauri_measurement_mean import MeanMeasurement` |
| `swarmauri_standard.measurements.MissingnessMeasurement` | [swarmauri_measurement_missingness](../../40-standards/swarmauri_measurement_missingness/README.md) | `from swarmauri_measurement_missingness import MissingnessMeasurement` |
| `swarmauri_standard.measurements.PatternMatchingMeasurement` | [swarmauri_measurement_patternmatching](../../40-standards/swarmauri_measurement_patternmatching/README.md) | `from swarmauri_measurement_patternmatching import PatternMatchingMeasurement` |
| `swarmauri_standard.measurements.RatioOfSumsMeasurement` | [swarmauri_measurement_ratioofsums](../../40-standards/swarmauri_measurement_ratioofsums/README.md) | `from swarmauri_measurement_ratioofsums import RatioOfSumsMeasurement` |
| `swarmauri_standard.measurements.StaticMeasurement` | [swarmauri_measurement_static](../../40-standards/swarmauri_measurement_static/README.md) | `from swarmauri_measurement_static import StaticMeasurement` |
| `swarmauri_standard.measurements.UniquenessMeasurement` | [swarmauri_measurement_uniqueness](../../40-standards/swarmauri_measurement_uniqueness/README.md) | `from swarmauri_measurement_uniqueness import UniquenessMeasurement` |
| `swarmauri_standard.measurements.ZeroMeasurement` | [swarmauri_measurement_zero](../../40-standards/swarmauri_measurement_zero/README.md) | `from swarmauri_measurement_zero import ZeroMeasurement` |
| `swarmauri_standard.metrics.AbsoluteValueMetric` | [swarmauri_metric_absolutevalue](../../40-standards/swarmauri_metric_absolutevalue/README.md) | `from swarmauri_metric_absolutevalue import AbsoluteValueMetric` |
| `swarmauri_standard.metrics.DiscreteMetric` | [swarmauri_metric_discrete](../../40-standards/swarmauri_metric_discrete/README.md) | `from swarmauri_metric_discrete import DiscreteMetric` |
| `swarmauri_standard.metrics.EuclideanMetric` | [swarmauri_metric_euclidean](../../40-standards/swarmauri_metric_euclidean/README.md) | `from swarmauri_metric_euclidean import EuclideanMetric` |
| `swarmauri_standard.metrics.FrobeniusMetric` | [swarmauri_metric_frobenius](../../40-standards/swarmauri_metric_frobenius/README.md) | `from swarmauri_metric_frobenius import FrobeniusMetric` |
| `swarmauri_standard.metrics.LevenshteinMetric` | [swarmauri_metric_levenshtein](../../40-standards/swarmauri_metric_levenshtein/README.md) | `from swarmauri_metric_levenshtein import LevenshteinMetric` |
| `swarmauri_standard.metrics.LpMetric` | [swarmauri_metric_lp](../../40-standards/swarmauri_metric_lp/README.md) | `from swarmauri_metric_lp import LpMetric` |
| `swarmauri_standard.metrics.SobolevMetric` | [swarmauri_metric_sobolev](../../40-standards/swarmauri_metric_sobolev/README.md) | `from swarmauri_metric_sobolev import SobolevMetric` |
| `swarmauri_standard.metrics.SupremumMetric` | [swarmauri_metric_supremum](../../40-standards/swarmauri_metric_supremum/README.md) | `from swarmauri_metric_supremum import SupremumMetric` |
| `swarmauri_standard.norms.GeneralLpNorm` | [swarmauri_norm_generallp](../../40-standards/swarmauri_norm_generallp/README.md) | `from swarmauri_norm_generallp import GeneralLpNorm` |
| `swarmauri_standard.norms.L1ManhattanNorm` | [swarmauri_norm_l1manhattan](../../40-standards/swarmauri_norm_l1manhattan/README.md) | `from swarmauri_norm_l1manhattan import L1ManhattanNorm` |
| `swarmauri_standard.norms.L2EuclideanNorm` | [swarmauri_norm_l2euclidean](../../40-standards/swarmauri_norm_l2euclidean/README.md) | `from swarmauri_norm_l2euclidean import L2EuclideanNorm` |
| `swarmauri_standard.norms.LInfNorm` | [swarmauri_norm_linf](../../40-standards/swarmauri_norm_linf/README.md) | `from swarmauri_norm_linf import LInfNorm` |
| `swarmauri_standard.norms.SobolevNorm` | [swarmauri_norm_sobolev](../../40-standards/swarmauri_norm_sobolev/README.md) | `from swarmauri_norm_sobolev import SobolevNorm` |
| `swarmauri_standard.norms.SupremumComplexNorm` | [swarmauri_norm_supremumcomplex](../../40-standards/swarmauri_norm_supremumcomplex/README.md) | `from swarmauri_norm_supremumcomplex import SupremumComplexNorm` |
| `swarmauri_standard.parsers.CSVParser` | [swarmauri_parser_csv](../../40-standards/swarmauri_parser_csv/README.md) | `from swarmauri_parser_csv import CSVParser` |
| `swarmauri_standard.parsers.HTMLTagStripParser` | [swarmauri_parser_htmltagstrip](../../40-standards/swarmauri_parser_htmltagstrip/README.md) | `from swarmauri_parser_htmltagstrip import HTMLTagStripParser` |
| `swarmauri_standard.parsers.Md2HtmlParser` | [swarmauri_parser_md2html](../../40-standards/swarmauri_parser_md2html/README.md) | `from swarmauri_parser_md2html import Md2HtmlParser` |
| `swarmauri_standard.parsers.OpenAPISpecParser` | [swarmauri_parser_openapispec](../../40-standards/swarmauri_parser_openapispec/README.md) | `from swarmauri_parser_openapispec import OpenAPISpecParser` |
| `swarmauri_standard.parsers.PhoneNumberExtractorParser` | [swarmauri_parser_phonenumberextractor](../../40-standards/swarmauri_parser_phonenumberextractor/README.md) | `from swarmauri_parser_phonenumberextractor import PhoneNumberExtractorParser` |
| `swarmauri_standard.parsers.PythonParser` | [swarmauri_parser_python](../../40-standards/swarmauri_parser_python/README.md) | `from swarmauri_parser_python import PythonParser` |
| `swarmauri_standard.parsers.RegExParser` | [swarmauri_parser_regex](../../40-standards/swarmauri_parser_regex/README.md) | `from swarmauri_parser_regex import RegExParser` |
| `swarmauri_standard.parsers.URLExtractorParser` | [swarmauri_parser_urlextractor](../../40-standards/swarmauri_parser_urlextractor/README.md) | `from swarmauri_parser_urlextractor import URLExtractorParser` |
| `swarmauri_standard.parsers.XMLParser` | [swarmauri_parser_xml](../../40-standards/swarmauri_parser_xml/README.md) | `from swarmauri_parser_xml import XMLParser` |
| `swarmauri_standard.pipelines.Pipeline` | [swarmauri_pipeline_default](../../40-standards/swarmauri_pipeline_default/README.md) | `from swarmauri_pipeline_default import Pipeline` |
| `swarmauri_standard.programs.Program` | [swarmauri_program_default](../../40-standards/swarmauri_program_default/README.md) | `from swarmauri_program_default import Program` |
| `swarmauri_standard.prompt_templates.PromptTemplate` | [swarmauri_prompttemplate_default](../../40-standards/swarmauri_prompttemplate_default/README.md) | `from swarmauri_prompttemplate_default import PromptTemplate` |
| `swarmauri_standard.prompts.Prompt` | [swarmauri_prompt_default](../../40-standards/swarmauri_prompt_default/README.md) | `from swarmauri_prompt_default import Prompt` |
| `swarmauri_standard.prompts.PromptGenerator` | [swarmauri_prompt_promptgenerator](../../40-standards/swarmauri_prompt_promptgenerator/README.md) | `from swarmauri_prompt_promptgenerator import PromptGenerator` |
| `swarmauri_standard.prompts.PromptMatrix` | [swarmauri_prompt_promptmatrix](../../40-standards/swarmauri_prompt_promptmatrix/README.md) | `from swarmauri_prompt_promptmatrix import PromptMatrix` |
| `swarmauri_standard.pseudometrics.EquivalenceRelationPseudometric` | [swarmauri_pseudometric_equivalencerelation](../../40-standards/swarmauri_pseudometric_equivalencerelation/README.md) | `from swarmauri_pseudometric_equivalencerelation import EquivalenceRelationPseudometric` |
| `swarmauri_standard.pseudometrics.FunctionDifferencePseudometric` | [swarmauri_pseudometric_functiondifference](../../40-standards/swarmauri_pseudometric_functiondifference/README.md) | `from swarmauri_pseudometric_functiondifference import FunctionDifferencePseudometric` |
| `swarmauri_standard.pseudometrics.LpPseudometric` | [swarmauri_pseudometric_lp](../../40-standards/swarmauri_pseudometric_lp/README.md) | `from swarmauri_pseudometric_lp import LpPseudometric` |
| `swarmauri_standard.pseudometrics.ProjectionPseudometricR2` | [swarmauri_pseudometric_projectionpseudometricr2](../../40-standards/swarmauri_pseudometric_projectionpseudometricr2/README.md) | `from swarmauri_pseudometric_projectionpseudometricr2 import ProjectionPseudometricR2` |
| `swarmauri_standard.pseudometrics.ZeroPseudometric` | [swarmauri_pseudometric_zero](../../40-standards/swarmauri_pseudometric_zero/README.md) | `from swarmauri_pseudometric_zero import ZeroPseudometric` |
| `swarmauri_standard.rate_limits.TokenBucketRateLimit` | [swarmauri_ratelimit_tokenbucket](../../40-standards/swarmauri_ratelimit_tokenbucket/README.md) | `from swarmauri_ratelimit_tokenbucket import TokenBucketRateLimit` |
| `swarmauri_standard.seminorms.CoordinateProjectionSeminorm` | [swarmauri_seminorm_coordinateprojection](../../40-standards/swarmauri_seminorm_coordinateprojection/README.md) | `from swarmauri_seminorm_coordinateprojection import CoordinateProjectionSeminorm` |
| `swarmauri_standard.seminorms.LpSeminorm` | [swarmauri_seminorm_lp](../../40-standards/swarmauri_seminorm_lp/README.md) | `from swarmauri_seminorm_lp import LpSeminorm` |
| `swarmauri_standard.seminorms.PartialSumSeminorm` | [swarmauri_seminorm_partialsum](../../40-standards/swarmauri_seminorm_partialsum/README.md) | `from swarmauri_seminorm_partialsum import PartialSumSeminorm` |
| `swarmauri_standard.seminorms.PointEvaluationSeminorm` | [swarmauri_seminorm_pointevaluation](../../40-standards/swarmauri_seminorm_pointevaluation/README.md) | `from swarmauri_seminorm_pointevaluation import PointEvaluationSeminorm` |
| `swarmauri_standard.seminorms.TraceSeminorm` | [swarmauri_seminorm_trace](../../40-standards/swarmauri_seminorm_trace/README.md) | `from swarmauri_seminorm_trace import TraceSeminorm` |
| `swarmauri_standard.seminorms.ZeroSeminorm` | [swarmauri_seminorm_zero](../../40-standards/swarmauri_seminorm_zero/README.md) | `from swarmauri_seminorm_zero import ZeroSeminorm` |
| `swarmauri_standard.service_registries.ServiceRegistry` | [swarmauri_serviceregistry_default](../../40-standards/swarmauri_serviceregistry_default/README.md) | `from swarmauri_serviceregistry_default import ServiceRegistry` |
| `swarmauri_standard.similarities.BhattacharyyaCoefficientSimilarity` | [swarmauri_similarity_bhattacharyyacoefficient](../../40-standards/swarmauri_similarity_bhattacharyyacoefficient/README.md) | `from swarmauri_similarity_bhattacharyyacoefficient import BhattacharyyaCoefficientSimilarity` |
| `swarmauri_standard.similarities.BrayCurtisSimilarity` | [swarmauri_similarity_braycurtis](../../40-standards/swarmauri_similarity_braycurtis/README.md) | `from swarmauri_similarity_braycurtis import BrayCurtisSimilarity` |
| `swarmauri_standard.similarities.CosineSimilarity` | [swarmauri_similarity_cosine](../../40-standards/swarmauri_similarity_cosine/README.md) | `from swarmauri_similarity_cosine import CosineSimilarity` |
| `swarmauri_standard.similarities.DiceSimilarity` | [swarmauri_similarity_dice](../../40-standards/swarmauri_similarity_dice/README.md) | `from swarmauri_similarity_dice import DiceSimilarity` |
| `swarmauri_standard.similarities.GaussianRBFSimilarity` | [swarmauri_similarity_gaussianrbf](../../40-standards/swarmauri_similarity_gaussianrbf/README.md) | `from swarmauri_similarity_gaussianrbf import GaussianRBFSimilarity` |
| `swarmauri_standard.similarities.HellingerAffinitySimilarity` | [swarmauri_similarity_hellingeraffinity](../../40-standards/swarmauri_similarity_hellingeraffinity/README.md) | `from swarmauri_similarity_hellingeraffinity import HellingerAffinitySimilarity` |
| `swarmauri_standard.similarities.JaccardIndexSimilarity` | [swarmauri_similarity_jaccardindex](../../40-standards/swarmauri_similarity_jaccardindex/README.md) | `from swarmauri_similarity_jaccardindex import JaccardIndexSimilarity` |
| `swarmauri_standard.similarities.OverlapCoefficientSimilarity` | [swarmauri_similarity_overlapcoefficient](../../40-standards/swarmauri_similarity_overlapcoefficient/README.md) | `from swarmauri_similarity_overlapcoefficient import OverlapCoefficientSimilarity` |
| `swarmauri_standard.similarities.TanimotoSimilarity` | [swarmauri_similarity_tanimoto](../../40-standards/swarmauri_similarity_tanimoto/README.md) | `from swarmauri_similarity_tanimoto import TanimotoSimilarity` |
| `swarmauri_standard.similarities.TriangleCosineSimilarity` | [swarmauri_similarity_trianglecosine](../../40-standards/swarmauri_similarity_trianglecosine/README.md) | `from swarmauri_similarity_trianglecosine import TriangleCosineSimilarity` |
| `swarmauri_standard.state.DictState` | [swarmauri_state_dict](../../40-standards/swarmauri_state_dict/README.md) | `from swarmauri_state_dict import DictState` |
| `swarmauri_standard.swarms.Swarm` | [swarmauri_swarm_default](../../40-standards/swarmauri_swarm_default/README.md) | `from swarmauri_swarm_default import Swarm` |
| `swarmauri_standard.task_mgmt_strategies.RoundRobinStrategy` | [swarmauri_taskstrategy_roundrobin](../../40-standards/swarmauri_taskstrategy_roundrobin/README.md) | `from swarmauri_taskstrategy_roundrobin import RoundRobinStrategy` |
| `swarmauri_standard.transports.PubSubTransport` | [swarmauri_transport_pubsub](../../40-standards/swarmauri_transport_pubsub/README.md) | `from swarmauri_transport_pubsub import PubSubTransport` |
| `swarmauri_standard.utils.retry_decorator` | [swarmauri_retry_http](../../30-standard-kernel/swarmauri_retry_http/README.md) | `from swarmauri_retry_http import retry_on_status_codes` |
| `swarmauri_standard.vector_stores.CosineSimilarityComparator` | [swarmauri_vectorstorecomparator_cosine](../../40-standards/swarmauri_vectorstorecomparator_cosine/README.md) | `from swarmauri_vectorstorecomparator_cosine import CosineSimilarityComparator` |
| `swarmauri_standard.vector_stores.TfidfVectorStore` | [swarmauri_vectorstore_local_tfidf](../../40-standards/swarmauri_vectorstore_local_tfidf/README.md) | `from swarmauri_vectorstore_local_tfidf import TfidfVectorStore` |
| `swarmauri_standard.vectors.Vector` | [swarmauri_vector_default](../../30-standard-kernel/swarmauri_vector_default/README.md) | `from swarmauri_vector_default import Vector` |
