"""GitHub connector (public repos): fetch files/commits for indexing.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional, Dict, Any
import requests

@dataclass(frozen=True)
class RepoRef:
    owner: str
    repo: str
    branch: str = "main"

class GitHubConnector:
    def __init__(self, token: Optional[str] = None, base_url: str = "https://api.github.com"):
        self.token = token
        self.base_url = base_url.rstrip("/")

    def _headers(self) -> Dict[str, str]:
        h = {"Accept": "application/vnd.github+json"}
        if self.token:
            h["Authorization"] = f"Bearer {self.token}"
        return h

    def list_tree(self, ref: RepoRef, path: str = "") -> List[Dict[str, Any]]:
        url = f"{self.base_url}/repos/{ref.owner}/{ref.repo}/git/trees/{ref.branch}"
        r = requests.get(url, headers=self._headers(), params={"recursive": "1"}, timeout=30)
        r.raise_for_status()
        data = r.json()
        items = data.get("tree", [])
        if path:
            items = [it for it in items if it.get("path","").startswith(path)]
        return items

    def fetch_raw(self, ref: RepoRef, file_path: str) -> str:
        url = f"https://raw.githubusercontent.com/{ref.owner}/{ref.repo}/{ref.branch}/{file_path}"
        r = requests.get(url, timeout=30)
        r.raise_for_status()
        return r.text
