# GitHub Setup Instructions

Follow these steps to publish your package to GitHub and make it installable by others.

## Step 1: Create a GitHub Repository

1. Go to https://github.com/new
2. Repository name: `polymarket-httpx-fix`
3. Description: `Patches httpx to fix Polymarket API JSON compatibility issues`
4. Choose Public (so others can install it)
5. **Do NOT** initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

## Step 2: Initialize Git and Push

Open your terminal in the `polymarket-httpx-fix` directory and run:

```bash
cd /Users/johnny/Desktop/JQC/polymarket/polymarket-httpx-fix

# Initialize git repository
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Polymarket httpx fix package"

# Add your GitHub repository as remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/polymarket-httpx-fix.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Update Repository URL

After creating the repository, update these files with your actual GitHub username:

1. **setup.py** - line 27:
   ```python
   url="https://github.com/YOUR_USERNAME/polymarket-httpx-fix",
   ```

2. **pyproject.toml** - lines 28-30:
   ```toml
   [project.urls]
   Homepage = "https://github.com/YOUR_USERNAME/polymarket-httpx-fix"
   Issues = "https://github.com/YOUR_USERNAME/polymarket-httpx-fix/issues"
   Repository = "https://github.com/YOUR_USERNAME/polymarket-httpx-fix"
   ```

3. **README.md** - Multiple locations where `yourusername` appears

Then commit and push the changes:

```bash
git add setup.py pyproject.toml README.md
git commit -m "Update repository URLs"
git push
```

## Step 4: Create a Release (Optional but Recommended)

1. Go to your repository on GitHub
2. Click "Releases" → "Create a new release"
3. Tag version: `v0.1.0`
4. Release title: `v0.1.0 - Initial Release`
5. Description:
   ```
   Initial release of polymarket-httpx-fix

   Fixes the 401 authentication errors when using py-clob-client with Polymarket API
   by patching httpx to include spaces in JSON serialization.

   Related to: https://github.com/Polymarket/py-clob-client/issues/164
   ```
6. Click "Publish release"

## Step 5: Test Installation from GitHub

Now others (or you) can install directly from GitHub:

```bash
pip install git+https://github.com/YOUR_USERNAME/polymarket-httpx-fix.git
```

## Step 6: (Optional) Publish to PyPI

If you want to make it installable via `pip install polymarket-httpx-fix` (without the git+ URL):

1. Create accounts:
   - PyPI: https://pypi.org/account/register/
   - TestPyPI: https://test.pypi.org/account/register/ (for testing)

2. Install build tools:
   ```bash
   pip install build twine
   ```

3. Build the package:
   ```bash
   cd polymarket-httpx-fix
   python -m build
   ```

4. Test upload to TestPyPI first:
   ```bash
   python -m twine upload --repository testpypi dist/*
   ```

5. Test installation from TestPyPI:
   ```bash
   pip install --index-url https://test.pypi.org/simple/ polymarket-httpx-fix
   ```

6. If everything works, upload to real PyPI:
   ```bash
   python -m twine upload dist/*
   ```

7. Now anyone can install with:
   ```bash
   pip install polymarket-httpx-fix
   ```

## Step 7: Share with Community

1. Comment on the original issue: https://github.com/Polymarket/py-clob-client/issues/164
   ```
   I've created a workaround package that automatically patches httpx to fix this issue:
   https://github.com/YOUR_USERNAME/polymarket-httpx-fix

   Installation:
   pip install git+https://github.com/YOUR_USERNAME/polymarket-httpx-fix.git

   Usage:
   import polymarket_httpx_fix  # Auto-patches httpx
   from py_clob_client.client import ClobClient
   # ... rest of your code
   ```

2. Consider submitting a PR to py-clob-client with a workaround in their codebase

## File Structure

Your final repository structure should look like:

```
polymarket-httpx-fix/
├── .gitignore
├── LICENSE
├── MANIFEST.in
├── README.md
├── pyproject.toml
├── setup.py
├── example.py
├── test_patch.py
├── GITHUB_SETUP.md (this file)
└── polymarket_httpx_fix/
    ├── __init__.py
    └── patch.py
```

## Maintenance

When you need to update the package:

1. Make your changes
2. Update version in `setup.py` and `pyproject.toml`
3. Commit and push:
   ```bash
   git add .
   git commit -m "Description of changes"
   git push
   ```
4. Create a new release on GitHub with the new version tag

## Questions?

If you have questions about GitHub or PyPI publishing:
- GitHub Help: https://docs.github.com
- PyPI Help: https://packaging.python.org/tutorials/packaging-projects/
