#!/usr/bin/env python3
"""
RAGaaS Document Management Script
Delete old documents and ingest new ones for Cisco IQ KB.
"""

import asyncio
import os
import sys
import time
from pathlib import Path

# Add app directory to path
sys.path.insert(0, "/opt/cx-agent/app")

from dotenv import load_dotenv
load_dotenv("/opt/cx-agent/.env")

from ragaas_client import RagaasClient, RagaasError

SEPARATOR = "=" * 60

# Files to DELETE (old non-IQ files from backup)
FILES_TO_DELETE = [
    "CONNECTION-INDEX.md",
    "cisco-company-overview-index.md",
    "company-at-a-glance.md",
    "company-cx-connection.md",
    "company-elt.md",
    "company-financial-and-connections.md",
    "company-org-structure.md",
    "company-overview.md",
    "company-strategy.md",
    "cx-eng-charter.md",
    "cx-eng-connections.md",
    "cx-eng-offers.md",
    "cx-eng-org.md",
    "cx-eng-platforms.md",
    "cx-eng-quality.md",
    "cx-eng-teams.md",
    "cx-engineering-index.md",
    "cx-org-structure-index.md",
    "cx-pm-and-product-strategy-index.md",
    "cxpm-handshake.md",
    "cxpm-iq-and-portfolio.md",
    "cxpm-offer-families.md",
    "cxpm-offer-framework.md",
    "cxpm-overview.md",
    "cxpm-roadmap.md",
    "glossary-general.md",
    "glossary-index.md",
    "glossary-offer-vehicle-a-p.md",
    "glossary-offer-vehicle-q-z.md",
    "glossary-org-people.md",
    "glossary-platform-ai-a-m.md",
    "glossary-platform-ai-n-z.md",
    "key-people-directory-index.md",
    "org-americas.md",
    "org-centers.md",
    "org-connections.md",
    "org-cx-engineering.md",
    "org-emea-apjc.md",
    "org-functional.md",
    "org-overview.md",
    "org-roster.md",
    "org-rra.md",
    "people-centers-cs-rra.md",
    "people-cx-engineering-1.md",
    "people-cx-engineering-2.md",
    "people-elt.md",
    "people-index-1.md",
    "people-index-2.md",
    "people-theaters.md",
    "portfolio-connections.md",
    "portfolio-name-history.md",
    "portfolio-offer-chains.md",
    "portfolio-offer-mappings.md",
    "portfolio-overview.md",
    "portfolio-support-services.md",
    "portfolio-svs-example.md",
    "portfolio-vehicles.md",
    "service-portfolio-index.md",
]

# Files to INGEST (new KB files)
KB_SOURCE_DIR = Path("/opt/cx-agent/kb/source")

# IQ files to skip (already in RAGaaS)
IQ_FILES_TO_SKIP = {
    "cisco-iq-platform-index.md",
    "iq-ai-framework.md",
    "iq-applications-and-cx-delivery.md",
    "iq-architecture-and-common-services.md",
    "iq-data-fabric.md",
    "iq-developer-experience.md",
    "iq-ownership-sre.md",
    "iq-platform-foundation.md",
}

def get_files_to_ingest():
    """Get list of new files to ingest."""
    files = []
    for f in KB_SOURCE_DIR.glob("*.md"):
        if f.name not in IQ_FILES_TO_SKIP:
            files.append(f)
    return sorted(files)

def extract_title_from_markdown(content, filename):
    """Extract title from markdown content or generate from filename."""
    lines = content.strip().split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    # Generate from filename
    name = filename.replace(".md", "").replace("-", " ").replace("_", " ")
    return name.title()

