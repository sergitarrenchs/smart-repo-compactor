# 🧠 Smart Repo Compactor

> Transform entire codebases into intelligent, AI-friendly summaries in seconds.

[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Size](https://img.shields.io/badge/size-95%25%20smaller-green.svg)](#performance)

## ✨ What is this?

Smart Repo Compactor analyzes your entire codebase and creates **intelligent summaries** instead of dumping raw file contents. Perfect for sharing context with AI assistants, code reviews, or documentation.

### 🎯 The Problem

- Sharing code context with AI? Files are too large (400KB+)
- Traditional tools just concatenate everything
- You lose the architectural overview
- Binary files and generated code create noise

### 💡 The Solution

Smart analysis that extracts:
- **File purposes** ("Next.js API route", "React component")
- **Dependencies** (imports, packages)
- **Exports** (functions, components, types)
- **Connections** (how files relate to each other)

## 🚀 Quick Start

### Installation

```bash
# Direct download
curl -O https://raw.githubusercontent.com/yourusername/smart-repo-compactor/main/compact_repo.py
chmod +x compact_repo.py

# Or clone the repo
git clone https://github.com/yourusername/smart-repo-compactor.git
cd smart-repo-compactor
```

### Basic Usage

```bash
# Compact current directory
python3 compact_repo.py

# Compact specific project
python3 compact_repo.py /path/to/your/project

# Focus on specific file types
python3 compact_repo.py -e py,js,tsx

# Custom output name
python3 compact_repo.py -o my_project_context.txt
```

## 📊 Performance

| Traditional Tools | Smart Repo Compactor |
|------------------|---------------------|
| 439KB (full content) | 23KB (smart summaries) |
| Raw file dumps | Intelligent analysis |
| No relationships | Shows connections |
| **95% size reduction** | **Perfect context** |

## 🎯 Perfect For

- **AI Code Assistance** - Give Claude/ChatGPT complete project context
- **Code Reviews** - Share entire codebase architecture  
- **Documentation** - Generate project overviews
- **Onboarding** - Help new developers understand structure
- **Architecture Analysis** - See how everything connects

## 🧠 Smart Analysis Features

### File Purpose Detection
```
FILE: app/api/webhooks/stripe/route.ts
PURPOSE: Next.js API route handler (Stripe webhook)
```

### Dependency Tracking
```
DEPENDENCIES:
  - next/server
  - @/lib/stripe-webhook-handler
  - convex/react
```

### Connection Mapping
```
CONNECTIONS:
  - Imports from @/lib/stripe-webhook-handler
  - Calls api.payments.process
  - Used by: Stripe payment system
```

## 📁 Output Structure

```
============================================================
REPOSITORY COMPACT: your-project
Generated: 2025-08-15 17:45:00
Total Files: 47
============================================================

📁 DIRECTORY STRUCTURE:
----------------------------------------
your-project/
├── app/
│   ├── api/
│   │   └── webhooks/
│   └── dashboard/
├── components/
│   ├── ui/
│   └── features/
└── lib/
    └── utils.ts

============================================================
FILE: app/dashboard/page.tsx (8.1KB)
============================================================
PURPOSE: Next.js dashboard page component
DEPENDENCIES:
  - @/components/ui/card
  - @/lib/auth
  - react
EXPORTS:
  - DashboardPage (default)
CONNECTIONS:
  - Uses Card component
  - Calls auth.getUser()
  - Protected route
```

## ⚙️ Configuration

Create `~/.compact-repo-config.json`:

```json
{
  "default_excludes": [
    "node_modules", ".git", "dist", "build",
    "*.log", "*.sqlite", "*.jpg", "*.png"
  ],
  "max_file_size_mb": 1,
  "include_hidden_files": false,
  "output_format": "txt"
}
```

## 🔧 Advanced Usage

### Framework-Specific Analysis

```bash
# React/Next.js projects
python3 compact_repo.py -e tsx,ts,js,json

# Python projects  
python3 compact_repo.py -e py,yml,txt

# Full-stack projects
python3 compact_repo.py -e py,js,tsx,ts,sql,yml
```

### Custom Exclusions

```bash
# Exclude test files
python3 compact_repo.py -x "*.test.*,*.spec.*"

# Exclude specific directories
python3 compact_repo.py -x "temp/*,old-code/*"
```

### Timestamped Outputs

```bash
# Create dated files (instead of overwriting)
python3 compact_repo.py --timestamp

# Outputs: project_compact_20250815_174500.txt
```

## 🔌 Integration Examples

### With Claude Code
```bash
# Add to your shell profile
alias ccompact='python3 ~/compact_repo.py && echo "Ready for Claude!"'
```

### With Git Hooks
```bash
# Pre-commit hook - generate updated context
#!/bin/bash
python3 compact_repo.py -o docs/codebase-context.txt
git add docs/codebase-context.txt
```

### With CI/CD
```yaml
- name: Generate Codebase Context
  run: |
    python3 compact_repo.py -o artifacts/codebase-context.txt
```

## 🆚 Comparison

| Feature | Raw Concat | Tree Command | **Smart Compactor** |
|---------|------------|--------------|-------------------|
| File contents | ✅ Full | ❌ None | 🧠 Smart summaries |
| Directory structure | ❌ None | ✅ Basic | ✅ Enhanced |
| Dependencies | ❌ None | ❌ None | ✅ Extracted |
| Relationships | ❌ None | ❌ None | ✅ Mapped |
| Size efficiency | ❌ Huge | ✅ Tiny | ✅ Optimal |
| AI-friendly | ❌ Poor | ❌ Limited | ✅ Perfect |

## 🎯 Use Cases

### For AI Development
```bash
# Before asking AI for help
python3 compact_repo.py
# Copy output and paste in ChatGPT/Claude
```

### For Code Reviews
```bash
# Share entire project context
python3 compact_repo.py -o review-context.txt
# Send single file instead of entire repo
```

### For Documentation
```bash
# Generate architecture overview
python3 compact_repo.py -e md,py,js -o architecture.txt
```

### For Team Onboarding
```bash
# Create newcomer guide
python3 compact_repo.py -o team-codebase-overview.txt
```

## 🛠️ Command Line Options

```
usage: compact_repo.py [-h] [-o OUTPUT] [-e EXTENSIONS] [-x EXCLUDE] 
                       [-c CONFIG] [--include-hidden] [--timestamp] [path]

Smart Repository Compactor

positional arguments:
  path                  Path to repository (default: current directory)

optional arguments:
  -h, --help           Show help message
  -o, --output         Output filename (default: auto-generated)
  -e, --extensions     File extensions to include (comma-separated)
  -x, --exclude        Additional patterns to exclude (comma-separated)  
  -c, --config         Path to configuration file
  --include-hidden     Include hidden files (starting with .)
  --timestamp          Add timestamp to filename (default: overwrite)
```

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Setup

```bash
git clone https://github.com/yourusername/smart-repo-compactor.git
cd smart-repo-compactor
python3 -m pytest tests/  # Run tests
```

### Adding New Language Support

1. Extend `_extract_dependencies()` method
2. Add patterns to `_determine_purpose()`
3. Update `_extract_exports()` for language-specific exports
4. Add tests for the new language

## 📄 License

MIT License - feel free to use in any project!

## 🙏 Acknowledgments

- Created for seamless AI code assistance
- Inspired by the need for better context sharing
- Built with ❤️ for the developer community

## 📈 Statistics

- **95% size reduction** compared to raw concatenation
- **Supports 10+ file types** (JS, TS, Python, Go, Rust, etc.)
- **Framework-aware** (Next.js, React, Django, Flask)
- **Zero dependencies** - just Python 3.7+

---

**⭐ Star this repo if it helped you!** | **🐛 Found a bug?** [Open an issue](https://github.com/yourusername/smart-repo-compactor/issues) | **💡 Have an idea?** [Start a discussion](https://github.com/yourusername/smart-repo-compactor/discussions)