## Contributing Guidelines

We welcome contributions to improve this project. Please follow these guidelines to ensure a smooth contribution process.

### Code of Conduct
The Code of Conduct for this project will be available soon. Once available, please make sure to review and adhere to it. 

### Reporting Bugs
To report bugs, please follow these steps:

1. **Search Existing Issues:** Before reporting a bug, check the [Issues](https://github.com/swarmauri/swarmauri-sdk/issues) to see if the problem has already been reported or is being addressed.
   
2. **Create a New Bug Report:** If no issue matches, open a new issue using the provided bug report template. Include:
   - Detailed steps to reproduce the bug.
   - The expected and actual behavior.
   - Screenshots, logs, or other helpful information.

### Suggesting New Features
If you have an idea for a new feature, please:

1. **Search Existing Issues:** Review existing issues to see if the feature has already been requested.

2. **Submit a New Feature Request:** If not, create a new issue using the feature request template. Provide:
   - A clear description of the feature.
   - Its potential use cases and benefits to the project.

### Suggesting Enhancements
To suggest improvements to existing features:

1. **Search Existing Issues:** Make sure the enhancement hasn’t already been proposed.

2. **Create an Enhancement Request:** If not, submit an issue with the enhancement request template. Describe:
   - The current functionality.
   - The proposed improvements and how they enhance the project.

### Style Guide
Please follow the [SDK Style Guide](STYLE_GUIDE.md).

Code must satisfy the automated checks used in CI:

| Tool           | Command               | Purpose                          |
| -------------- | -------------------- | -------------------------------- |
| **Formatting** | `ruff format`        | Apply consistent formatting      |
| **Linting**    | `ruff check`         | Enforce project rules            |
| **Typing**     | `mypy --strict`      | Ensure all public functions typed |
| **Security**   | `bandit -r src`      | Detect common vulnerabilities     |

Pull requests that fail any of the above will not be merged.

### How to Contribute

1. **Fork the Repository:**
   - Navigate to the [repository](https://github.com/swarmauri/swarmauri-sdk) and fork it to your GitHub account.
   
2. **Star and Watch:**
   - Star the repo and watch for updates to stay informed.

3. **Clone Your Fork:**
   - Clone your fork to your local machine:  
     `git clone https://github.com/your-username/swarmauri-sdk.git`

4. **Create a New Branch:**
   - Create a feature branch to work on:  
     `git checkout -b feature/your-feature-name`

5. **Make Changes:**
   - Implement your changes. Write meaningful and clear commit messages.
   - Stage and commit your changes:  
     `git add .`  
     `git commit -m "Add a meaningful commit message"`

6. **Push to Your Fork:**
   - Push your branch to your fork:  
     `git push origin feature/your-feature-name`

7. **Write Tests:**  
   - Ensure each new feature has an associated test file.
   - Tests should cover:
     1. **Component Type:** Verify the component is of the expected type.
     2. **Resource Handling:** Validate inputs/outputs and dependencies.
     3. **Serialization:** Ensure data is properly serialized and deserialized.
     4. **Access Method:** Test component accessibility within the system.
     5. **Functionality:** Confirm the feature meets the project requirements.

8. **Create a Pull Request:**  
   - Once your changes are ready, create a pull request (PR) to merge your branch into the main repository. 
   - Provide a detailed description, link to related issues, and request a review.

### Developing Swarmauri Packages and Plugins

Swarmauri follows a plugin-based architecture where components can be added via Python's entry point system. Understanding this system is essential for developing new packages.

#### Python support

Set `requires-python = ">=3.11,<3.16"` in `[project]`. Include a classifier for
each Python release from 3.11 through 3.15 and document the same range in the README.

#### Package README requirements

Every active Python package, including standalone plugins outside the workspace,
must follow the [README policy](tools/readme/POLICY.md). For each new or changed
package, verify both parts in its own `pyproject.toml`.

1. Add `"readme-standards==0.1.6; python_version >= '3.11'"` to the existing
   `dev` list under `[dependency-groups]`. Match the pin in [pkgs/pyproject.toml](pkgs/pyproject.toml).
   The Python marker applies only to the documentation tool.
2. Set `policy = "package-guide-v1"` in `[tool.readme_standards]`. Use the
   [S3 adapter manifest](pkgs/50-community/swarmauri_storage_s3/pyproject.toml)
   as a complete example. Adapt the package path, layer, brand catalog, license,
   notices, distribution and publication status, example sources, tests and
   evidence links. Use checkout instructions for unpublished packages.

Use the manifest name as the README title. Keep the full heading tree and
generated regions from the [example README](pkgs/50-community/swarmauri_storage_s3/README.md).
Write package-specific features, setup and workflow explanations. Maintain
quick start and usage examples in `docs/readme/` with matching tests.

From the repository root, replace `PACKAGE` with the package directory and run

```bash
uv run --no-project --python 3.12 --with readme-standards==0.1.6 readme-standards render --root PACKAGE --write
uv run --no-project --python 3.12 --with readme-standards==0.1.6 readme-standards check --root PACKAGE
```

Review the rendered diff and run the example tests. The check must pass before
submission. Rendering updates managed regions only. Add missing headings and
authored explanations yourself. See the policy for the full repository check.

#### Package Development Setup

1. **Minimal Development Environment:**
   
   For developing a new Swarmauri package, you typically only need to install the core dependencies:

   ```bash
   # Using pip
   pip install -e pkgs/10-interfaces/swarmauri_core/
   pip install -e pkgs/20-bases/swarmauri_base/
   pip install -e pkgs/30-standard-kernel/swarmauri_standard/
   
   # Or using uv (faster)
   uv pip install -e pkgs/10-interfaces/swarmauri_core/
   uv pip install -e pkgs/20-bases/swarmauri_base/
   uv pip install -e pkgs/30-standard-kernel/swarmauri_standard/
   ```
2. **Package Structure:**

A typical Swarmauri plugin package should follow this structure:
```
swarmauri_<resource_kind>_<plugin_name>/
├── LICENSE
├── README.md
├── pyproject.toml
├── swarmauri_<resource_kind>_<plugin_name>/
│   ├── __init__.py
│   └── <PluginName>.py
└── tests/
    └── unit/
        └── <PluginName>_test.py
```

The `__init__.py` file should expose a `__version__` attribute using
`importlib.metadata.version` with a fallback that reads the
package's `pyproject.toml` when the distribution isn't installed. This keeps
the runtime version consistent with the project metadata.

3. **Entry Point Registration:**

Swarmauri uses Python's entry points for plugin discovery. In your pyproject.toml, register your plugin:

```toml
[project.entry-points.'swarmauri.<resource_kind>']
<plugin_name> = "swarmauri_<resource_kind>_<plugin_name>:<PluginClass>"
```
For example, for a vector store plugin:

```toml
[project.entry-points.'swarmauri.vectorstores']
PineconeVectorStore = "swarmauri_vectorstore_pinecone:PineconeVectorStore"
```

**Plugin Citizenship Classes**

Swarmauri has a concept of "citizenship" for plugins, which determines their privileges:

1. **First-Class Plugins:**

    - Pre-registered and maintained by the core team
    - Must implement required interfaces
    - Example: `@ComponentBase.register_type(VectorStoreBase, "PineconeVectorStore")`

2. **Second-Class Plugins:**

    - Community-contributed plugins
    - Must implement the same interfaces as first-class plugins
    - Registered with the same namespace (e.g., swarmauri.vectorstores)

3. **Third-Class Plugins:**

    - Generic plugins with fewer restrictions
    - Registered under swarmauri.plugins namespace
    - Not required to implement specific interfaces

### Retiring a package

Check registry history and previous releases before choosing a layer. A missing
registry page alone cannot establish that a package was never published.
Keep every package in `index.toml` with its original distribution name and
`maturity = "deprecated"`. Move its directory and update its catalog path,
layer, dependencies, workspace membership and migration links together.

| Layer under `pkgs/` | When to use it | Release policy |
| --- | --- | --- |
| `990_deprecated_unpublished` | Retired before first publication | Archive the source outside the workspace. Never publish it. |
| `997_deprecated_pending_migration` | Published and awaiting a final migration release | Keep it in the workspace for compatibility tests. Use the single-package workflow for the final release. |
| `999_deprecated_dead` | The final release with migration or retirement guidance is on the registry | Keep the source and release evidence outside the workspace. Block further releases. |

For a published package, migrate active callers first. Document the replacement
or service shutdown, warn existing users, mark the distribution inactive and
test the compatibility path. After verifying the final release on the registry,
record its version and move the package from `997` to `999`. Remove its member
and source entries from `pkgs/pyproject.toml`. Unpublished packages stay in
`990` and never need a release to complete retirement.

Run `python -m pytest -q scripts/tests/test_index_toml.py scripts/tests/test_pypi_environment.py`
and the affected package tests before submitting the move.

### Creating a New Plugin
1. **Subclass the Appropriate Base Class:**
```python
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.vectorstores.VectorStoreBase import VectorStoreBase

@ComponentBase.register_type(VectorStoreBase, "MyVectorStore")
class MyVectorStore(VectorStoreBase):
    """
    My custom vector store implementation.
    """
    type: Literal["MyVectorStore"] = "MyVectorStore"
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Your initialization code

    # Implement required methods from VectorStoreBase
```
2. **Configure Entry Point in pyproject.toml:**
```toml
[project]
name = "swarmauri_vectorstore_myvectorstore"
version = "0.1.0"
description = "My custom vector store for Swarmauri"
license = "Apache-2.0"
authors = [{ name = "Your Name", email = "your.email@example.com" }]
dependencies = [
    "swarmauri_core",
    "swarmauri_base",
    "swarmauri_standard"
]

[project.entry-points.'swarmauri.vectorstores']
MyVectorStore = "swarmauri_vectorstore_myvectorstore:MyVectorStore"
```
4. **Test Your Plugin:**
```sh
# Install your package in development mode
pip install -e path/to/swarmauri_vectorstore_myvectorstore

# Run unit tests
pytest swarmauri_vectorstore_myvectorstore/tests
```

**Accessing Your Plugin**

After registration, your plugin can be accessed in two ways:

1. **Via Namespace (Recommended):**
```python
from swarmauri.vectorstores import MyVectorStore

my_store = MyVectorStore()
```
2. **Direct Package Import:**

```python
from swarmauri_vectorstore_myvectorstore import MyVectorStore

my_store = MyVectorStore()
```

Plugins must declare their licence (Apache-2.0 or MIT preferred) and register
entry points under `[project.entry-points]`. Entry-point names should remain
stable to preserve backwards compatibility.

### Development Setup

1. **Run Tests with GitHub Actions:**
   - GitHub Actions will automatically run tests for your changes. 
   - Check the Actions tab to verify if your changes pass the tests.

2. **Enabling GitHub Actions on Your Fork:**
   - **Check for Workflow Files:** Ensure `.yml` workflow files are present under `.github/workflows` in your fork.
   - **Enable Actions:** 
     - Go to the "**Settings**" tab of your fork.
     - Under "**Actions**" in the left sidebar, ensure Actions are enabled. If not, enable them.

### Licensing
This project is licensed under the [Project License](https://github.com/swarmauri/swarmauri-sdk/blob/master/LICENSE).
Please ensure that your contributions comply with the terms of the license.

Before submitting a pull request run `scripts/license_scan.py` to
generate the dependency licence report. The script fails if any GPL or
AGPL licensed packages are detected and optionally emits an SPDX SBOM
if `trivy` is installed.

## Shared contribution workflow

See the [swarmauri contribution guide](https://github.com/swarmauri/.github/blob/master/CONTRIBUTING.md)
for finding an issue, preparing a change and reporting checks. Follow the
project-specific instructions above wherever they differ. The pull request
discovery question is optional.
