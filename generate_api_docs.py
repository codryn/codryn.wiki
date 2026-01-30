#!/usr/bin/env python3
"""
OpenAPI Documentation Generator

Fetches OpenAPI documentation from a configurable endpoint and generates
markdown pages for each endpoint organized by tags.
"""

import os
import sys
import argparse
import requests
import yaml
from pathlib import Path
from typing import Dict, List, Any
from urllib.parse import urlparse


def fetch_openapi_spec(endpoint: str) -> Dict[str, Any]:
    """Fetch OpenAPI specification from the given endpoint."""
    print(f"Fetching OpenAPI spec from {endpoint}...")
    try:
        response = requests.get(endpoint, timeout=10)
        response.raise_for_status()

        # Try to parse as YAML
        spec = yaml.safe_load(response.text)
        print(f"✓ Successfully fetched OpenAPI spec (version {spec.get('openapi', 'unknown')})")
        return spec
    except requests.exceptions.RequestException as e:
        print(f"✗ Error fetching OpenAPI spec: {e}")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"✗ Error parsing YAML: {e}")
        sys.exit(1)


def sanitize_filename(name: str) -> str:
    """Convert a name to a safe filename."""
    # Replace special characters with hyphens
    safe_name = name.replace('/', '-').replace('{', '').replace('}', '')
    safe_name = safe_name.replace(' ', '-').lower()
    # Remove multiple consecutive hyphens
    while '--' in safe_name:
        safe_name = safe_name.replace('--', '-')
    return safe_name.strip('-')


def format_parameters(parameters: List[Dict[str, Any]]) -> str:
    """Format parameters as markdown table."""
    if not parameters:
        return "*No parameters*"

    md = "| Name | In | Type | Required | Description |\n"
    md += "|------|-----|------|----------|-------------|\n"

    for param in parameters:
        name = param.get('name', 'N/A')
        in_location = param.get('in', 'N/A')
        param_type = param.get('schema', {}).get('type', 'N/A')
        required = '✓' if param.get('required', False) else ''
        description = param.get('description', '').replace('\n', ' ')
        md += f"| `{name}` | {in_location} | {param_type} | {required} | {description} |\n"

    return md


def format_request_body(request_body: Dict[str, Any]) -> str:
    """Format request body as markdown."""
    if not request_body:
        return "*No request body*"

    md = ""
    content = request_body.get('content', {})

    for media_type, schema_info in content.items():
        md += f"\n**Content-Type:** `{media_type}`\n\n"

        schema = schema_info.get('schema', {})
        if schema:
            md += "```json\n"
            md += format_schema(schema)
            md += "\n```\n"

    if request_body.get('required'):
        md += "\n*Request body is required*\n"

    return md


def format_schema(schema: Dict[str, Any], indent: int = 0) -> str:
    """Format schema as a simple JSON representation."""
    # Handle $ref
    if '$ref' in schema:
        return f'"Reference: {schema["$ref"]}"'
    
    schema_type = schema.get('type', 'object')

    if schema_type == 'object':
        properties = schema.get('properties', {})
        lines = ['{']
        for prop_name, prop_schema in properties.items():
            # Handle case where prop_schema is a string or non-dict
            if isinstance(prop_schema, dict):
                if '$ref' in prop_schema:
                    prop_type = f"ref: {prop_schema['$ref']}"
                else:
                    prop_type = prop_schema.get('type', 'any')
            else:
                prop_type = str(prop_schema)
            lines.append(f'  "{prop_name}": "{prop_type}"')
        lines.append('}')
        return '\n'.join(lines)
    elif schema_type == 'array':
        items = schema.get('items', {})
        if isinstance(items, dict):
            if '$ref' in items:
                return f'[ref: {items["$ref"]}]'
            return f"[{items.get('type', 'any')}]"
        return f"[{items}]"
    else:
        return f'"{schema_type}"'


def format_responses(responses: Dict[str, Any]) -> str:
    """Format responses as markdown."""
    if not responses:
        return "*No responses documented*"

    md = ""
    for status_code, response_info in responses.items():
        description = response_info.get('description', 'No description')
        md += f"\n**{status_code}** - {description}\n\n"

        content = response_info.get('content', {})
        for media_type, schema_info in content.items():
            md += f"Content-Type: `{media_type}`\n\n"
            schema = schema_info.get('schema', {})
            if schema:
                md += "```json\n"
                md += format_schema(schema)
                md += "\n```\n\n"

    return md


