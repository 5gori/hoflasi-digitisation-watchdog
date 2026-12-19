#!/usr/bin/env python3
"""
HOFLASI Digitisation Watchdog – Milestone Extraction Pipeline
Uses public sources + Grok AI (via xAI API when available) to extract and normalise
progress signals from World Bank ISRs, procurement notices, and State Department announcements.

Run: python scripts/extract_milestones.py
"""

import json
from datetime import datetime, timezone
from pathlib import Path

# Simulated / seed data structure that the Next.js frontend and reports consume.
# In production this would call the xAI/Grok API + scrape or RSS of public sources.

SEED_MILESTONES = [
    {
        "id": "launch-2026-11-16",
        "title": "HOFLASI Official Launch & Field Teams Flag-off",
        "date": "2026-11-16",
        "status": "completed",
        "source": "lands.go.ke / Citizen Digital",
        "confidence": 1.0,
        "category": "governance",
    },
    {
        "id": "needs-assessment-2026-11",
        "title": "Needs Assessment of 18 Registries (8 Counties)",
        "date": "2026-11-27",
        "status": "completed",
        "source": "State Department for Lands",
        "confidence": 1.0,
        "category": "field",
    },
    {
        "id": "ardhisasa-eoi-2026-12",
        "title": "Ardhisasa Comprehensive Assessment – EOI Closed",
        "date": "2026-12-17",
        "status": "completed",
        "source": "tenders.go.ke / tenderyetu",
        "confidence": 0.95,
        "category": "procurement",
    },
    {
        "id": "digitisation-manual",
        "title": "Consultancy for Development of Digitisation Manual",
        "date": None,
        "status": "procurement",
        "source": "World Bank Procurement Plan",
        "confidence": 0.8,
        "category": "procurement",
    },
]

def main():
    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "HOFLASI P513352",
        "milestones": SEED_MILESTONES,
        "notes": "Seed data. Replace with live Grok extraction + public source ingestion."
    }
    out_path = Path(__file__).parent.parent / "data" / "milestones.json"
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_text(json.dumps(output, indent=2))
    print(f"Wrote {out_path}")
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
