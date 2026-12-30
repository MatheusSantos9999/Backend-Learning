"""
Demonstrate Python's collections.ChainMap for layered lookup precedence
(CLI args > environment variables > defaults), nested scopes with new_child() /
parents, and a DeepChainMap subclass that updates/deletes keys across inner scopes.

Demonstra o collections.ChainMap do Python para precedência em camadas
(argumentos CLI > variáveis de ambiente > padrões), escopos aninhados com new_child() /
parents e a subclasse DeepChainMap que atualiza/remove chaves em escopos internos.
"""

import argparse
import builtins
import os
from collections import ChainMap
from typing import Any


class DeepChainMap(ChainMap[str, Any]):
    """
    Variant of ChainMap that updates and deletes keys in whichever inner mapping owns them.

    Variante de ChainMap que atualiza e remove chaves no dicionário interno onde elas existem.
    """

    def __setitem__(self, key: str, value: Any) -> None:
        """
        Update the first mapping containing key, or insert into the topmost mapping.

        Atualiza o primeiro mapeamento que contém a chave, ou insere no mapeamento do topo.
        """
        for mapping in self.maps:
            if key in mapping:
                mapping[key] = value
                return
        self.maps[0][key] = value

    def __delitem__(self, key: str) -> None:
        """
        Delete key from the first mapping that contains it, or raise KeyError.

        Remove a chave do primeiro mapeamento que a contém, ou lança KeyError.
        """
        for mapping in self.maps:
            if key in mapping:
                del mapping[key]
                return
        raise KeyError(key)


def demo_lookup_precedence(cli_argv: list[str] | None = None) -> None:
    """
    Combine CLI arguments, environment variables, and default values in priority order.

    Combina argumentos de linha de comando, variáveis de ambiente e valores padrão em ordem de prioridade.
    """
    pylookup = ChainMap(locals(), globals(), vars(builtins))
    print("Builtin 'len' found via ChainMap:", "len" in pylookup)

    defaults = {"color": "red", "user": "guest"}

    parser = argparse.ArgumentParser()
    parser.add_argument("-u", "--user")
    parser.add_argument("-c", "--color")
    namespace = parser.parse_args(cli_argv if cli_argv is not None else [])
    command_line_args = {k: v for k, v in vars(namespace).items() if v is not None}

    combined = ChainMap(command_line_args, os.environ, defaults)
    print("Resolved color:", combined["color"], "| user:", combined["user"])


def demo_nested_contexts() -> None:
    """
    Demonstrate nested ChainMap contexts using new_child(), maps, parents, and flattening.

    Demonstra contextos aninhados de ChainMap usando new_child(), maps, parents e conversão para dict.
    """
    root: ChainMap[str, int] = ChainMap({"base": 0})
    child_d = root.new_child()
    child_e = root.new_child({"y": 2})

    child_d["x"] = 1
    print("child_d['x']:", child_d["x"], "| 'base' in child_d:", "base" in child_d)
    print("child_e current map:", child_e.maps[0], "| root map:", child_e.maps[-1])
    print("child_e.parents:", child_e.parents)
    print("list(child_d):", list(child_d), "| len:", len(child_d), "| dict:", dict(child_d))

    del child_d["x"]
    print("After del child_d['x']:", list(child_d.items()))


def demo_deep_chain_map() -> None:
    """
    Demonstrate updating and deleting keys across nested mappings using DeepChainMap.

    Demonstra atualização e remoção de chaves em mapeamentos aninhados usando DeepChainMap.
    """
    d = DeepChainMap({"zebra": "black"}, {"elephant": "blue"}, {"lion": "yellow"})
    d["lion"] = "orange"    # Update existing key two levels down
    d["snake"] = "red"      # Add new key to the topmost dict
    del d["elephant"]       # Delete existing key one level down
    print("DeepChainMap result:", d)


if __name__ == "__main__":
    demo_lookup_precedence(["--color", "blue"])
    demo_nested_contexts()
    demo_deep_chain_map()
