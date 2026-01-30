# OpenAPI Documentation Generator

This script fetches OpenAPI documentation from a configurable endpoint and generates markdown pages for each endpoint organized by tags.

## Features

- Fetches OpenAPI specifications from a configurable endpoint
- Generates markdown documentation organized by tags
- Creates individual pages for each endpoint
- Generates overview pages for each tag
- Supports parameters, request bodies, and response documentation
- Handles various HTTP methods (GET, POST, PUT, DELETE, PATCH, etc.)

## Requirements

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install requests PyYAML
```

## Usage

### Basic Usage (default endpoint)

```bash
python generate_api_docs.py
```

This will fetch the OpenAPI spec from `http://localhost:8080/api/docs/openapi.yaml` and generate documentation in the current directory.

### Custom Endpoint

```bash
python generate_api_docs.py --endpoint http://your-api.com/openapi.yaml
```

### Custom Output Directory

```bash
python generate_api_docs.py --output ./docs
```

### Combined Options

```bash
python generate_api_docs.py --endpoint http://your-api.com/openapi.yaml --output ./docs
```

## Output Structure

The script creates the following structure:

```
<output-dir>/
└── api/
    ├── tag1/
    │   ├── tag1.md (overview page)
    │   ├── get-endpoint1.md
    │   ├── post-endpoint2.md
    │   └── ...
    ├── tag2/
    │   ├── tag2.md (overview page)
    │   ├── get-endpoint3.md
    │   └── ...
    └── ...
```

## Example

```bash
# Generate docs from your local API
python generate_api_docs.py --endpoint http://localhost:8080/api/docs/openapi.yaml --output .

# The script will create:
# ./api/users/users.md (overview)
# ./api/users/get-users.md
# ./api/users/post-users.md
# ./api/products/products.md (overview)
# ./api/products/get-products.md
# etc.
```

## Command Line Options

- `--endpoint`, `-e`: OpenAPI specification endpoint URL (default: `http://localhost:8080/api/docs/openapi.yaml`)
- `--output`, `-o`: Output directory for generated documentation (default: current directory)
- `--help`, `-h`: Show help message

## Generated Documentation Format

Each endpoint page includes:

- HTTP method and path
- Summary and description
- Operation ID
- Tag classification
- Parameters table (name, location, type, required, description)
- Request body schema (with JSON examples)
- Response codes and schemas

Each tag overview page includes:

- Tag name and description
- List of all endpoints under that tag with links
