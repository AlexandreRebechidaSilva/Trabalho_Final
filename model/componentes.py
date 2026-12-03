from model.enums import ClasseComponente, TipoComponente


def _validar_inteiro(valor, nome, minimo=0):
    if type(valor) is not int:
        raise TypeError(f"{nome} deve ser um número inteiro.")
    if valor < minimo:
        raise ValueError(f"{nome} deve ser pelo menos {minimo}.")


class Componente:
    TIPO = None

    def __init__(self, nome, classe, size, energia_consumida):
        if self.TIPO is None:
            raise TypeError("Use uma classe específica de componente.")
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do componente não pode ser vazio.")
        if not isinstance(classe, ClasseComponente):
            raise TypeError("A classe deve ser um valor de ClasseComponente.")
        _validar_inteiro(size, "O tamanho", 1)
        if size > 4:
            raise ValueError("O tamanho do componente deve ser de 1 a 4.")
        _validar_inteiro(energia_consumida, "A energia consumida", 1)

        self.__nome = nome
        self.__classe = classe
        self.__size = size
        self.__energia_consumida = energia_consumida

    @property
    def nome(self):
        return self.__nome

    @property
    def tipo(self):
        return self.TIPO

    @property
    def classe(self):
        return self.__classe

    @property
    def size(self):
        return self.__size

    @property
    def energia_consumida(self):
        return self.__energia_consumida

    def exibir_dados(self):
        return (
            f"{self.nome} | {self.tipo.value} | {self.classe.value} | "
            f"Tamanho: {self.size} | Consumo: {self.energia_consumida}"
        )


class PowerPlant(Componente):
    TIPO = TipoComponente.POWER_PLANT

    def __init__(
        self, nome, classe, size, energia_consumida, energia_produzida
    ):
        super().__init__(nome, classe, size, energia_consumida)
        _validar_inteiro(energia_produzida, "A energia produzida", 1)
        self.__energia_produzida = energia_produzida

    @property
    def energia_produzida(self):
        return self.__energia_produzida

    def exibir_dados(self):
        return (
            f"{super().exibir_dados()} | "
            f"Produção: {self.energia_produzida}"
        )


class Cooler(Componente):
    TIPO = TipoComponente.COOLER

    def __init__(
        self, nome, classe, size, energia_consumida, capacidade_resfriamento
    ):
        super().__init__(nome, classe, size, energia_consumida)
        _validar_inteiro(capacidade_resfriamento, "A capacidade de resfriamento")
        self.__capacidade_resfriamento = capacidade_resfriamento

    @property
    def capacidade_resfriamento(self):
        return self.__capacidade_resfriamento

    def exibir_dados(self):
        return (
            f"{super().exibir_dados()} | "
            f"Resfriamento: {self.capacidade_resfriamento}"
        )


class Shield(Componente):
    TIPO = TipoComponente.SHIELD

    def __init__(self, nome, classe, size, energia_consumida, bloqueio_dano):
        super().__init__(nome, classe, size, energia_consumida)
        _validar_inteiro(bloqueio_dano, "O bloqueio de dano")
        self.__bloqueio_dano = bloqueio_dano

    @property
    def bloqueio_dano(self):
        return self.__bloqueio_dano

    def exibir_dados(self):
        return f"{super().exibir_dados()} | Bloqueio: {self.bloqueio_dano}"


class Radar(Componente):
    TIPO = TipoComponente.RADAR

    def __init__(self, nome, classe, size, energia_consumida, alcance):
        super().__init__(nome, classe, size, energia_consumida)
        _validar_inteiro(alcance, "O alcance do radar")
        self.__alcance = alcance

    @property
    def alcance(self):
        return self.__alcance

    def exibir_dados(self):
        return f"{super().exibir_dados()} | Alcance: {self.alcance}"


class MotorDeDobra(Componente):
    TIPO = TipoComponente.MOTOR_DE_DOBRA

    def __init__(self, nome, classe, size, energia_consumida, velocidade_dobra):
        super().__init__(nome, classe, size, energia_consumida)
        _validar_inteiro(velocidade_dobra, "A velocidade de dobra")
        self.__velocidade_dobra = velocidade_dobra

    @property
    def velocidade_dobra(self):
        return self.__velocidade_dobra

    def exibir_dados(self):
        return (
            f"{super().exibir_dados()} | "
            f"Velocidade de dobra: {self.velocidade_dobra}"
        )
