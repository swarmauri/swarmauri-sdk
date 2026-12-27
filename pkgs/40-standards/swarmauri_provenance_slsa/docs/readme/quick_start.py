from swarmauri_provenance_slsa import SlsaProvenance

print(
    SlsaProvenance(
        build_type="https://build.example/v1",
        builder_id="https://ci.example/worker",
    )
    .supports()
    .format
)
