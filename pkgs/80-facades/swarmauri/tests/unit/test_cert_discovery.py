import pytest
from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry
from swarmauri_base.certs import CertServiceBase


@pytest.mark.unit
def test_cert_service_namespaces():
    for ns in ("swarmauri.certs", "swarmauri.cert_services"):
        assert (
            InterfaceRegistry.get_interface_for_resource(ns) is CertServiceBase
        )
    registry = PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY
    for cls, pkg in [
        ("TrufoCertService", "swarmauri_certservice_trufo"),
        ("SslComCertService", "swarmauri_certservice_sslcom"),
        ("DigiCertCertService", "swarmauri_certservice_digicert"),
        ("TrustAsiaCertService", "swarmauri_certservice_trustasia"),
        ("EstCertService", "swarmauri_certservice_est"),
        ("OpenBaoCertService", "swarmauri_certservice_openbao"),
        ("C2paCertService", "swarmauri_certs_c2pa"),
    ]:
        assert registry["swarmauri.cert_services." + cls] == pkg + "." + cls

    assert registry["swarmauri.certs.OcspVerifyService"] == (
        "swarmauri_certs_ocspverify.OcspVerifyService.OcspVerifyService"
    )
    assert registry["swarmauri.cert_services.AzureKeyVaultCertService"] == (
        "swarmauri_certs_azure.certs.AzureKeyVaultCertService.AzureKeyVaultCertService"
    )
