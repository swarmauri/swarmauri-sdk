# SDK 0.12 release candidates

[Candidate inventory](sdk-0.12-candidates.csv) records the workspace dependency
graph at the migration from master commit `40c1325711`. It is a planning
snapshot. It does not trigger publication.

## Reading the inventory

Each row identifies a distribution by its project name and member path.
The dependency column uses normalized distribution names and lists other
candidates required by the project or its extras. Waves are the earliest
possible order for this graph. Verify the dependencies for a selected extra
before releasing the facade. Independent packages in later waves can ship
separately. Development dependencies and demos do not determine release order.

- **First** means no public PyPI project was found at reconciliation.
- **Prepared** means the manifest already had a newer unused version.
- **Bumped** means the previous version already had files on PyPI.
  The latest version column reflects PyPI's project metadata, which can
  differ from the newest prerelease. Check every release with files again
  before upload.

The inventory includes 44 first releases, 36 prepared upgrades and 752
version changes. Packages already on the SDK 0.11 release line move to
0.12. Independent stable 0.1 packages advance their patch versions.
Alpha and development packages retain prerelease status. Existing candidate
versions, including the C2PA and OpenBao upgrades, are preserved.

## Compatibility

Use the new minimum versions together. Earlier distributions can require
the retired standard kernel or restrict core and base to versions below
0.12. The original 0.11 installations still need their existing dependencies.
Keep those files available. The unchanged typing and image utility releases
satisfy the graph. Deprecated members are excluded.

Specs precedes core, core precedes values, and values precedes base.
Test support is a development dependency. Use the checkout to run package
tests before its first release. The facade's standard extra selects the
standalone owners documented in the [kernel migration](../migrations/kernel-exit.md).
For provider API and serialized data changes see the
[contract migration](../migrations/provider-contracts.md).
