#!/usr/bin/env python3
"""SYmboLS - NFT metadata generator: create mint-ready JSON metadata."""

import json
import hashlib
from pathlib import Path

def make_nft_metadata(name, description, image_path, attributes=None):
    """Create NFT metadata dictionary."""
    metadata = {
        "name": name,
        "description": description,
        "image": image_path,
        "attributes": attributes or [],
        "properties": {
            "category": " generative art",
            "files": {
                "image": image_path,
                "metadata": "on-chain"
            }
        }
    }
    return metadata

def save_nft_metadata(metadata, out_dir="nft"):
    """Save NFT metadata as JSON file."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    
    # Generate filename from name hash
    name_slug = metadata["name"].lower().replace(" ", "-")
    filename = f"{name_slug}.json"
    filepath = out / filename
    
    with open(filepath, "w") as f:
        json.dump(metadata, f, indent=2)
    
    print(f"Created: {filepath}")
    return filepath

# Create NFT metadata for SYmboLS logo
logo_metadata = make_nft_metadata(
    name="SYmboLS Logo",
    description="The official SYmboLS project logo — custom emoji, bitmap art, NFT experiments, and hidden-in-plain-sight symbolism.",
    image_path="https://raw.githubusercontent.com/justusvaltonen/SYmboLS/master/emoji/logo.png",
    attributes=[
        {"trait_type": "Theme", "value": "Symbolism"},
        {"trait_type": "Type", "value": "Logo"},
        {"trait_type": "Project", "value": "SYmboLS"}
    ]
)
save_nft_metadata(logo_metadata)

print("\nNFT metadata created in ./nft/")