# 🚀 Usage Guide

## Basic Commands

### Simple Usage
```bash
# Compact current directory
python3 compact_repo.py

# Compact specific directory
python3 compact_repo.py /path/to/project

# Custom output name
python3 compact_repo.py -o my_project_context.txt
```

### File Type Filtering
```bash
# Only Python files
python3 compact_repo.py -e py

# Web development files
python3 compact_repo.py -e js,jsx,ts,tsx,css,html

# Multiple languages
python3 compact_repo.py -e py,js,go,rs,java
```

## Framework-Specific Examples

### React/Next.js Projects
```bash
# Full context
python3 compact_repo.py -e tsx,ts,js,jsx,json,css

# API routes only
python3 compact_repo.py -e ts app/api/

# Components only  
python3 compact_repo.py -e tsx,jsx components/
```

### Python Projects
```bash
# Python code only
python3 compact_repo.py -e py

# Include configs and docs
python3 compact_repo.py -e py,yml,yaml,txt,md,toml

# Exclude tests
python3 compact_repo.py -e py -x "*test*,*spec*"
```

### Go Projects
```bash
# Go files and modules
python3 compact_repo.py -e go,mod,sum

# Include documentation
python3 compact_repo.py -e go,mod,md,yml
```

### Rust Projects  
```bash
# Rust source and config
python3 compact_repo.py -e rs,toml

# Include examples and docs
python3 compact_repo.py -e rs,toml,md,yml
```

## Advanced Filtering

### Exclude Patterns
```bash
# Exclude test files
python3 compact_repo.py -x "*test*,*spec*,*__test__*"

# Exclude directories
python3 compact_repo.py -x "temp/*,old/*,archive/*"

# Exclude file types
python3 compact_repo.py -x "*.jpg,*.png,*.pdf,*.zip"

# Complex exclusions
python3 compact_repo.py -x "*.test.js,dist/*,build/*,*.min.*"
```

### Include Hidden Files
```bash
# Include dotfiles (.env, .config, etc.)
python3 compact_repo.py --include-hidden

# Useful for configuration analysis
python3 compact_repo.py --include-hidden -e json,yml,yaml,toml,env
```

## Output Options

### Timestamped Files
```bash
# Create dated files instead of overwriting
python3 compact_repo.py --timestamp

# Output: project_compact_20250815_174500.txt
```

### Custom Naming
```bash
# Architecture overview
python3 compact_repo.py -o architecture-overview.txt

# Feature analysis
python3 compact_repo.py -o feature-analysis.txt -e tsx,ts app/

# API documentation
python3 compact_repo.py -o api-docs.txt -e ts app/api/
```

## Use Case Examples

### 🤖 AI Code Assistance

#### Before asking AI for help:
```bash
# Generate context
python3 compact_repo.py -e py,js,tsx,ts

# Copy and paste the output into Claude/ChatGPT
# Now AI has complete project understanding!
```

#### Quick context for specific feature:
```bash
# Authentication system
python3 compact_repo.py -o auth-context.txt auth/ lib/auth*

# Database layer
python3 compact_repo.py -o db-context.txt -e py models/ db/ migrations/
```

### 📋 Code Reviews

#### Full project context:
```bash
# Complete codebase for reviewer
python3 compact_repo.py -o review-context.txt

# Send single file instead of entire repository
```

#### Feature-specific review:
```bash
# New payment feature
python3 compact_repo.py -o payment-feature.txt src/payments/

# API changes only
python3 compact_repo.py -o api-changes.txt -e ts app/api/
```

### 📚 Documentation Generation

#### Architecture documentation:
```bash
# High-level overview
python3 compact_repo.py -o architecture.txt -e py,js,ts,go

# Database schema
python3 compact_repo.py -o schema.txt -e sql,py models/

# API documentation
python3 compact_repo.py -o api-docs.txt -e ts,js api/ routes/
```

### 🎯 Team Onboarding

