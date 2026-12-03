from copy import deepcopy

from model.enums import Fabricante, TipoComponente
from model.nave import Nave
from model.persistencia_txt import PersistenciaTxt


def _ler_inteiro(prompt, minimo, maximo, padrao=None):
    while True:
        entrada = input(prompt).strip()
        if not entrada and padrao is not None:
            return padrao
        try:
            valor = int(entrada)
        except ValueError:
            print("Digite um número inteiro.")
            continue

        if minimo <= valor <= maximo:
            return valor
        print(f"Escolha um número entre {minimo} e {maximo}.")


def _ler_texto(prompt, padrao=None):
    valor = input(prompt).strip()
    if not valor and padrao is not None:
        return padrao
    if not valor:
        raise ValueError("O valor não pode ser vazio.")
    return valor


def _selecionar_enum(titulo, valores, atual=None):
    print(titulo)
    for indice, valor in enumerate(valores, start=1):
        print(f"{indice}. {valor.name}")

    padrao = valores.index(atual) + 1 if atual is not None else None
    prompt = "Escolha uma opção"
    if padrao is not None:
        prompt += f" [Enter mantém {atual.name}]"
    prompt += ": "
    escolha = _ler_inteiro(prompt, 1, len(valores), padrao)
    return valores[escolha - 1]


def _confirmar(prompt, padrao=True):
    while True:
        indicacao = "S/n" if padrao else "s/N"
        resposta = input(f"{prompt} [{indicacao}]: ").strip().lower()
        if not resposta:
            return padrao
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "nao", "não"):
            return False
        print("Responda com 's' ou 'n'.")


def _selecionar_componentes(catalogo, size):
    selecionados = []
    for tipo in TipoComponente:
        opcoes = [
            componente for componente in catalogo
            if componente.tipo is tipo and componente.size <= size
        ]
        if not opcoes:
            raise ValueError(
                f"Não há componentes do tipo {tipo.value} compatíveis "
                f"com uma nave size {size}."
            )

        print(f"\nEscolha o componente {tipo.value}:")
        for indice, componente in enumerate(opcoes, start=1):
            print(f"{indice}. {componente.exibir_dados()}")
        escolha = _ler_inteiro("Opção: ", 1, len(opcoes))
        selecionados.append(opcoes[escolha - 1])
    return selecionados


def _selecionar_armas(catalogo, size, quantidade):
    opcoes = [arma for arma in catalogo if arma.size <= size]
    if not opcoes:
        raise ValueError(
            f"Não há armas compatíveis com uma nave size {size}."
        )

    selecionadas = []
    for numero in range(1, quantidade + 1):
        print(f"\nEscolha a arma {numero} de {quantidade}:")
        for indice, arma in enumerate(opcoes, start=1):
            print(f"{indice}. {arma.exibir_dados()}")
        escolha = _ler_inteiro("Opção: ", 1, len(opcoes))
        selecionadas.append(deepcopy(opcoes[escolha - 1]))
    return selecionadas


def _criar_nave(catalogo_componentes, catalogo_armas):
    nome = _ler_texto("Nome da nave: ")
    fabricante = _selecionar_enum("Fabricante:", list(Fabricante))
    size = _ler_inteiro("Tamanho da nave (1-4): ", 1, 4)
    componentes = _selecionar_componentes(catalogo_componentes, size)

    minimo_armas = size * 2
    maximo_armas = minimo_armas + fabricante.bonus_armas
    quantidade = _ler_inteiro(
        f"Quantidade de armas ({minimo_armas}-{maximo_armas}): ",
        minimo_armas,
        maximo_armas,
    )
    armas = _selecionar_armas(catalogo_armas, size, quantidade)
    return Nave(nome, fabricante, size, componentes, armas)


