"""Resource migration and discriminator contracts for existing families."""

from typing import get_args

import pytest
from pydantic import TypeAdapter

from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.agents.ExecutionAgentBase import ExecutionAgentBase
from swarmauri_base.certs.CertificateEnrollmentBase import (
    CertificateEnrollmentBase,
)
from swarmauri_base.certs.CertServiceBase import CertServiceBase
from swarmauri_base.cipher_suites.CipherSuiteBase import CipherSuiteBase
from swarmauri_base.ComponentBase import ResourceTypes
from swarmauri_base.dataconnectors.DataConnectorBase import DataConnectorBase
from swarmauri_base.document_stores.DocumentStoreBase import DocumentStoreBase
from swarmauri_base.document_stores.DocumentStoreRetrieveBase import (
    DocumentStoreRetrieveBase,
)
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase
from swarmauri_base.logger_formatters.FormatterBase import FormatterBase
from swarmauri_base.logger_handlers.HandlerBase import HandlerBase
from swarmauri_base.mre_crypto.MreCryptoBase import MreCryptoBase
from swarmauri_base.pipelines.PipelineBase import PipelineBase
from swarmauri_base.pop.PopSigningBase import PopSigningBase
from swarmauri_base.pop.PopVerifierMixin import PopVerifierBase
from swarmauri_base.prompt_templates.PromptTemplateBase import (
    PromptTemplateBase,
)
from swarmauri_base.signing.SigningBase import SigningBase
from swarmauri_base.skills.SkillLoaderBase import SkillLoaderBase
from swarmauri_base.tokens.TokenServiceBase import TokenServiceBase
from swarmauri_base.tools.ParameterBase import ParameterBase
from swarmauri_base.transports.bidirectional import (
    BidirectionalStreamClientBase as bidi,
)
from swarmauri_base.transports.http.HttpClientBase import HttpClientBase
from swarmauri_base.transports.websocket.WebSocketClientBase import (
    WebSocketClientBase,
)
from swarmauri_base.xmp.EmbedXmpBase import EmbedXmpBase

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "family,resource,legacy",
    [
        (DataConnectorBase, ResourceTypes.DATA_CONNECTOR, "ComponentBase"),
        (HttpClientBase, ResourceTypes.CLIENT, "ComponentBase"),
        (WebSocketClientBase, ResourceTypes.CLIENT, "ComponentBase"),
        (
            bidi.BidirectionalStreamClientBase,
            ResourceTypes.CLIENT,
            "ComponentBase",
        ),
        (
            bidi.BidirectionalStreamClientBase,
            ResourceTypes.CLIENT,
            "Transport",
        ),
        (SkillLoaderBase, ResourceTypes.SKILL_LOADER, "ComponentBase"),
        (CertServiceBase, ResourceTypes.CERT_SERVICE, "Crypto"),
        (KeyProviderBase, ResourceTypes.KEY_PROVIDER, "Crypto"),
        (MreCryptoBase, ResourceTypes.MRE_CRYPTO, "Crypto"),
        (SigningBase, ResourceTypes.SIGNING, "Crypto"),
        (TokenServiceBase, ResourceTypes.TOKEN_SERVICE, "Crypto"),
        (PromptTemplateBase, ResourceTypes.PROMPT_TEMPLATE, "Prompt"),
        (HandlerBase, ResourceTypes.LOGGER_HANDLER, "Handler"),
        (FormatterBase, ResourceTypes.LOGGER_FORMATTER, "Formatter"),
        (EmbedXmpBase, ResourceTypes.EMBED_XMP, "EmbedXMP"),
        (CertificateEnrollmentBase, ResourceTypes.CERT_SERVICE, "Crypto"),
        (AgentBase, ResourceTypes.AGENT, "Agent"),
        (ExecutionAgentBase, ResourceTypes.AGENT, "Agent"),
        (DocumentStoreBase, ResourceTypes.DOCUMENT_STORE, "DocumentStore"),
        (
            DocumentStoreRetrieveBase,
            ResourceTypes.DOCUMENT_STORE,
            "DocumentStore",
        ),
    ],
)
def test_resource_is_stable(family, resource, legacy):
    field = family.model_fields["resource"]
    adapter = TypeAdapter(field.rebuild_annotation())
    assert type(field.default) is str
    assert field.default == resource.value
    assert adapter.validate_python(legacy) == field.default
    assert (
        adapter.validate_json(adapter.dump_json(field.default))
        == field.default
    )


@pytest.mark.parametrize(
    "family",
    [
        CipherSuiteBase,
        MreCryptoBase,
        PipelineBase,
        PopSigningBase,
        PopVerifierBase,
        SigningBase,
        ParameterBase,
    ],
)
def test_type_is_single_literal(family):
    assert DynamicBase._registry[family.__name__]["model_cls"] is family
    field = family.model_fields["type"]
    assert get_args(field.annotation) == (family.__name__,)
    assert field.default == family.__name__
