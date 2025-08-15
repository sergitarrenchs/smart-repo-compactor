# 🤝 Contributing to Smart Repo Compactor

Thank you for considering contributing to Smart Repo Compactor! This guide will help you get started.

## 🚀 Quick Start

1. **Fork** the repository
2. **Clone** your fork: `git clone https://github.com/yourusername/smart-repo-compactor.git`
3. **Create** a branch: `git checkout -b feature/amazing-feature`
4. **Make** your changes
5. **Test** your changes
6. **Commit**: `git commit -m "Add amazing feature"`
7. **Push**: `git push origin feature/amazing-feature`
8. **Create** a Pull Request

## 🎯 Ways to Contribute

### 🐛 Bug Reports
- Use the [bug report template](.github/ISSUE_TEMPLATE/bug_report.md)
- Include Python version, OS, and clear reproduction steps
- Attach sample input/output files if relevant

### 💡 Feature Requests
- Use the [feature request template](.github/ISSUE_TEMPLATE/feature_request.md)
- Explain the use case and expected behavior
- Consider implementation complexity

### 📝 Documentation
- Improve README, guides, or code comments
- Add usage examples
- Fix typos or unclear instructions

### 🔧 Code Contributions
- Bug fixes
- New language support
- Performance improvements
- New analysis features

## 🛠️ Development Setup

### Prerequisites
- Python 3.7+
- Git
- Text editor or IDE

### Setup
```bash
# Clone your fork
git clone https://github.com/yourusername/smart-repo-compactor.git
cd smart-repo-compactor

# Test the current version
python3 compact_repo.py --help

# Create test environment
mkdir test-env
cd test-env
echo "print('Hello')" > test.py
echo "# Test Project" > README.md

# Test compaction
python3 ../compact_repo.py
```

## 📋 Coding Standards

### Python Style
- Follow [PEP 8](https://pep8.org/)
- Use meaningful variable names
- Add docstrings for functions and classes
- Keep functions focused and small

### Code Example
```python
def analyze_javascript_file(file_path: Path, content: str) -> Dict[str, List[str]]:
    """
    Analyze a JavaScript/TypeScript file for imports, exports, and purpose.
    
    Args:
        file_path: Path to the file being analyzed
        content: File content (first 2KB for performance)
        
    Returns:
        Dictionary with 'imports', 'exports', 'purpose' keys
    """
    # Implementation here
    pass
```

### Documentation
- Use clear, concise comments
- Update README if adding new features
- Include usage examples for new functionality
- Document any new configuration options

## 🧪 Testing

### Manual Testing
```bash
# Test basic functionality
python3 compact_repo.py

# Test with different file types
python3 compact_repo.py -e py,js,ts,go,rs

# Test exclusions
python3 compact_repo.py -x "*.test.*"

# Test configuration
python3 compact_repo.py -c config/default-config.json
```

### Test Different Scenarios
- Empty directories
- Binary files
- Large files (>1MB)
- Special characters in filenames
- Different operating systems
- Various project structures

### Before Submitting
- [ ] Test on at least 2 different project types
- [ ] Verify output format is correct
- [ ] Check file size reduction is significant
- [ ] Ensure no crashes with edge cases

## 🚀 Adding Language Support

To add support for a new programming language:

1. **Extend `_extract_dependencies()`**
   ```python
   elif file_ext == '.your_ext':
       # Add patterns for your language's import syntax
       import_patterns = [
           r"your_import_pattern_here"
       ]
   ```

2. **Update `_determine_purpose()`**
   ```python
   elif file_ext == '.your_ext':
       if 'main function' in content:
           return 'Main application file'
       elif 'test' in file_name:
           return 'Test file'
   ```

3. **Enhance `_extract_exports()`**
   ```python
   elif file_ext == '.your_ext':
       # Add patterns for exports/public functions
       export_patterns = [
           r"your_export_pattern"
       ]
   ```

4. **Test with real projects**
   - Find open source projects in that language
   - Test analysis accuracy
   - Verify output makes sense

5. **Update documentation**
   - Add to README language list
   - Include usage example
   - Update configuration examples

## 🎨 Feature Ideas

### High Priority
- [ ] JSON/XML output formats
- [ ] Plugin system for custom analyzers
- [ ] Web interface for drag-and-drop
- [ ] Integration with popular IDEs
- [ ] API endpoint for programmatic access

### Medium Priority  
- [ ] Markdown output with syntax highlighting
- [ ] Database schema analysis
- [ ] Docker container analysis
- [ ] Git commit history integration
- [ ] Cloud storage integration (S3, GCS)

### Nice to Have
- [ ] GUI application
- [ ] Real-time file watching
- [ ] Collaborative analysis sharing
- [ ] Integration with project management tools
- [ ] Machine learning for better purpose detection

## 📦 Release Process

1. **Version Bumping**
   - Update version in `compact_repo.py` and `setup.py`
   - Follow [semantic versioning](https://semver.org/)

2. **Documentation**
   - Update CHANGELOG.md
   - Review and update README if needed
   - Ensure all new features are documented

3. **Testing**
   - Run tests on multiple Python versions
   - Test on different operating systems
   - Verify examples in documentation work

4. **Release**
   - Create GitHub release with changelog
   - Tag the release
   - Consider PyPI package (future)

## 🏷️ Commit Message Format

Use clear, descriptive commit messages:

```
feat: add support for Rust language analysis
fix: handle empty directories without crashing
docs: update installation guide with pip instructions
refactor: simplify file purpose detection logic
test: add test cases for large files
```

Prefixes:
- `feat:` - New features
- `fix:` - Bug fixes
- `docs:` - Documentation changes
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks

## 🎯 Code Review Guidelines

### For Contributors
- Write clear pull request descriptions
- Reference related issues
- Include screenshots for UI changes
- Test your changes thoroughly
- Keep PRs focused and reasonably sized

### For Reviewers
- Be constructive and helpful
- Focus on code quality and maintainability
- Suggest improvements, not just criticisms
- Test the changes locally when possible
- Approve when ready, request changes when needed

## 📞 Getting Help

- **Questions**: Open a [Discussion](https://github.com/yourusername/smart-repo-compactor/discussions)
- **Bugs**: Open an [Issue](https://github.com/yourusername/smart-repo-compactor/issues)
- **Features**: Open a [Feature Request](https://github.com/yourusername/smart-repo-compactor/issues/new)

## 📜 Code of Conduct

- Be respectful and inclusive
- Help create a welcoming environment
- Focus on constructive feedback
- Respect different viewpoints and experiences

## 🙏 Recognition

Contributors will be:
- Added to the contributors list
- Mentioned in release notes
- Credited in documentation for major features

---

**Thank you for helping make Smart Repo Compactor better!** 🚀