#### New developer guide:
```bash
# Core application
python3 compact_repo.py -o onboarding-core.txt src/ lib/

# Configuration overview
python3 compact_repo.py -o config-guide.txt -e json,yml,yaml,env --include-hidden

# Testing setup
python3 compact_repo.py -o testing-guide.txt -e js,ts,py *test* *spec*
```

## Performance Optimization

### Large Repositories
```bash
# Use extension filters
python3 compact_repo.py -e py,js  # Instead of analyzing everything

# Exclude heavy directories
python3 compact_repo.py -x "node_modules/*,venv/*,data/*"

# Reduce file size limit
python3 compact_repo.py -c config/minimal-config.json
```

### Targeted Analysis
```bash
# Specific directories only
python3 compact_repo.py src/ lib/ components/

# Core files only
python3 compact_repo.py -e py,js,ts main.* index.* app.*

# Recent changes only (with git)
git diff --name-only HEAD~10 | xargs python3 compact_repo.py
```

## Integration Workflows

### With Make
```makefile
# Makefile
context:
	python3 compact_repo.py -o build/context.txt

docs: context
	# Generate documentation using context.txt

.PHONY: context docs
```

### With npm/yarn
```json
{
  "scripts": {
    "context": "python3 compact_repo.py -o docs/context.txt",
    "analyze": "python3 compact_repo.py -e ts,tsx,js,jsx -o analysis.txt",
    "ai-ready": "python3 compact_repo.py && echo 'Context ready for AI!'"
  }
}
```

### With GitHub Actions
```yaml
name: Generate Context
on: [push]
jobs:
  context:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Generate codebase context
        run: |
          python3 compact_repo.py -o artifacts/context.txt
          git add artifacts/context.txt
          git commit -m "Update codebase context" || exit 0
          git push
```

## Output Analysis

### Understanding the Output

The generated file contains:

1. **Header**: Repository name, generation time, file counts
2. **Directory Tree**: Visual folder structure  
3. **File Analysis**: Purpose, dependencies, exports, connections per file
4. **Summary**: Processing statistics

### Reading File Analysis
```
============================================================
FILE: app/api/users/route.ts (2.3KB)
============================================================
PURPOSE: Next.js API route handler
DEPENDENCIES:
  - next/server
  - @/lib/database
  - @/lib/auth
EXPORTS:
  - GET (function)
  - POST (function)
CONNECTIONS:
  - Imports from @/lib/database
  - Uses User model
  - Calls auth.validateToken()
```

This tells you:
- **What it does**: API route handler
- **What it needs**: External dependencies
- **What it provides**: GET and POST endpoints
- **How it connects**: Database and auth integration

## Tips & Tricks

### Quick Commands
```bash
# Ultra-minimal (just structure)
python3 compact_repo.py -e md,json,yml

# Code-only (no configs)
python3 compact_repo.py -e py,js,ts,go,rs,java,cpp

# Full context but small files only
python3 compact_repo.py -c config/minimal-config.json
```

### Shell Aliases
Add to your shell profile:
```bash
# Quick compactor
alias cc='python3 ~/compact_repo.py'

# AI-ready context
alias ai-context='python3 ~/compact_repo.py && echo "📋 Ready to paste!"'

# Language-specific
alias py-context='python3 ~/compact_repo.py -e py,yml,txt'
alias js-context='python3 ~/compact_repo.py -e js,jsx,ts,tsx,json'
```

### VS Code Integration
Create `.vscode/tasks.json`:
```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Generate AI Context",
            "type": "shell",
            "command": "python3",
            "args": ["compact_repo.py", "-o", "ai-context.txt"],
            "group": "build",
            "presentation": {
                "echo": true,
                "reveal": "always",
                "focus": false,
                "panel": "shared"
            }
        }
    ]
}
```

Press `Ctrl+Shift+P` → "Run Task" → "Generate AI Context"

## Next Steps

- 📖 Learn about [CONFIGURATION.md](CONFIGURATION.md) options
- 🔧 Customize for your specific needs  
- 🤝 Share contexts with your team
- 🚀 Integrate into your development workflow