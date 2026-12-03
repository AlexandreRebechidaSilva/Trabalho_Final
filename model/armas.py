from model.enums import TipoArma


def _validar_inteiro(valor, nome, minimo=0):
    if type(valor) is not int:
        raise TypeError(f"{nome} deve ser um número inteiro.")
    if valor < minimo:
        raise ValueError(f"{nome} deve ser pelo menos {minimo}.")


class Arma:
    TIPO = None

    def __init__(self, size):
        if self.TIPO is None:
            raise TypeError("Use uma classe específica de arma.")
        _validar_inteiro(size, "O tamanho", 1)
        if size > 4:
            raise ValueError("O tamanho da arma deve ser de 1 a 4.")

        self.__size = size

    @property
    def tipo(self):
        return self.TIPO

    @property
    def size(self):
        return self.__size

    @property
    def energia_consumida(self):
        raise NotImplementedError

    @property
    def municao_infinita(self):
        return True

    def disparar(self):
        raise NotImplementedError

    def recarregar(self):
        raise ValueError("Esta arma não precisa ser recarregada.")

    def exibir_dados(self):
        municao = "Infinita"
        if not self.municao_infinita:
            municao = f"{self.municao_atual}/{self.municao_maxima}"
        return (
            f"{self.tipo.value} | Tamanho: {self.size} | "
            f"Energia: {self.energia_consumida} | Munição: {municao}"
        )


class ArmaEnergia(Arma):
    TIPO = TipoArma.ENERGIA

    @property
    def energia_consumida(self):
        return self.size + 1

    @property
    def municao_infinita(self):
        return True

    def disparar(self):
        return True


class ArmaBalistica(Arma):
    TIPO = TipoArma.BALISTICA

    def __init__(self, size, municao_maxima, municao_atual=None):
        super().__init__(size)
        _validar_inteiro(municao_maxima, "A munição máxima", 1)
        if municao_atual is None:
            municao_atual = municao_maxima
        _validar_inteiro(municao_atual, "A munição atual")
        if municao_atual > municao_maxima:
            raise ValueError("A munição atual não pode exceder a munição máxima.")
        self.__municao_maxima = municao_maxima
        self.__municao_atual = municao_atual

    @property
    def energia_consumida(self):
        return self.size

    @property
    def municao_infinita(self):
        return False

    @property
    def municao_maxima(self):
        return self.__municao_maxima

    @property
    def municao_atual(self):
        return self.__municao_atual

    def disparar(self):
        if self.__municao_atual == 0:
            raise ValueError("A arma balística está sem munição.")
        self.__municao_atual -= 1
        return True

    def recarregar(self):
        self.__municao_atual = self.__municao_maxima


class ArmaInterdicao(Arma):
    TIPO = TipoArma.INTERDICAO

    @property
    def energia_consumida(self):
        return self.size + 0.5

    @property
    def municao_infinita(self):
        return True

    def disparar(self):
        return True