def _escolher_nave(loadouts):
    if not loadouts:
        print("Ainda não há naves salvas.")
        return None

    print("\nNaves salvas:")
    for indice, nave in enumerate(loadouts, start=1):
        print(f"{indice}. {nave.nome} — {nave.fabricante.name}, size {nave.size}")
    escolha = _ler_inteiro(
        "Número da nave (0 para voltar): ", 0, len(loadouts)
    )
    if escolha == 0:
        return None
    return loadouts[escolha - 1]


def _consultar_naves(persistencia):
    nave = _escolher_nave(persistencia.carregar_loadouts())
    if nave is not None:
        print(nave.exibir_dados())


def _atualizar_nave(persistencia, catalogo_componentes, catalogo_armas):
    nave_atual = _escolher_nave(persistencia.carregar_loadouts())
    if nave_atual is None:
        return

    nome = _ler_texto(
        f"Nome [{nave_atual.nome}] (Enter mantém): ", nave_atual.nome
    )
    fabricante = _selecionar_enum(
        "Fabricante:", list(Fabricante), nave_atual.fabricante
    )
    size = _ler_inteiro(
        f"Tamanho [{nave_atual.size}] (Enter mantém): ",
        1,
        4,
        nave_atual.size,
    )

    componentes_compativeis = all(
        componente.size <= size for componente in nave_atual.componentes
    )
    if componentes_compativeis and _confirmar(
        "Manter os componentes atuais?"
    ):
        componentes = list(nave_atual.componentes)
    else:
        componentes = _selecionar_componentes(catalogo_componentes, size)

    minimo_armas = size * 2
    maximo_armas = minimo_armas + fabricante.bonus_armas
    armas_compativeis = (
        minimo_armas <= nave_atual.qtd_armas <= maximo_armas
        and all(arma.size <= size for arma in nave_atual.armas)
    )
    if armas_compativeis and _confirmar("Manter as armas atuais?"):
        armas = list(nave_atual.armas)
    else:
        quantidade = _ler_inteiro(
            f"Quantidade de armas ({minimo_armas}-{maximo_armas}): ",
            minimo_armas,
            maximo_armas,
        )
        armas = _selecionar_armas(catalogo_armas, size, quantidade)

    nave_atualizada = Nave(nome, fabricante, size, componentes, armas)
    persistencia.atualizar_loadout(nave_atual.nome, nave_atualizada)
    print(f"Loadout '{nave_atualizada.nome}' atualizado.")


def _consultar_catalogos(persistencia):
    print("\n=== COMPONENTES ===")
    for componente in persistencia.carregar_componentes():
        print(componente.exibir_dados())

    print("\n=== ARMAS ===")
    for arma in persistencia.carregar_armas():
        print(arma.exibir_dados())


def main():
    persistencia = PersistenciaTxt()

    while True:
        print(
            "\n=== LOADOUT DE NAVES ===\n"
            "1. Criar nave\n"
            "2. Consultar nave\n"
            "3. Atualizar nave\n"
            "4. Consultar componentes e armas\n"
            "0. Sair"
        )
        opcao = _ler_inteiro("Opção: ", 0, 4)

        if opcao == 0:
            break
        if opcao == 1:
            componentes = persistencia.carregar_componentes()
            armas = persistencia.carregar_armas()
            try:
                nave = _criar_nave(componentes, armas)
                persistencia.salvar_loadout(nave)
            except (TypeError, ValueError) as erro:
                print(f"Não foi possível criar a nave: {erro}")
            else:
                print(f"Loadout '{nave.nome}' salvo.")
        elif opcao == 2:
            _consultar_naves(persistencia)
        elif opcao == 3:
            componentes = persistencia.carregar_componentes()
            armas = persistencia.carregar_armas()
            try:
                _atualizar_nave(persistencia, componentes, armas)
            except (TypeError, ValueError) as erro:
                print(f"Não foi possível atualizar a nave: {erro}")
        else:
            _consultar_catalogos(persistencia)


if __name__ == "__main__":
    main()