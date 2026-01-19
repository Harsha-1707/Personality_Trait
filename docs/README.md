# Documentation Index

Welcome to the TypeSense AI documentation! This folder contains comprehensive guides and technical documentation for the project.

## Quick Links

### Getting Started

- **[RUN.md](./RUN.md)** - How to set up and run the application
  - Installation steps
  - Running the server
  - Troubleshooting guide
  - Performance tips

### Project Information

- **[DOCUMENTATION.md](./DOCUMENTATION.md)** - Complete project documentation
  - Project overview
  - Features and capabilities
  - MBTI personality types explained
  - Model training details
  - Performance metrics

### Technical Documentation

- **[API.md](./API.md)** - API endpoint reference
  - Endpoint descriptions
  - Request/response formats
  - Code examples (Python, JavaScript, cURL)
  - Best practices

- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - Technical architecture
  - System architecture diagrams
  - Component breakdown
  - Data flow explanations
  - Scalability considerations
  - Security recommendations

## Documentation Structure

```
docs/
├── README.md          # This file - Documentation index
├── RUN.md            # Setup and running guide
├── DOCUMENTATION.md  # Complete project documentation
├── API.md            # API reference
└── ARCHITECTURE.md   # Technical architecture
```

## For Different Audiences

### For Users

Start with:

1. [RUN.md](./RUN.md) - Learn how to run the application
2. [DOCUMENTATION.md](./DOCUMENTATION.md) - Understand what the project does

### For Developers

Read:

1. [ARCHITECTURE.md](./ARCHITECTURE.md) - Understand the system design
2. [API.md](./API.md) - Learn about the endpoints
3. [DOCUMENTATION.md](./DOCUMENTATION.md) - Deep dive into implementation

### For Researchers

Focus on:

1. [DOCUMENTATION.md](./DOCUMENTATION.md) - Model details and metrics
2. [ARCHITECTURE.md](./ARCHITECTURE.md) - BERT model architecture

## Quick Start

```bash
# 1. Download model weights
# (...download BERT_base_model.h5...)

# 2. Install dependencies
cd server
pip install -r requirements.txt

# 3. Run the server
flask run

# 4. Open browser
# http://127.0.0.1:5000/
```

For more details, see [RUN.md](./RUN.md).

## Contributing

To contribute to the documentation:

1. Ensure accuracy of technical details
2. Keep examples up to date
3. Use clear, concise language
4. Include code examples where helpful
5. Update this README when adding new docs

## Documentation Standards

- Use Markdown formatting
- Include code blocks with syntax highlighting
- Add diagrams for complex concepts
- Keep content organized with clear headings
- Use tables for data comparison
- Include examples and use cases

## Need Help?

- Check the relevant documentation file above
- Review the main [README.md](../README.md) in the project root
- Ensure all prerequisites are installed

---

**Last Updated:** January 2026  
**Documentation Version:** 2.0
