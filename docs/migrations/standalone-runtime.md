# Migrating Git filters, secrets and billing providers

## Git filters

Move the existing `[storage.filters.*]` sections into `swarmauri.toml`.
The GitHub Release, MinIO and S3FS filters search the current directory and
then its parents, taking the first matching file. Set `SWARMAURI_CONFIG` to
select a specific file instead. An explicit path must exist and contain
valid TOML. Keep credentials out of version control.

The installed plugin entry point groups and names stay the same.

## Secret references

Use `resolve_secret_ref("env:NAME")` for environment variables. For other
providers, construct the provider in your application and pass a mapping
from the provider name to a callable that accepts the secret name.

```python
from swarmauri_base.secrets import resolve_secret_ref


def database_password(vault):
    return resolve_secret_ref("vault:database/password", providers={"vault": vault.get})
```

The resolver no longer discovers providers automatically. An unconfigured
provider raises `RuntimeError`. An unset environment variable raises `KeyError`.

## Billing providers

Replace `Capability.REFUNDS` with `"refunds"` and use the former string value
for other capabilities. Check membership directly with
`"refunds" in provider.capabilities`. The full set of 15 identifiers remains
available as `swarmauri_core.billing.ALL_CAPABILITIES`. Individual providers
may advertise a subset.

The `billing.enums` module and the public `Capability` and `Operation` classes
have been removed. Replace operation constants with their string values,
such as `"create_invoice"`. Applications that translate capability names for
another service now own that mapping. Upgrade providers importing the old
enums together with the core package.
