"""Plugin system: load python modules that register hooks.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Callable, List
import importlib
import pkgutil

@dataclass
class Plugin:
    name: str
    module: Any

class PluginRegistry:
    def __init__(self):
        self.plugins: Dict[str, Plugin] = {}
        self.hooks: Dict[str, List[Callable[..., Any]]] = {}

    def register(self, name: str, module: Any):
        self.plugins[name] = Plugin(name=name, module=module)

    def add_hook(self, hook_name: str, fn: Callable[..., Any]):
        self.hooks.setdefault(hook_name, []).append(fn)

    def run_hook(self, hook_name: str, *args, **kwargs):
        for fn in self.hooks.get(hook_name, []):
            fn(*args, **kwargs)

def load_plugins(package: str, registry: PluginRegistry) -> None:
    pkg = importlib.import_module(package)
    for modinfo in pkgutil.iter_modules(pkg.__path__, package + "."):
        mod = importlib.import_module(modinfo.name)
        registry.register(modinfo.name, mod)
        if hasattr(mod, "register"):
            mod.register(registry)
