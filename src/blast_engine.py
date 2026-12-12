import ast
from pathlib import Path
from typing import Dict, List
import networkx as nx
from pydantic import BaseModel, ConfigDict


class BlastImpactReport(BaseModel):
    model_config = ConfigDict(strict=True)

    target_module: str
    total_modules_scanned: int
    direct_dependents: List[str]
    transitive_dependents: List[str]
    total_impacted_count: int
    blast_radius_percentage: float
    risk_tier: str
    recommended_test_targets: List[str]


class CodeBlastRadiusEngine:
    """Zero-LLM Deterministic AST & Directed Graph Dependency Auditor."""

    def __init__(self, repo_dir: str = "sample_repo"):
        self.repo_path = Path(repo_dir)
        self.graph = nx.DiGraph()
        self._build_dependency_graph()

    def _module_name_from_path(self, file_path: Path) -> str:
        rel_path = file_path.with_suffix("")
        return ".".join(rel_path.parts)

    def _extract_imports(self, file_path: Path) -> List[str]:
        source_code = file_path.read_text(encoding="utf-8")
        tree = ast.parse(source_code, filename=str(file_path))
        imports: List[str] = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.append(node.module)
        return imports

    def _build_dependency_graph(self) -> None:
        self.graph.clear()
        py_files = [
            f for f in self.repo_path.rglob("*.py")
            if f.name != "__init__.py"
        ]

        module_map: Dict[str, Path] = {
            self._module_name_from_path(f): f for f in py_files
        }

        for mod_name in module_map:
            self.graph.add_node(mod_name)

        # Edge direction: provider_module -> consumer_module (Blast propagation path)
        for consumer_mod, file_path in module_map.items():
            imported_modules = self._extract_imports(file_path)
            for imp in imported_modules:
                if imp in module_map and imp != consumer_mod:
                    self.graph.add_edge(imp, consumer_mod)

    def get_all_modules(self) -> List[str]:
        return sorted(list(self.graph.nodes))

    def calculate_blast_radius(self, target_module: str) -> BlastImpactReport:
        if target_module not in self.graph:
            raise ValueError(f"Module '{target_module}' not found in scanned repository.")

        total_nodes = len(self.graph.nodes)
        other_nodes = max(total_nodes - 1, 1)

        direct = sorted(list(self.graph.successors(target_module)))
        all_descendants = nx.descendants(self.graph, target_module)
        transitive = sorted([m for m in all_descendants if m not in direct])
        total_impacted = len(all_descendants)

        blast_pct = round((total_impacted / other_nodes) * 100, 1)

        if blast_pct >= 70.0:
            risk_tier = "CRITICAL"
        elif blast_pct >= 30.0:
            risk_tier = "MEDIUM"
        else:
            risk_tier = "LOW"

        impacted_ordered = [target_module] + direct + transitive
        test_targets = [f"test_{m.split('.')[-1]}.py" for m in impacted_ordered]

        return BlastImpactReport(
            target_module=target_module,
            total_modules_scanned=total_nodes,
            direct_dependents=direct,
            transitive_dependents=transitive,
            total_impacted_count=total_impacted,
            blast_radius_percentage=blast_pct,
            risk_tier=risk_tier,
            recommended_test_targets=test_targets,
        )