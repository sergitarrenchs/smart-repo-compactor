# 📦 Installation Guide

## Quick Install (Recommended)

### Option 1: Direct Download
```bash
# Download the script
curl -O https://raw.githubusercontent.com/yourusername/smart-repo-compactor/main/compact_repo.py

# Make it executable
chmod +x compact_repo.py

# Test it works
python3 compact_repo.py --help
```

### Option 2: Clone Repository
```bash
# Clone the repository
git clone https://github.com/yourusername/smart-repo-compactor.git
cd smart-repo-compactor

# Run directly
python3 compact_repo.py
```

## System Requirements

- **Python 3.7+** (no external dependencies)
- **Operating System**: Windows, macOS, Linux
- **Disk Space**: < 1MB

## Advanced Installation

### Option 3: Install as Package (Future)
```bash
# When available on PyPI
pip install smart-repo-compactor
compact-repo --help
```

### Option 4: Add to PATH
```bash
# Copy to system location
sudo cp compact_repo.py /usr/local/bin/compact-repo
sudo chmod +x /usr/local/bin/compact-repo

# Now use from anywhere
compact-repo
```

### Option 5: Shell Alias
Add to your `~/.bashrc` or `~/.zshrc`:

```bash
# Smart repo compactor alias
alias compact-repo='python3 /path/to/compact_repo.py'
alias ccompact='python3 /path/to/compact_repo.py && echo "✅ Ready for AI!"'
```

## Configuration Setup

### Create Default Config
```bash
# Create config directory
mkdir -p ~/.config/smart-repo-compactor

# Copy default configuration
cp config/default-config.json ~/.compact-repo-config.json

# Edit to your preferences
nano ~/.compact-repo-config.json
```

## Verification

### Test Installation
```bash
# Create a test directory
mkdir test-project
cd test-project
echo "console.log('Hello world');" > app.js
echo "# Test Project" > README.md

# Run compactor
python3 /path/to/compact_repo.py

# Check output
ls -la *_compact.txt
```

### Expected Output
You should see:
1. A progress message
2. A completion message with statistics
3. A new `.txt` file with smart analysis

## Troubleshooting

### Python Version Issues
```bash
# Check Python version
python3 --version

# If python3 not found, try:
python --version

# Install Python 3.7+ if needed
```

### Permission Errors
```bash
# Make script executable
chmod +x compact_repo.py

# Or run with python explicitly
python3 compact_repo.py
```

### Import Errors
The script uses only Python standard library modules. If you get import errors, your Python installation may be incomplete.

### Large Repository Performance
For very large repositories (10,000+ files):
- Use extension filters: `-e py,js,ts`
- Exclude large directories: `-x "data/*,models/*"`
- Reduce max file size in config

## Integration Examples

### VS Code Task
Add to `.vscode/tasks.json`:
```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Generate Code Context",
            "type": "shell",
            "command": "python3",
            "args": ["/path/to/compact_repo.py", "-o", "context.txt"],
            "group": "build"
        }
    ]
}
```

### Git Hook
Add to `.git/hooks/pre-commit`:
```bash
#!/bin/bash
python3 /path/to/compact_repo.py -o docs/codebase-context.txt
git add docs/codebase-context.txt
```

### Makefile Integration
```makefile
context:
	python3 compact_repo.py -o build/codebase-context.txt

.PHONY: context
```

## Next Steps

1. ✅ Verify installation works
2. 📖 Read [USAGE.md](USAGE.md) for examples
3. ⚙️ Customize [CONFIGURATION.md](CONFIGURATION.md)
4. 🚀 Integrate with your workflow