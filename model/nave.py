from model.componentes import Componente, Cooler, PowerPlant, Shield
from model.enums import Fabricante, TipoComponente
from model.armas import Arma


class Nave:
    def __init__(self, nome, fabricante, size, componentes, armas):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome da nave não pode ser vazio.")
        if not isinstance(fabricante, Fabricante):
            raise TypeError("O fabricante deve ser um valor de Fabricante.")
        if type(size) is not int or not 1 <= size <= 4:
            raise ValueError("O tamanho da nave deve ser 1, 2, 3 ou 4.")

        self.__size = size
        self.__minimo_armas = size * 2
        self.__maximo_armas = self.__minimo_armas + fabricante.bonus_armas

        armas = tuple(armas)
        if any(not isinstance(arma, Arma) for arma in armas):
            raise TypeError("Todos os itens devem ser armas válidas.")
        if len(armas) < self.__minimo_armas:
            raise ValueError(
                f"Uma nave de tamanho {size} precisa ter pelo menos "
                f"{self.__minimo_armas} armas."
            )
        if len(armas) > self.__maximo_armas:
            raise ValueError(
                f"O fabricante {fabricante.name} permite no máximo "
                f"{self.__maximo_armas} slots de armas."
            )
        if any(arma.size > size for arma in armas):
            raise ValueError(
                "O tamanho de uma arma não pode ser maior que o da nave."
            )

        componentes = tuple(componentes)
        if any(not isinstance(componente, Componente) for componente in componentes):
            raise TypeError("Todos os itens devem ser componentes válidos.")

        componentes_por_tipo = {}
        for componente in componentes:
            if componente.tipo in componentes_por_tipo:
                raise ValueError(
                    f"A nave pode ter apenas um componente do tipo "
                    f"{componente.tipo.value}."
                )
            if componente.size > size:
                raise ValueError(
                    f"O componente {componente.nome} é grande demais para "
                    f"uma nave de tamanho {size}."
                )
            componentes_por_tipo[componente.tipo] = componente

        faltantes = [
            tipo.value for tipo in TipoComponente
            if tipo not in componentes_por_tipo
        ]
        if faltantes:
            raise ValueError(
                "Faltam componentes obrigatórios: " + ", ".join(faltantes)
            )

        power_plant = componentes_por_tipo[TipoComponente.POWER_PLANT]
        if not isinstance(power_plant, PowerPlant):
            raise TypeError("O componente Power Plant deve ser uma PowerPlant.")
        shield = componentes_por_tipo[TipoComponente.SHIELD]
        if not isinstance(shield, Shield):
            raise TypeError("O componente Shield deve ser um Shield.")
        cooler = componentes_por_tipo[TipoComponente.COOLER]
        if not isinstance(cooler, Cooler):
            raise TypeError("O componente Cooler deve ser um Cooler.")

        consumo_total = sum(
            componente.energia_consumida for componente in componentes
        ) + sum(arma.energia_consumida for arma in armas)
        energia_produzida = (
            power_plant.energia_produzida + fabricante.bonus_power_plant
        )
        if consumo_total > energia_produzida:
            raise ValueError(
                f"A nave consome {consumo_total} pontos de energia, mas a "
                f"Power Plant produz apenas {energia_produzida}."
            )

        self.__nome = nome
        self.__fabricante = fabricante
        self.__armas = list(armas)
        self.__componentes = componentes_por_tipo

    @property
    def nome(self):
        return self.__nome

    @property
    def fabricante(self):
        return self.__fabricante

    @property
    def size(self):
        return self.__size

    @property
    def minimo_armas(self):
        return self.__minimo_armas

    @property
    def qtd_armas(self):
        return len(self.__armas)

    @property
    def maximo_armas(self):
        return self.__maximo_armas

    @property
    def armas(self):
        return tuple(self.__armas)

    @property
    def bloqueio_escudo(self):
        shield = self.__componentes[TipoComponente.SHIELD]
        return shield.bloqueio_dano + self.fabricante.bonus_escudo

    @property
    def capacidade_resfriamento(self):
        cooler = self.__componentes[TipoComponente.COOLER]
        return cooler.capacidade_resfriamento + self.fabricante.bonus_cooler

    @property
    def componentes(self):
        return tuple(self.__componentes[tipo] for tipo in TipoComponente)

    @property
    def consumo_total(self):
        consumo_componentes = sum(
            componente.energia_consumida for componente in self.componentes
        )
        consumo_armas = sum(arma.energia_consumida for arma in self.armas)
        return consumo_componentes + consumo_armas

    @property
    def energia_produzida(self):
        power_plant = self.__componentes[TipoComponente.POWER_PLANT]
        return power_plant.energia_produzida + self.fabricante.bonus_power_plant

    @property
    def energia_disponivel(self):
        return self.energia_produzida - self.consumo_total

    def equipar_arma(self, arma):
        if not isinstance(arma, Arma):
            raise TypeError("O item deve ser uma arma válida.")
        if len(self.__armas) >= self.maximo_armas:
            raise ValueError("Todos os slots de armas da nave já estão ocupados.")
        if arma.size > self.size:
            raise ValueError("O tamanho da arma não cabe na nave.")
        if self.consumo_total + arma.energia_consumida > self.energia_produzida:
            raise ValueError("A Power Plant não produz energia suficiente.")
        self.__armas.append(arma)

    def remover_arma(self, arma):
        if arma not in self.__armas:
            raise ValueError("A arma não está equipada nesta nave.")
        if len(self.__armas) <= self.minimo_armas:
            raise ValueError(
                "A nave deve manter a quantidade mínima de armas para seu tamanho."
            )
        self.__armas.remove(arma)

    def exibir_dados(self):
        componentes = "\n".join(
            f"- {componente.exibir_dados()}"
            for componente in self.componentes
        )
        armas = "\n".join(
            f"- {arma.exibir_dados()}"
            for arma in self.armas
        )
        msg = f'''
Nave: {self.nome}
Fabricante: {self.fabricante.name}
Tamanho: {self.size}
Armas: {self.qtd_armas}/{self.maximo_armas} (mínimo: {self.minimo_armas})
Bloqueio do escudo: {self.bloqueio_escudo}
Resfriamento do cooler: {self.capacidade_resfriamento}
Energia: {self.consumo_total}/{self.energia_produzida} (disponível: {self.energia_disponivel})
Componentes:
{componentes}
Armas equipadas:
{armas}'''
        return msg