def generate_endpoint_markdown(path: str, method: str, operation: Dict[str, Any], tag: str) -> str:
    """Generate markdown content for a single endpoint."""
    # Get operation details
    summary = operation.get('summary', 'No summary')
    description = operation.get('description', '')
    operation_id = operation.get('operationId', 'N/A')

    md = f"# {method.upper()} {path}\n\n"
    md += f"**Summary:** {summary}\n\n"

    if description:
        md += f"## Description\n\n{description}\n\n"

    md += f"**Operation ID:** `{operation_id}`\n\n"
    md += f"**Tag:** `{tag}`\n\n"

    # Parameters
    parameters = operation.get('parameters', [])
    if parameters:
        md += "## Parameters\n\n"
        md += format_parameters(parameters)
        md += "\n\n"

    # Request Body
    request_body = operation.get('requestBody', {})
    if request_body:
        md += "## Request Body\n\n"
        md += format_request_body(request_body)
        md += "\n\n"

    # Responses
    responses = operation.get('responses', {})
    if responses:
        md += "## Responses\n\n"
        md += format_responses(responses)
        md += "\n"

    return md


def generate_tag_overview(tag: str, endpoints: List[Dict[str, Any]]) -> str:
    """Generate overview markdown for a tag."""
    md = f"# {tag}\n\n"
    md += f"API endpoints for {tag}\n\n"
    md += "## Endpoints\n\n"

    for endpoint in endpoints:
        path = endpoint['path']
        method = endpoint['method']
        summary = endpoint['operation'].get('summary', 'No summary')
        filename = endpoint['filename']

        md += f"- **[{method.upper()} {path}]({filename})** - {summary}\n"

    md += "\n"
    return md


def create_api_docs(spec: Dict[str, Any], output_dir: str):
    """Create markdown documentation from OpenAPI spec."""
    paths = spec.get('paths', {})

    if not paths:
        print("✗ No paths found in OpenAPI spec")
        return

    # Organize endpoints by tag
    endpoints_by_tag = {}

    for path, path_item in paths.items():
        for method, operation in path_item.items():
            if method not in ['get', 'post', 'put', 'delete', 'patch', 'options', 'head']:
                continue

            # Get tags for this operation
            tags = operation.get('tags', ['default'])

            for tag in tags:
                if tag not in endpoints_by_tag:
                    endpoints_by_tag[tag] = []

                endpoints_by_tag[tag].append({
                    'path': path,
                    'method': method,
                    'operation': operation,
                    'tag': tag
                })

    print(f"\nFound {len(endpoints_by_tag)} tag(s) with {sum(len(eps) for eps in endpoints_by_tag.values())} endpoint(s)")

    # Generate documentation for each tag
    for tag, endpoints in endpoints_by_tag.items():
        tag_dir = Path(output_dir) / 'api' / sanitize_filename(tag)
        tag_dir.mkdir(parents=True, exist_ok=True)

        print(f"\nProcessing tag: {tag}")
        print(f"  Creating directory: {tag_dir}")

        # Generate endpoint pages
        endpoint_files = []
        for endpoint_info in endpoints:
            path = endpoint_info['path']
            method = endpoint_info['method']
            operation = endpoint_info['operation']

            # Create filename from path and method
            filename = f"{method}-{sanitize_filename(path)}.md"
            filepath = tag_dir / filename

            # Generate markdown
            md_content = generate_endpoint_markdown(path, method, operation, tag)

            # Write file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(md_content)

            print(f"  ✓ Created: {filepath.name}")

            endpoint_info['filename'] = filename
            endpoint_files.append(endpoint_info)

        # Generate tag overview page
        overview_file = tag_dir / f"{sanitize_filename(tag)}.md"
        overview_content = generate_tag_overview(tag, endpoint_files)

        with open(overview_file, 'w', encoding='utf-8') as f:
            f.write(overview_content)

        print(f"  ✓ Created overview: {overview_file.name}")

    print(f"\n✓ Documentation generated successfully in {output_dir}/api/")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Generate markdown documentation from OpenAPI specification'
    )
    parser.add_argument(
        '--endpoint',
        '-e',
        default='http://localhost:8080/api/docs/openapi.yaml',
        help='OpenAPI specification endpoint (default: http://localhost:8080/api/docs/openapi.yaml)'
    )
    parser.add_argument(
        '--output',
        '-o',
        default='.',
        help='Output directory for generated documentation (default: current directory)'
    )

    args = parser.parse_args()

    # Fetch OpenAPI spec
    spec = fetch_openapi_spec(args.endpoint)

    # Generate documentation
    create_api_docs(spec, args.output)


if __name__ == '__main__':
    main()
