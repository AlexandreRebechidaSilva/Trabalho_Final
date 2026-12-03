import json
from pathlib import Path

from model.armas import Arma, ArmaBalistica, ArmaEnergia, ArmaInterdicao
from model.componentes import (
    Cooler,
    MotorDeDobra,
    PowerPlant,
    Radar,
    Shield,
)
from model.enums import ClasseComponente, Fabricante, TipoArma, TipoComponente
from model.nave import Nave


class PersistenciaTxt:
    def __init__(self, pasta_dados=None):
        if pasta_dados is None:
            pasta_dados = Path(__file__).resolve().parent.parent / "data"
        self.__pasta_dados = Path(pasta_dados)
        self.__pasta_dados.mkdir(parents=True, exist_ok=True)

    def carregar_componentes(self):
        registros = self._ler_lista("componentes.txt")
        return [self._criar_componente(registro) for registro in registros]

    def salvar_componentes(self, componentes):
        registros = [self._serializar_componente(item) for item in componentes]
        self._gravar_lista("componentes.txt", registros)

    def carregar_armas(self):
        registros = self._ler_lista("armas.txt")
        return [self._criar_arma(registro) for registro in registros]

    def salvar_armas(self, armas):
        registros = [self._serializar_arma(item) for item in armas]
        self._gravar_lista("armas.txt", registros)

    def carregar_loadouts(self):
        registros = self._ler_lista("loadouts.txt")
        return [self._criar_nave(registro) for registro in registros]

    def salvar_loadout(self, nave, substituir=False):
        if not isinstance(nave, Nave):
            raise TypeError("O objeto a salvar deve ser uma Nave.")

        registros = self._ler_lista("loadouts.txt")
        novo_registro = self._serializar_nave(nave)
        for indice, registro in enumerate(registros):
            if registro.get("nome") == nave.nome:
                if not substituir:
                    raise ValueError(
                        f"Já existe um loadout chamado '{nave.nome}'."
                    )
                registros[indice] = novo_registro
                break
        else:
            registros.append(novo_registro)

        self._gravar_lista("loadouts.txt", registros)

    def atualizar_loadout(self, nome_atual, nave):
        if not isinstance(nave, Nave):
            raise TypeError("O objeto a salvar deve ser uma Nave.")

        registros = self._ler_lista("loadouts.txt")
        indice_atual = None
        for indice, registro in enumerate(registros):
            nome_registro = registro.get("nome")
            if nome_registro == nome_atual:
                indice_atual = indice
            elif nome_registro == nave.nome:
                raise ValueError(
                    f"Já existe um loadout chamado '{nave.nome}'."
                )

        if indice_atual is None:
            raise ValueError(f"Não foi encontrado o loadout '{nome_atual}'.")

        registros[indice_atual] = self._serializar_nave(nave)
        self._gravar_lista("loadouts.txt", registros)

    def _ler_lista(self, nome_arquivo):
        caminho = self.__pasta_dados / nome_arquivo
        with caminho.open("r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)
        if not isinstance(registros, list):
            raise ValueError(f"{caminho} deve conter uma lista JSON.")
        if any(not isinstance(registro, dict) for registro in registros):
            raise ValueError(f"Todos os registros de {caminho} devem ser objetos.")
        return registros

    def _gravar_lista(self, nome_arquivo, registros):
        caminho = self.__pasta_dados / nome_arquivo
        with caminho.open("w", encoding="utf-8") as arquivo:
            json.dump(registros, arquivo, ensure_ascii=False, indent=2)
            arquivo.write("\n")

    @staticmethod
    def _enum_por_nome(tipo_enum, nome, campo):
        if not isinstance(nome, str):
            raise ValueError(f"O campo '{campo}' deve conter um nome válido.")
        try:
            return tipo_enum[nome]
        except KeyError as erro:
            raise ValueError(f"Valor desconhecido para '{campo}': {nome}.") from erro

    def _criar_componente(self, registro):
        tipo = self._enum_por_nome(TipoComponente, registro["tipo"], "tipo")
        classe = self._enum_por_nome(
            ClasseComponente, registro["classe"], "classe"
        )
        argumentos = (
            registro["nome"],
            classe,
            registro["size"],
            registro["energia_consumida"],
        )

        if tipo is TipoComponente.POWER_PLANT:
            return PowerPlant(*argumentos, registro["energia_produzida"])
        if tipo is TipoComponente.COOLER:
            return Cooler(*argumentos, registro["capacidade_resfriamento"])
        if tipo is TipoComponente.SHIELD:
            return Shield(*argumentos, registro["bloqueio_dano"])
        if tipo is TipoComponente.RADAR:
            return Radar(*argumentos, registro["alcance"])
        if tipo is TipoComponente.MOTOR_DE_DOBRA:
            return MotorDeDobra(*argumentos, registro["velocidade_dobra"])
        raise ValueError(f"Tipo de componente não suportado: {tipo.name}.")

    @staticmethod
    def _serializar_componente(componente):
        registro = {
            "tipo": componente.tipo.name,
            "nome": componente.nome,
            "classe": componente.classe.name,
            "size": componente.size,
            "energia_consumida": componente.energia_consumida,
        }
        if isinstance(componente, PowerPlant):
            registro["energia_produzida"] = componente.energia_produzida
        elif isinstance(componente, Cooler):
            registro["capacidade_resfriamento"] = (
                componente.capacidade_resfriamento
            )
        elif isinstance(componente, Shield):
            registro["bloqueio_dano"] = componente.bloqueio_dano
        elif isinstance(componente, Radar):
            registro["alcance"] = componente.alcance
        elif isinstance(componente, MotorDeDobra):
            registro["velocidade_dobra"] = componente.velocidade_dobra
        else:
            raise TypeError("Tipo de componente não suportado para gravação.")
        return registro

    def _criar_arma(self, registro):
        tipo = self._enum_por_nome(TipoArma, registro["tipo"], "tipo")
        size = registro["size"]

        if tipo is TipoArma.ENERGIA:
            return ArmaEnergia(size)
        if tipo is TipoArma.BALISTICA:
            return ArmaBalistica(
                size,
                registro["municao_maxima"],
                registro.get("municao_atual"),
            )
        if tipo is TipoArma.INTERDICAO:
            return ArmaInterdicao(size)
        raise ValueError(f"Tipo de arma não suportado: {tipo.name}.")

    @staticmethod
    def _serializar_arma(arma):
        registro = {
            "tipo": arma.tipo.name,
            "size": arma.size,
        }
        if isinstance(arma, ArmaBalistica):
            registro["municao_maxima"] = arma.municao_maxima
            registro["municao_atual"] = arma.municao_atual
        elif not isinstance(arma, (ArmaEnergia, ArmaInterdicao)):
            raise TypeError("Tipo de arma não suportado para gravação.")
        return registro

    def _criar_nave(self, registro):
        fabricante = self._enum_por_nome(
            Fabricante, registro["fabricante"], "fabricante"
        )
        componentes = [
            self._criar_componente(item) for item in registro["componentes"]
        ]
        armas = [self._criar_arma(item) for item in registro["armas"]]
        return Nave(
            registro["nome"],
            fabricante,
            registro["size"],
            componentes,
            armas,
        )

    def _serializar_nave(self, nave):
        return {
            "nome": nave.nome,
            "fabricante": nave.fabricante.name,
            "size": nave.size,
            "componentes": [
                self._serializar_componente(item)
                for item in nave.componentes
            ],
            "armas": [self._serializar_arma(item) for item in nave.armas],
        }
