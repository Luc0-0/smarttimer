# 📦 PyPI Upload Guide for smarttimer

## 🚀 Quick Upload Steps

### 1. Install build tools
```bash
pip install build twine
```

### 2. Update version and author info
Edit `pyproject.toml`:
```toml
name = "smarttimer"
version = "0.1.0"  # Increment for new releases
authors = [
  { name = "Your Real Name", email = "your.real.email@example.com" }
]

[project.urls]
Homepage = "https://github.com/Luc0-0/smarttimer"
Source = "https://github.com/Luc0-0/smarttimer"
```

### 3. Test locally first
```bash
# Run tests
pip install pytest
pytest

# Test installation locally
pip install -e .
python -c "from smarttimer import time_block; print('✅ Import works!')"
```

### 4. Build the package
```bash
python -m build
```
This creates `dist/` folder with `.whl` and `.tar.gz` files.

### 5. Create PyPI account
- Go to https://pypi.org/account/register/
- Verify your email
- Enable 2FA (recommended)

### 6. Upload to TestPyPI first (recommended)
```bash
# Upload to test repository
python -m twine upload --repository testpypi dist/*

# Test install from TestPyPI
pip install --index-url https://test.pypi.org/simple/ smarttimer
```

### 7. Upload to real PyPI
```bash
python -m twine upload dist/*
```

Enter your PyPI username and password when prompted.

### 8. Verify upload
- Check https://pypi.org/project/smarttimer/
- Test install: `pip install smarttimer`

## 🔧 GitHub Setup

### 1. Create repository
```bash
git init
git add .
git commit -m "Initial commit: smarttimer v0.1.0"
git branch -M main
git remote add origin https://github.com/Luc0-0/smarttimer.git
git push -u origin main
```

### 2. Create release tag
```bash
git tag v0.1.0
git push origin v0.1.0
```

### 3. Update README badges
URLs already updated for Luc0-0/smarttimer repository.

## 🎯 Future Releases

### For version updates:
1. Update version in `pyproject.toml`
2. Update `CHANGELOG.md`
3. Run tests: `pytest`
4. Build: `python -m build`
5. Upload: `python -m twine upload dist/*`
6. Tag release: `git tag v0.1.1 && git push origin v0.1.1`

### Version numbering:
- `0.1.0` → `0.1.1` (bug fixes)
- `0.1.0` → `0.2.0` (new features)
- `0.1.0` → `1.0.0` (major changes)

## 🛡️ Security Tips

1. **Use API tokens** instead of passwords:
   - Go to PyPI Account Settings → API tokens
   - Create token for this project
   - Use `__token__` as username and token as password

2. **Store credentials securely**:
   ```bash
   # Create ~/.pypirc file
   [distutils]
   index-servers = pypi testpypi
   
   [pypi]
   username = __token__
   password = pypi-your-api-token-here
   
   [testpypi]
   repository = https://test.pypi.org/legacy/
   username = __token__
   password = pypi-your-test-token-here
   ```

## 🎉 Success Checklist

- [ ] Package builds without errors
- [ ] Tests pass locally
- [ ] Uploaded to TestPyPI successfully
- [ ] Test installation from TestPyPI works
- [ ] Uploaded to real PyPI
- [ ] GitHub repository created with proper README
- [ ] Release tagged on GitHub
- [ ] Package appears on https://pypi.org/project/smarttimer/

## 🚨 Common Issues

**"Package already exists"**: You can't overwrite existing versions. Increment version number.

**"Invalid credentials"**: Double-check username/password or use API tokens.

**"File already exists"**: Clear `dist/` folder before rebuilding: `rm -rf dist/`

**Import errors**: Make sure `__init__.py` properly exports all functions.

---

🎊 **Congratulations!** You're now a published Python package author! 

Share your package:
- Tweet about it with #Python #PyPI
- Post on Reddit r/Python
- Add to your GitHub profile README
- Use it in your own projects and show others