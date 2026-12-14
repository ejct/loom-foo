# loom-foo — distribution source policy

**Status: public source repository. Published versions and archives are listed in GitHub Releases.**

This repository contains the portable generic Agent Skills distribution. Optional Core integration is a separate product.

## Privacy and authority

- Do not import private owner profiles, internal project records, historical incident logs, unpublished user details, private repository identifiers or private plugin release IDs.
- Keep source provenance and any private approval/review evidence in the protected development environment, not in public-bound package files.
- The repository is already PUBLIC. Keep new contributions and distribution contents generic; never import private historical material.
- Do not infer publication approval from source presence, CI, tests or a generated `approved_by_owner` flag. The real file-hash review/approval record must be independently authorized.
- Use the approved project artwork in the generic distribution; never substitute private assets or claim unrelated binary parity.
- Do not install/update an existing private plugin or migrate pinned consumers merely by preparing this repository.

- Skill Engineering is internal-only for now. Exclude its entire skill directory, its inventory entry and active dependencies from every public source projection and package. An independently available authoring tool may be used without making it a bundled dependency. Changing this distribution boundary requires maintainer authorization.

## Source navigation

[Method structure](METHOD_STRUCTURE.md) and the [generated source map](METHOD_MAP.md) provide optional, read-only navigation to method contracts and their cross-references.

## Contributions

Use [CONTRIBUTING.md](CONTRIBUTING.md) and [the PR template](.github/PULL_REQUEST_TEMPLATE.md) for ordinary public changes. Keep both README languages aligned when shared product copy changes. A green check does not authorize a release or reveal private development provenance.

## Validation

```sh
python3 scripts/validate_distribution.py
python3 -m unittest discover -s tests -v
```

The fail-closed `scripts/build_public_release.py` packages **only** exact reviewed source bytes. Native directory submission and actual host compatibility remain separate from source distribution. Static validation is not proof of runtime discovery, selection or output quality.