async def delete_documents(client, dry_run=False):
    """Delete old documents from RAGaaS."""
    print("\n" + SEPARATOR)
    print("DELETING OLD DOCUMENTS")
    print(SEPARATOR)
    print("Total documents to delete: {}".format(len(FILES_TO_DELETE)))
    
    success = 0
    failed = 0
    
    for filename in FILES_TO_DELETE:
        doc_id = filename.replace(".md", "")
        doc_url = "file:///opt/cx-agent/kb/source/{}".format(filename)
        
        if dry_run:
            print("[DRY RUN] Would delete: {}".format(doc_id))
            success += 1
            continue
        
        try:
            print("Deleting: {}...".format(doc_id), end=" ", flush=True)
            result = await client.ingest_text(
                text="DELETED",
                doc_id=doc_id,
                doc_url=doc_url,
                title=doc_id,
                description="Deleted document",
                action="delete",
            )
            print("OK")
            success += 1
            await asyncio.sleep(0.2)
        except RagaasError as e:
            print("FAILED: {}".format(e))
            failed += 1
        except Exception as e:
            print("ERROR: {}".format(e))
            failed += 1
    
    print("\nDelete Summary: {} succeeded, {} failed".format(success, failed))
    return success, failed

async def ingest_documents(client, dry_run=False):
    """Ingest new documents to RAGaaS."""
    files = get_files_to_ingest()
    
    print("\n" + SEPARATOR)
    print("INGESTING NEW DOCUMENTS")
    print(SEPARATOR)
    print("Total documents to ingest: {}".format(len(files)))
    
    success = 0
    failed = 0
    
    for filepath in files:
        doc_id = filepath.stem
        doc_url = "file://{}".format(filepath)
        
        try:
            content = filepath.read_text(encoding="utf-8")
        except Exception as e:
            print("Failed to read {}: {}".format(filepath, e))
            failed += 1
            continue
        
        title = extract_title_from_markdown(content, filepath.name)
        description = "Cisco IQ Knowledge Base: {}".format(title)
        
        if dry_run:
            print("[DRY RUN] Would ingest: {} ({} chars)".format(doc_id, len(content)))
            success += 1
            continue
        
        try:
            print("Ingesting: {} ({} chars)...".format(doc_id, len(content)), end=" ", flush=True)
            result = await client.ingest_text(
                text=content,
                doc_id=doc_id,
                doc_url=doc_url,
                title=title,
                description=description,
                doctype="markdown",
                action="add",
                source="cisco-iq-knowledge-base",
            )
            print("OK")
            success += 1
            await asyncio.sleep(0.3)
        except RagaasError as e:
            print("FAILED: {}".format(e))
            failed += 1
        except Exception as e:
            print("ERROR: {}".format(e))
            failed += 1
    
    print("\nIngest Summary: {} succeeded, {} failed".format(success, failed))
    return success, failed

async def main():
    import argparse
    parser = argparse.ArgumentParser(description="Manage RAGaaS documents")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be done")
    parser.add_argument("--delete-only", action="store_true", help="Only delete old documents")
    parser.add_argument("--ingest-only", action="store_true", help="Only ingest new documents")
    parser.add_argument("--list-ingest", action="store_true", help="List files to ingest")
    args = parser.parse_args()
    
    if args.list_ingest:
        files = get_files_to_ingest()
        print("Files to ingest ({}):".format(len(files)))
        for f in files:
            print("  - {}".format(f.name))
        return 0
    
    print("RAGaaS Document Management")
    print(SEPARATOR)
    
    try:
        client = RagaasClient.from_env()
        print("Client initialized successfully")
    except Exception as e:
        print("Failed to initialize client: {}".format(e))
        return 1
    
    delete_success = delete_failed = 0
    ingest_success = ingest_failed = 0
    
    if not args.ingest_only:
        delete_success, delete_failed = await delete_documents(client, args.dry_run)
    
    if not args.delete_only:
        ingest_success, ingest_failed = await ingest_documents(client, args.dry_run)
    
    print("\n" + SEPARATOR)
    print("FINAL SUMMARY")
    print(SEPARATOR)
    if not args.ingest_only:
        print("Deletions: {} succeeded, {} failed".format(delete_success, delete_failed))
    if not args.delete_only:
        print("Ingestions: {} succeeded, {} failed".format(ingest_success, ingest_failed))
    
    return 0 if (delete_failed == 0 and ingest_failed == 0) else 1

if __name__ == "__main__":
    exit(asyncio.run(main()))
